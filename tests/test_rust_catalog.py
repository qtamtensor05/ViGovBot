"""Keep the optional Rust index interchangeable with Python catalog ranking."""
import importlib.util
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from vigovbot.rag.clarification import Clarifier


class CatalogFallbackTests(unittest.TestCase):
    def test_initialization_failure_uses_python_and_is_cached(self):
        retriever = SimpleNamespace(clarification_catalog=lambda: {
            "1": {"name": "Cấp giấy tờ", "sections": []}})
        for error in (ImportError("runtime absent"), OSError("runtime unavailable"),
                      FileNotFoundError("module missing"), RuntimeError("invalid module")):
            with self.subTest(error=type(error).__name__), patch(
                    "vigovbot.retrieval.rust_catalog.RustCatalog", side_effect=error) as constructor:
                clarifier = Clarifier(retriever)
                self.assertEqual(clarifier.discover("cấp giấy"), ["1"])
                self.assertEqual(clarifier.discover("cấp giấy"), ["1"])
                self.assertIsNone(clarifier.rust_catalog)
                constructor.assert_called_once()

    def test_python_phrase_ranking_requires_whole_tokens(self):
        names = ["xcap giay cap", "cap giayx giay", "cap giay"]
        retriever = SimpleNamespace(clarification_catalog=lambda: {
            str(i): {"name": name, "sections": []} for i, name in enumerate(names)})
        clarifier = Clarifier(retriever)
        clarifier.rust_catalog = None
        self.assertEqual(clarifier.discover("cap giay"), ["2", "1", "0"])


@unittest.skipUnless(importlib.util.find_spec("wasmtime"), "Rust catalog runtime is optional")
class RustCatalogTests(unittest.TestCase):
    def test_phrase_boundaries_match_python_with_repeated_tokens(self):
        names = ["xcap giay cap", "cap giayx giay", "cap giay",
                 "giay cap giay", "cap xa giay cap giay"]
        retriever = SimpleNamespace(clarification_catalog=lambda: {
            str(i): {"name": name, "sections": []} for i, name in enumerate(names)})
        native, reference = Clarifier(retriever), Clarifier(retriever)
        reference.rust_catalog = None
        self.assertIsNotNone(native.rust_catalog)
        self.assertEqual(native.discover("cap giay"), ["2", "4", "3", "1", "0"])
        self.assertEqual(native.discover("cap giay"), reference.discover("cap giay"))

    def test_concurrent_queries_match_python_including_ties(self):
        names = ["Thành lập trường", "Giải thể trường đã thành lập", "Thành lập trường",
                 "Đăng ký đất đai", "Đăng kí khai sinh", "Cấp giấy tờ", "Thu hồi giấy cấp"]
        catalog = {str(i): {"name": name, "sections": []} for i, name in enumerate(names)}
        retriever = SimpleNamespace(clarification_catalog=lambda: catalog)
        native, reference = Clarifier(retriever), Clarifier(retriever)
        reference.rust_catalog = None
        self.assertIsNotNone(native.rust_catalog)
        queries = ["thành lập trường", "đăng kí khai sinh", "cấp giấy", "đất đai",
                   "giấy cấp", "không tồn tại", "thành lập", "", "đăng ký đất đai"] * 3
        with ThreadPoolExecutor(max_workers=4) as pool:
            actual = list(pool.map(native.discover, queries))
        self.assertEqual(actual, list(map(reference.discover, queries)))
