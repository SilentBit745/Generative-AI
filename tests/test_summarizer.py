
import unittest
from app import check_text, build_summary_prompt


class TestSummarizer(unittest.TestCase):

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            check_text("")

    def test_normal_text(self):
        check_text("AI is useful.")

    def test_long_text(self):
        with self.assertRaises(ValueError):
            check_text("A" * 20001)

    def test_summary_prompt(self):
        prompt = build_summary_prompt("AI is useful.", 50)
        self.assertIn("50 words", prompt)
        self.assertIn("AI is useful.", prompt)


if __name__ == "__main__":
    unittest.main()
