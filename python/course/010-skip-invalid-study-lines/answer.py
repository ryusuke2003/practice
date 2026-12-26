# load_study_lines(path) を直し、分数が整数に変換できない行だけ飛ばして残りの記録を返す。
#
# records.txt の中身が "英語,10\n数学,不明\n理科,0\n" のとき
# load_study_lines("records.txt") → [("英語", 10), ("理科", 0)]
#
# UTF-8 のファイルを開く処理は用意済み。パスは文字列で受け取る。
# 各行は「科目名,分数」。科目名は空でなく、カンマは各行に1つある前提。
# int() で分数を変換できた行を (科目名, 分数) にして、元の順に返す。
# 変換できなかった行の後も読み続ける。同じ科目と0分も残す。有効な行がなければ []。
# 戻り値の型ヒントには、リストの中に文字列と整数のタプルが入ることまで書く。
#
# この課題で扱うのは、分数の変換に失敗したときの ValueError。
# ファイルがないと open が FileNotFoundError を出す。この場合の try / except や raise は不要。
#
# python3 python/course/010-skip-invalid-study-lines/test_answer.py
# 実行前に、上の例で修正前の関数が何を返すか予想する。
# 「採点して」と一緒に、最初の予想、どの処理で ValueError が出るか、テスト結果を伝える。


def load_study_lines(path: str) -> list[tuple[str, int]]:
    records = []
    with open(path, "r", encoding="utf-8") as file:
        try:
            for line in file:
                subject, minutes = line.split(",")
                minutes = minutes.rstrip('\n')
                try:
                    if type(int(minutes)) is int:
                        records.append((subject, int(minutes)))
                except:
                     ValueError
                     pass
        except ValueError:
            pass
    return records


# 模範解答
# def load_study_lines(path: str) -> list[tuple[str, int]]:
#     records = []
#     with open(path, "r", encoding="utf-8") as file:
#         for line in file:
#             subject, minutes_text = line.split(",")
#             try:
#                 minutes = int(minutes_text)
#             except ValueError:
#                 continue
#             records.append((subject, minutes))
#     return records
#
# int() の変換で ValueError が出た行だけ飛ばし、次の行へ進む。
# 変換は各行で一度だけ行う。ファイルがなければ open の例外がそのまま届く。
# 模範解答ここまで
