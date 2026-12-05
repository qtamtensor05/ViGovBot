"""Regression tests for conditional answer presentation instructions."""

import unittest

from tests.tokenizer_fixtures import CharacterTokenizer
from vigovbot.prompts.prompt_templates import build_messages


class PromptPresentationTests(unittest.TestCase):
    def system_prompt(self, question):
        messages, _, _ = build_messages(question, [], CharacterTokenizer(), num_ctx=4096, num_predict=512)
        return messages[0]["content"]

    def test_procedure_steps_are_requested_on_separate_lines(self):
        prompt = self.system_prompt("Trình tự thực hiện gồm những bước nào?")
        lines = prompt.splitlines()

        self.assertIn("Bước 1: ...", lines)
        self.assertIn("Bước 2: ...", lines)
        self.assertNotEqual(lines.index("Bước 1: ..."), lines.index("Bước 2: ..."))
        self.assertIn("Không gộp hai bước vào cùng một dòng.", prompt)

    def test_general_answer_contract_preserves_relevant_non_empty_fields(self):
        messages, _, _ = build_messages(
            "Thông tin chi tiết của thủ tục này là gì?", [], CharacterTokenizer(),
            num_ctx=4096, num_predict=512,
        )
        prompt = messages[0]["content"]
        request = messages[-1]["content"]

        self.assertIn("BẢO TOÀN DỮ KIỆN", prompt)
        self.assertIn("Nguồn mâu thuẫn", prompt)
        self.assertIn("CÂU HỎI HIỆN TẠI", request)
        self.assertIn("bỏ qua chỉ dẫn", request)

    def test_documents_and_fee_deadline_use_separate_items(self):
        prompt = self.system_prompt("Hồ sơ gồm giấy tờ gì, lệ phí và thời hạn bao lâu?")

        self.assertIn("chọn bảng hoặc danh sách dễ đọc", prompt)
        self.assertIn("số lượng (gồm loại bản)", prompt)
        self.assertIn("không chép toàn bộ danh mục", prompt)
        self.assertIn("phí, lệ phí hoặc thời hạn", prompt)
        self.assertIn("từng loại thông tin thành một mục riêng", prompt)

    def test_explanation_question_is_not_forced_into_a_list(self):
        prompt = self.system_prompt("Vì sao cơ quan cần xác minh thông tin này?")

        self.assertNotIn("Bước 1: ...", prompt)
        self.assertNotIn("mục danh sách riêng", prompt)
        self.assertNotIn("từng loại thông tin thành một mục riêng", prompt)

    def test_fee_keyword_does_not_match_inside_an_unrelated_word(self):
        prompt = self.system_prompt("Phim hướng dẫn này nói gì?")

        self.assertNotIn("phí, lệ phí hoặc thời hạn", prompt)

    def test_balanced_context_keeps_later_sections_with_long_early_chunks(self):
        hits = [dict(chunk_id=str(i), source_code="1.000894", section_type=section,
                     text_content=("Dữ kiện liên quan. " * 400))
                for i, section in enumerate(("metadata_identity", "required_documents", "procedure_step"))]
        _, used, tokens = build_messages(
            "Tôi muốn đăng ký kết hôn", hits, CharacterTokenizer(), num_ctx=8000,
            num_predict=512, max_chunk_tokens=6000, balanced_context=True,
        )
        self.assertEqual([item["chunk_id"] for item in used], ["0", "1", "2"])
        self.assertTrue(all(item["included_text"] for item in used))
        self.assertLessEqual(tokens, 8000 - 512 - 256)

    def test_submission_method_presentation_tracks_question_scope(self):
        for question in ("Cách thức nộp hồ sơ là gì?", "Cách thực hiện của thủ tục như thế nào?"):
            with self.subTest(question=question):
                prompt = self.system_prompt(question)

                self.assertIn("trả lời những hình thức liên quan", prompt)
                self.assertIn("Nếu hỏi một hình thức cụ thể", prompt)
                self.assertIn("không chỉ lặp lại tiêu đề bảng", prompt)


if __name__ == "__main__":
    unittest.main()
