"""Regression tests for reasoning/answer boundary extraction."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from response_parser import extract_final_answer


class ResponseParserTest(unittest.TestCase):
    def test_incomplete_reasoning_is_not_a_final_answer(self):
        self.assertEqual(extract_final_answer(r"<think>Therefore \boxed{2}"), "")

    def test_reasoning_followed_by_final_response(self):
        self.assertEqual(
            extract_final_answer(r"<think>\boxed{1}</think><answer>\boxed{2}</answer>"),
            r"\boxed{2}",
        )

    def test_closing_tag_only_from_chat_template(self):
        self.assertEqual(extract_final_answer("reasoning</think>final"), "final")

    def test_non_reasoning_model(self):
        self.assertEqual(extract_final_answer(r"Therefore \boxed{2}"), r"Therefore \boxed{2}")

    def test_last_unclosed_reasoning_is_not_graded(self):
        self.assertEqual(extract_final_answer("<think>first</think><think>second"), "")

    def test_custom_delimiter(self):
        self.assertEqual(extract_final_answer("reasoning[END]final", "[END]"), "final")


if __name__ == "__main__":
    unittest.main()
