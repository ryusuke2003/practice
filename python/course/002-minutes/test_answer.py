"""Check the learner's copy without modifying the original."""
import unittest
from pathlib import Path

if not Path(__file__).with_name("answer.py").is_file():
    raise SystemExit("リポジトリ直下で python3 python/course/start.py 002 を実行してください。")

from answer import total_minutes


class MinutesTest(unittest.TestCase):
    def test_totals(self):
        for morning, evening, expected in [
            ("25", "5", 30),
            ("0", "12", 12),
            ("12", "0", 12),
            ("0", "0", 0),
            ("007", "03", 10),
            ("720", "720", 1440),
        ]:
            with self.subTest(morning=morning, evening=evening):
                result = total_minutes(morning, evening)
                self.assertIs(type(result), int)
                self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
