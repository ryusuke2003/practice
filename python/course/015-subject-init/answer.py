# Subject の __init__ を実装し、科目名と学習時間の合計を保存する。
# 例　art = Subject("美術", ["12", "不明", "-4", "0", "8"])
# 期待値　art.name は "美術"、art.minutes は 20
# テストが科目名 name と、分数の文字列リスト records を渡す。
# int() で変換できない記録と負数は飛ばす。有効な記録がなければ合計は0。
# 合計は整数で、0分も有効。同じ科目名でもインスタンスごとに集計する。
# 下の raise の行を置き換え、各インスタンスに name と minutes を持たせる。
# リポジトリ直下でテスト（目標 8/8）
# python3 python/course/015-subject-init/test_answer.py
# 提出　テスト結果、self が指すもの、"不明" と "-4" の変換結果と除外理由。


class Subject:
    def __init__(self, name: str, records: list[str]) -> None:
        raise NotImplementedError
