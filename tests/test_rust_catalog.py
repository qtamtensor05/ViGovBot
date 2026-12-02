"""Keep the optional Rust index interchangeable with Python catalog ranking."""
import importlib.util
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace
import unittest

from vigovbot.rag.clarification import Clarifier


@unittest.skipUnless(importlib.util.find_spec("wasmtime"), "Rust catalog runtime is optional")
class RustCatalogTests(unittest.TestCase):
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
