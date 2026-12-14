"""Run from the repository root with Python 3."""
import unittest
from pathlib import Path

if not Path(__file__).with_name("answer.py").is_file():
    raise SystemExit("リポジトリ直下で python3 python/course/start.py 001 を実行してください。")

from answer import page_count


class PageCountTest(unittest.TestCase):
    def test_pages(self):
        for total, size, expected in [
            (21, 10, 3), (20, 10, 2), (0, 10, 0), (1, 100, 1),
            (37, 1, 37), (1000000, 99, 10102), (7, 3, 3),
        ]:
            with self.subTest(total=total, per_page=size):
                result = page_count(total, size)
                self.assertIs(type(result), int)
                self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
