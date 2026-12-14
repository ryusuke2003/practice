"""Create untracked exercise answers without overwriting existing work."""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", nargs="+", help="Exercise number, e.g. 001")
    args = parser.parse_args()
    course = Path(__file__).resolve().parent
    pairs = []
    for number in args.exercise:
        if len(number) != 3 or not number.isascii() or not number.isdigit():
            parser.error(f"課題番号は3桁で指定してください: {number}")
        matches = [p for p in course.glob(f"{number}-*") if p.is_dir()]
        if len(matches) != 1:
            parser.error(f"課題フォルダを1件に特定できません: {number}")
        target = matches[0] / "answer.py"
        starter = matches[0] / "starter" / "answer.py"
        if not starter.is_file():
            parser.error(f"下書きがありません: {number}")
        pairs.append((target, starter.read_bytes()))

    for target, content in pairs:
        try:
            with target.open("xb") as file:
                file.write(content)
        except FileExistsError:
            print(f"既存の解答を保持: {target.relative_to(course.parent.parent)}")
        else:
            print(f"作成: {target.relative_to(course.parent.parent)}")


if __name__ == "__main__":
    main()
