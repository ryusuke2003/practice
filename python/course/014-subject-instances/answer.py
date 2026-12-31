# 数学と英語の学習時間を別々に集計できるよう、answer.py の study_totals(records) を直してください。
#
# records = [("数学", "15"), ("英語", "欠席"), ("数学", "-3"), ("英語", "10")]
# math, english = study_totals(records)
# print(math.minutes, english.minutes)  # 期待する表示は 15 10
#
# 2027年1月1日分・目安25分。まず、修正前に上の例で何と表示されるか予想します。
# テストで確かめてから、answer.py の関数内だけを必要最小限に直してください。
#
# - 配布テストが records に科目名と分数のペアをリストで渡します。
#   どちらも文字列で、科目は数学と英語の2種類です。
# - 各科目は0分から始めます。int() で変換できない記録と負の分数は飛ばし、
#   その後も集計します。0分は有効です。
# - class Subject: は科目を表す型（クラス）を定義します。中の pass は何もしません。
#   Subject() を呼ぶと、この型のオブジェクト（インスタンス）が1つできます。
# - 数学と英語で別々のインスタンスを使います。例えば math.minutes で数学の合計分数を読み書きします。
#   片方の分数を変えても、もう片方の分数は変わらないようにします。
# - 戻り値は数学、英語の順に並べた2つのインスタンスのタプルです。
#   例の math, english = ... はその順で受け取る書き方です。
#
# リポジトリ直下で修正前と修正後に実行します。
#
# python3 python/course/014-subject-instances/test_answer.py
#
# 「採点して」と一緒に、最初の予想と実際の表示、不具合の原因と修正理由、修正後のテスト結果を伝えてください。
# 013の復習として、例の "欠席" と "-3" がそれぞれどこで集計から外れるかも一言ずつ添えます。
#
# 配布テストの見方
#
# テストは最初に例の表示を出し、戻り値の型と分数を確認します。
# 空のリストなら両方とも0分です。そこから数学だけに5分足し、英語が0分のままかも調べます。
# 表示と確認用の加算はテスト側が行います。8/8 件成功 が完了の目印です。
#
# 修正前の原本は before.py に残してあります。


class Subject:
    pass


def study_totals(records: list[tuple[str, str]]) -> tuple[Subject, Subject]:
    math = Subject()
    english = math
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
