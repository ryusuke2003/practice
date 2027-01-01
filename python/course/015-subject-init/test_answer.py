from answer import Subject


CASES = [
    ("問題文の例", "美術", ["12", "不明", "-4", "0", "8"], 20),
    ("同じ分数が複数回", "音楽", ["7", "7", "2"], 16),
    ("空の記録", "理科", [], 0),
    ("0分だけ", "歴史", ["0"], 0),
    ("有効な記録なし", "地理", ["", "-9", "休み"], 0),
    ("変換失敗の後も集計", "国語", ["3.5", "6", "未入力", "2"], 8),
    ("負数の後も集計", "体育", ["-2", "9", "-1", "4"], 13),
]


def check(subject, name, minutes):
    if not hasattr(subject, "name") or not hasattr(subject, "minutes"):
        raise AssertionError("作った直後に name と minutes の両方を読めるか確認してください。")
    actual = (subject.name, subject.minutes)
    if type(subject.minutes) is not int or actual != (name, minutes):
        raise AssertionError(f"(name, minutes) の期待値 {(name, minutes)!r}、実際 {actual!r}")


def check_independence():
    first = Subject("理科", ["5"])
    second = Subject("理科", ["8"])
    check(first, "理科", 5)
    check(second, "理科", 8)
    first.name = "化学"
    first.minutes += 1
    check(second, "理科", 8)


def main():
    failures = 0
    for label, name, records, expected in CASES:
        try:
            check(Subject(name, records), name, expected)
        except AssertionError as error:
            print(f"{label} {records!r} → {error}")
            failures += 1

    try:
        check_independence()
    except AssertionError as error:
        print(f"同じ科目名の2つのインスタンス → {error}")
        failures += 1

    total = len(CASES) + 1
    print(f"{total - failures}/{total} 件成功")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit("未実装です。answer.py の __init__ にある raise の行を置き換えてください。")
