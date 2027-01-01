# study_totals を直し、科目別に学習時間を集計する（README込みで約25分）。
# 入力例　[("数学", "15"), ("英語", "欠席"), ("数学", "-3"), ("英語", "10")]
# 修正後の表示　15 10（テストが各科目の合計分数 minutes を表示）
# 各科目は0分から始め、整数に変換できない値と負数だけを飛ばす。
# 数学、英語の順に2つの Subject を返す。片方の変更は他方に影響させない。
# 修正前の表示を予想し、修正前後にリポジトリ直下でテスト（目標 8/8）。
# python3 python/course/014-subject-instances/test_answer.py
# 提出　予想と実際、原因と修正理由、テスト結果、"欠席" と "-3" を除く箇所。

class Subject:
    pass


def study_totals(records: list[tuple[str, str]]) -> tuple[Subject, Subject]:
    math = Subject()
    english = Subject()
    math.minutes = 0
    english.minutes = 0

    for name, raw_minutes in records:
        try:
            minutes = int(raw_minutes)
        except ValueError:
            continue
        if minutes < 0:
            continue
        if name == "数学":
            math.minutes += minutes
        else:
            english.minutes += minutes

    return math, english


# 模範解答
# def study_totals(records: list[tuple[str, str]]) -> tuple[Subject, Subject]:
#     math = Subject()
#     english = Subject()
#     math.minutes = 0
#     english.minutes = 0
#
#     for name, raw_minutes in records:
#         try:
#             minutes = int(raw_minutes)
#         except ValueError:
#             continue
#         if minutes < 0:
#             continue
#         if name == "数学":
#             math.minutes += minutes
#         else:
#             english.minutes += minutes
#
#     return math, english
#
# english = math では両方の名前が同じインスタンスを指し、15分と10分が同じ minutes に加わる。
# Subject() を科目ごとに呼ぶと、片方の minutes を変えてももう片方は変わらない。
# int("欠席") は整数に変換できず ValueError が出るため、except 内の continue で飛ばす。
# int("-3") は整数の -3 を返す。学習時間に負数を使えないので、if minutes < 0 で飛ばす。
# 模範解答ここまで
