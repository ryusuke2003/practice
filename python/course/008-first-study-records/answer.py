# 008 科目ごとの最初の学習記録を残す
# 科目ごとに最初の学習記録だけを残す first_study_records(records) を作る。
#
# first_study_records([("英語", 0), ("数学", 10), ("英語", 25)])
# → [("英語", 0), ("数学", 10)]
#
# 1 件は (科目名, 学習時間)。科目名は文字列、学習時間は 0 以上の整数（分）。
# 0 分も含め、科目を最初に見た順にリストで返す。空なら []。
# 入力は変更せず、1 周で処理する。
# 出てきた科目名は set で管理する。引数と戻り値に型ヒントを書く。
# 集合の操作を調べるには help(set)。
#
# python3 python/course/008-first-study-records/test_answer.py
# 0 分の最初の記録が残ることを確認する。
# 「採点して」と一緒に、テスト結果と重複の判定に set を使える理由を伝える。


def first_study_records(records):
    raise NotImplementedError
