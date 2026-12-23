from inspect import Parameter, Signature, signature
from json import JSONDecodeError
from pathlib import Path
from tempfile import TemporaryDirectory

from answer import load_study_records


VALID_CASES = [
    (
        "複数の記録",
        '[{"subject": "英語", "minutes": 0}, {"minutes": 10, "subject": "数学"},'
        ' {"subject": "英語", "minutes": 25}]',
        [("英語", 0), ("数学", 10), ("英語", 25)],
    ),
    ("1 件", '[{"subject": "歴史", "minutes": 5}]', [("歴史", 5)]),
    ("空の配列", "[]", []),
]

ERROR_CASES = [
    ("存在しないファイル", None, FileNotFoundError),
    ("壊れた JSON", '[{"subject": "英語", "minutes": 0}', JSONDecodeError),
]


def check_cases(folder):
    for label, content, expected in VALID_CASES:
        path = folder / f"{label}.json"
        data = content.encode("utf-8")
        path.write_bytes(data)

        actual = load_study_records(str(path))
        assert type(actual) is list and actual == expected, (
            f"{label} → 期待 {expected!r}、実際 {actual!r}"
        )
        for subject, minutes in actual:
            assert type(subject) is str and type(minutes) is int, (
                f"{label} → 科目名は文字列、分数は整数。実際 {(subject, minutes)!r}"
            )
        assert path.read_bytes() == data, f"{label} → ファイルの内容が変わりました。"

    for label, content, expected_error in ERROR_CASES:
        path = folder / f"{label}.json"
        if content is not None:
            path.write_text(content, encoding="utf-8")

        try:
            load_study_records(str(path))
        except expected_error:
            continue
        raise AssertionError(f"{label} → 期待する例外は {expected_error.__name__} です。")


def main():
    try:
        with TemporaryDirectory() as directory:
            check_cases(Path(directory))
    except NotImplementedError:
        raise SystemExit("answer.py の load_study_records を実装してください。") from None

    annotations = signature(load_study_records)
    assert annotations.parameters["path"].annotation is not Parameter.empty, (
        "引数 path に型ヒントを書いてください。"
    )
    assert annotations.return_annotation is not Signature.empty, (
        "戻り値に型ヒントを書いてください。"
    )

    total = len(VALID_CASES) + len(ERROR_CASES) + 1
    print(f"{total}/{total} 件成功")


if __name__ == "__main__":
    main()
