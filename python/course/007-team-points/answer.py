# 007 チームごとの得点を集計する
# summarize_team_points を、チームごとの合計得点と試合数を返すように直す。
#
# summarize_team_points([("青", 0), ("赤", 4), ("青", 4)])
# → {"青": {"points": 4, "games": 2}, "赤": {"points": 4, "games": 1}}
#
# 1 組が 1 試合。0 点も数え、離れている同じチームの記録もまとめる。
# 空なら {} を返す。入力は変更せずに 1 周で処理する。
# チーム名は空でない文字列、得点は 0 以上の整数。集計値はどちらも整数で返す。
#
# 1. 実行前に、最初の試合で totals がどうなるか、どの行まで進むかを予想する。
# 2. 下のテストで確かめ、関数を直して同じテストを通す。
# 3. 修正後、例の 1 件目と 3 件目の処理直後の totals["青"] を確認する。
#
# python3 python/course/007-team-points/test_answer.py
# 「採点して」と一緒に、最初の予想・エラーの原因・修正後のテスト結果を伝える。


def summarize_team_points(records):
    totals = {}
    for team, points in records:
        if team not in totals:
            totals[team] = {}
            totals[team]["points"] = 0
            totals[team]["games"] = 0
        totals[team]["points"] += points
        totals[team]["games"] += 1
    return totals


# 模範解答
# 初登場のチームは、先に合計得点と試合数を持つ辞書を登録する。
# def summarize_team_points(records):
#     totals = {}
#     for team, points in records:
#         if team not in totals:
#             totals[team] = {"points": 0, "games": 0}
#         totals[team]["points"] += points
#         totals[team]["games"] += 1
#     return totals
# 模範解答ここまで
