from answer import total_pages_by_book


CASES = [
    ([], {}),
    ([("短編集", "0")], {"短編集": 0}),
    ([("Python", "8"), ("散歩", "4"), ("Python", "12")], {"Python": 20, "散歩": 4}),
    ([("日記", "2"), ("日記", "5"), ("日記", "3")], {"日記": 10}),
    ([("図鑑", "0"), ("図鑑", "6"), ("詩集", "0")], {"図鑑": 6, "詩集": 0}),
    ([("月", "12"), ("星", "24")], {"月": 12, "星": 24}),
]


def main():
    failures = 0
    for records, expected in CASES:
        submission_input = records.copy()
        try:
            actual = total_pages_by_book(submission_input)
        except NotImplementedError:
            raise SystemExit("answer.py の total_pages_by_book を実装してください。")
        if (
            type(actual) is not dict
            or actual != expected
            or any(type(pages) is not int for pages in actual.values())
            or submission_input != records
        ):
            failures += 1
            print(f"{records!r} → 期待 {expected!r} (dict[str, int])")
            print(f"  実際 {actual!r} ({type(actual).__name__})、実行後の入力 {submission_input!r}")
    print(f"{len(CASES) - failures}/{len(CASES)} 件成功")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
