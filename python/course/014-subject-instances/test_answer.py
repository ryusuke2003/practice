from answer import Subject, study_totals


CASES = [
    (
        "問題文の例",
        [("数学", "15"), ("英語", "欠席"), ("数学", "-3"), ("英語", "10")],
        (15, 10),
    ),
    ("記録なし", [], (0, 0)),
    ("数学だけ", [("数学", "8"), ("数学", "12")], (20, 0)),
    ("英語だけ", [("英語", "7")], (0, 7)),
    ("同じ合計", [("英語", "5"), ("数学", "5")], (5, 5)),
    ("負数と0分", [("英語", "-1"), ("数学", "0")], (0, 0)),
    (
        "変換失敗の後も集計",
        [("英語", ""), ("数学", "9"), ("数学", "2.5"), ("英語", "4")],
        (9, 4),
    ),
    (
        "両方に複数の記録",
        [("英語", "3"), ("数学", "10"), ("英語", "6"), ("数学", "2")],
        (12, 9),
    ),
]


def main():
    passed = 0
    for index, (label, records, expected) in enumerate(CASES):
        result = study_totals(records)
        if type(result) is not tuple or len(result) != 2:
            raise SystemExit("数学と英語のペアをタプルで返してください。")
        math, english = result
        if not all(isinstance(item, Subject) for item in result):
            raise SystemExit("返すペアの両方が Subject のインスタンスか確認してください。")

        actual = (math.minutes, english.minutes)
        if index == 0:
            print("問題文の例の表示")
            print(math.minutes, english.minutes)
        if not all(type(value) is int for value in actual):
            print(f"{label} → 両方の minutes を整数にしてください。実際 {actual!r}")
            continue
        if actual != expected:
            print(f"{label} → 期待 {expected}、実際 {actual}")
            continue
        if not records:
            math.minutes += 5
            updated = (math.minutes, english.minutes)
            if updated != (5, 0):
                print(f"空の記録で数学に5分追加 → 期待 (5, 0)、実際 {updated}")
                continue
        if math is english:
            print(f"{label} → 片方を更新しても、もう片方に影響しないか確認してください。")
            continue
        passed += 1

    print(f"{passed}/{len(CASES)} 件成功")
    if passed != len(CASES):
        print("answer.py の study_totals を修正して、同じテストを再実行してください。")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
