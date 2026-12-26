from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

from answer import check_study_lines


def main():
    previous = Path(__file__).resolve().parent.parent / "010-skip-invalid-study-lines"
    before = run_path(str(previous / "before.py"))["load_study_lines"]
    after = run_path(str(previous / "answer.py"))["load_study_lines"]

    with TemporaryDirectory() as directory:
        folder = Path(directory)
        try:
            check_study_lines(before, folder / "before.txt")
        except NotImplementedError:
            raise SystemExit("answer.py の check_study_lines にテストを1件書いてください。") from None
        except AssertionError:
            print("修正前: AssertionError を確認")
        else:
            raise SystemExit("修正前も通りました。010の不具合を検出できる入力と期待値を考えてください。")

        check_study_lines(after, folder / "after.txt")
        print("修正後: テスト成功")


if __name__ == "__main__":
    main()
