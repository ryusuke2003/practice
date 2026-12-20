from answer import summarize_team_points


CASES = [
    ([("青", 0)], {"青": {"points": 0, "games": 1}}),
    (
        [("青", 0), ("赤", 4), ("青", 4)],
        {"青": {"points": 4, "games": 2}, "赤": {"points": 4, "games": 1}},
    ),
    ([("緑", 3), ("緑", 2)], {"緑": {"points": 5, "games": 2}}),
    ([], {}),
]


def main():
    for records, expected in CASES:
        submission_input = records.copy()
        try:
            actual = summarize_team_points(submission_input)
        except NotImplementedError:
            raise SystemExit("answer.py の summarize_team_points を修正してください。")
        assert type(actual) is dict and actual == expected, (
            f"入力 {records!r} → 期待 {expected!r}、実際 {actual!r}"
        )
        for summary in actual.values():
            assert type(summary) is dict, f"チームごとの集計は辞書で返します: {summary!r}"
            assert all(type(value) is int for value in summary.values()), (
                f"得点と試合数は整数で返します: {summary!r}"
            )
        assert submission_input == records, f"入力リストが変更されました: {submission_input!r}"
    print(f"{len(CASES)}/{len(CASES)} 件成功")


if __name__ == "__main__":
    main()
