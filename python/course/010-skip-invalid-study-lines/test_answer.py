from pathlib import Path
from tempfile import TemporaryDirectory
from typing import get_args, get_origin, get_type_hints

from answer import load_study_lines


CASES = [
    ("すべて有効", "英語,5\n英語,0\n数学,12", [("英語", 5), ("英語", 0), ("数学", 12)]),
    ("途中に無効な行", "英語,10\n数学,不明\n理科,0\n", [("英語", 10), ("理科", 0)]),
    ("最初と最後が無効", "数学,\n歴史,15\n英語,2.5\n", [("歴史", 15)]),
    ("すべて無効", "英語,不明\n数学,\n", []),
    ("空のファイル", "", []),
]


def main():
    with TemporaryDirectory() as directory:
        folder = Path(directory)
        for label, content, expected in CASES:
            path = folder / f"{label}.txt"
            path.write_text(content, encoding="utf-8")
            actual = load_study_lines(str(path))
            assert type(actual) is list and actual == expected, (
                f"{label} → 期待 {expected!r}、実際 {actual!r}"
            )
            for subject, minutes in actual:
                assert type(subject) is str and type(minutes) is int, (
                    f"{label} → 1件の型は文字列と整数のタプルです。実際 {(subject, minutes)!r}"
                )

        try:
            load_study_lines(str(folder / "存在しない.txt"))
        except FileNotFoundError:
            pass
        else:
            raise AssertionError("ファイルがない場合は FileNotFoundError が届くはずです。")

    hints = get_type_hints(load_study_lines)
    assert hints.get("path") is str, "パスの型ヒントは str です。"
    return_type = hints.get("return")
    element_types = get_args(return_type)
    assert (
        get_origin(return_type) is list
        and len(element_types) == 1
        and get_origin(element_types[0]) is tuple
        and get_args(element_types[0]) == (str, int)
    ), "戻り値は文字列と整数のタプルを並べたリストです。要素の型まで書いてください。"

    total = len(CASES) + 2
    print(f"{total}/{total} 件成功")


if __name__ == "__main__":
    main()
