from answer import count_passes


CASES = [
    ("全員に点数がある", ["45", "62", "81"], 60, 2),
    ("異なる桁数と連続する欠損", ["12", "欠席", "", "9", "10"], 10, 2),
    ("合格点の直前・同点・直後", ["79", "80", "80", "81"], 80, 3),
    ("欠席と0点", ["欠席", "0", "0"], 0, 2),
    ("空のリスト", [], 50, 0),
    ("すべて変換できない", ["未採点", "3.5", ""], 0, 0),
    ("最後の人だけ合格", ["99", "欠席", "未採点", "100"], 100, 1),
    ("全員が合格点未満", ["0", "8", "9"], 10, 0),
]


def main():
    for label, scores, pass_mark, expected in CASES:
        original = scores.copy()
        try:
            actual = count_passes(scores, pass_mark)
        except NotImplementedError:
            raise SystemExit(
                "answer.py の count_passes に合格者数を数える処理を書いてください。"
            ) from None

        assert scores == original, f"{label}　入力のリストが変わっています。"
        assert type(actual) is int and actual == expected, (
            f"{label}　count_passes({original!r}, {pass_mark}) "
            f"→ 期待 {expected} (int)、実際 {actual!r} ({type(actual).__name__})"
        )
    print(f"{len(CASES)}/{len(CASES)} 件成功")


if __name__ == "__main__":
    main()
