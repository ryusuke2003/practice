from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

from answer import check_study_lines


def check_input(path):
    if not path.is_file():
        raise SystemExit("渡された path に入力を書き込んでください。")

    invalid_count = 0
    found = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.count(",") != 1 or line.startswith(","):
            raise SystemExit("各行を「科目名,分数」の形式にしてください。")
        _, text = line.split(",")
        try:
            minutes = int(text)
        except ValueError:
            invalid_count += 1
            continue
        if invalid_count >= 2 and minutes == 0:
            found = True
        invalid_count = 0

    if not found:
        raise SystemExit("分数を変換できない行を2行続け、その直後に0分の行を入れてください。")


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
            check_input(folder / "before.txt")
            print("修正前: AssertionError を確認")
        else:
            raise SystemExit("修正前も通りました。010の不具合を検出できる入力と期待値を考えてください。")

        check_study_lines(after, folder / "after.txt")
        check_input(folder / "after.txt")
        print("修正後: テスト成功")


if __name__ == "__main__":
    main()
