from answer import first_study_records


CASES = [
    (
        [("英語", 0), ("数学", 10), ("英語", 25)],
        [("英語", 0), ("数学", 10)],
    ),
    ([], []),
    ([("歴史", 0)], [("歴史", 0)]),
    ([("理科", 15), ("理科", 15), ("理科", 0)], [("理科", 15)]),
    (
        [("音楽", 5), ("英語", 5), ("音楽", 8), ("国語", 5)],
        [("音楽", 5), ("英語", 5), ("国語", 5)],
    ),
]


def main():
    passed = 0
    for records, expected in CASES:
        submission_input = records.copy()
        try:
            actual = first_study_records(submission_input)
        except NotImplementedError:
            raise SystemExit("answer.py の first_study_records を実装してください。")

        if isinstance(actual, list) and actual == expected and submission_input == records:
            passed += 1
        else:
            print(f"入力 {records!r} → 期待 {expected!r}、実際 {actual!r}")
            if submission_input != records:
                print(f"入力が変更されました。実行後 {submission_input!r}")

    print(f"{passed}/{len(CASES)} 件成功")
    return int(passed != len(CASES))


if __name__ == "__main__":
    raise SystemExit(main())
