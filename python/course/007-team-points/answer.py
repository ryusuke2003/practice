# 007 チームごとの得点を集計する
# 2026-12-21・Python・約10〜15分。実行結果を予測してからコードを修正します。
#
# summarize_team_points(records) は、(チーム名, 得点) の組のリストを受け取り、
# チーム名ごとに {"points": 合計得点, "games": 試合数} を持つ辞書を返します。
# チーム名は空でない文字列、得点は0以上の整数です。0点でも1試合と数えます。
# 同じチームの記録が離れていてもまとめます。得点と試合数はどちらも整数です。
# 入力は先頭から一度たどり、変更しません。仕様外の入力への対応は不要です。
#
# summarize_team_points([("青", 0), ("赤", 4), ("青", 4)])
# → {"青": {"points": 4, "games": 2}, "赤": {"points": 4, "games": 1}}
# summarize_team_points([]) → {}
#
# 1. 実行前に、1件目 ("青", 0) を処理するときの totals の値と、どの行まで進むかを予測します。
# 2. python3 python/course/007-team-points/test_answer.py で予測を確かめます。
#    必要なら help(dict) でキーを読む操作と値を代入する操作を確認します。
# 3. このファイルを修正し、同じテストを実行します。例の1件目と3件目の処理直後の
#    totals["青"] の値を確かめます。
#
# 「採点して」と一緒に、修正前の予測と原因、修正後のテスト結果を共有してください。


def summarize_team_points(records):
    totals = {}
    for team, points in records:
        if team not in totals:
            totals[team]["points"] = 0
            totals[team]["games"] = 0
        totals[team]["points"] += points
        totals[team]["games"] += 1
    return totals
