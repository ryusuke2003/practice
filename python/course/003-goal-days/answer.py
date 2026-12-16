# 003　学習目標を達成した日数
#
# 15〜20 分・白紙実装。架空の学習記録から、目標時間に達した日を数えます。
#
# ## 仕様
# `count_goal_days(minutes: list[int], goal: int) -> int` を実装してください。
# - minutes は各日の学習時間（分）を並べたリストです。各要素は 0〜1440 の整数です。
# - goal は 1 日の目標時間（1〜1440 の整数）です。入力はすべて範囲内です。
# - goal 以上の日数を整数で返します。同じ分数でも別の日として数えます。
# - 記録が空の場合や達成日がない場合は整数の 0 を返します。
# - for と if を使い、リストを変更せずに一度だけ走査します。外部ライブラリは不要です。
#
# ## 例
# - `count_goal_days([15, 20, 35, 20], 20)` → 3（int）
# - `count_goal_days([0, 19], 20)` → 0（int）
# - `count_goal_days([], 20)` → 0（int）
#
# ## 実装と確認
# 課題直下の answer.py で関数の raise 行を自分の処理に置き換えます。
# 必要なら Python 公式チュートリアル https://docs.python.org/ja/3/tutorial/controlflow.html で「for 文」「if 文」を検索してください。
# リポジトリ直下で実行します。
#
# `python3 python/course/003-goal-days/test_answer.py`
#
# ## 自己確認と提出
# 目標ちょうどの日を含む例で、各日の処理後に日数がどう変わるか説明してください。
# 配布テストにない入力を 1 組考え、実行前に期待値と型を answer.py のコメントに書いてください。
# 「採点して」と一緒にコード・実行結果・説明を共有してください。分かれば所要時間、資料、ヒントの有無も添えてください。

from __future__ import annotations


def count_goal_days(minutes: list[int], goal: int) -> int:
    count = 0
    for minute in minutes:
        if goal <= minute:
            count += 1
        else:
            continue
    return count

# minutes: list[int] = [ 30, 100, 50 ]
# goal: int = 40
#期待値はint型で2

# 模範解答
# def count_goal_days(minutes: list[int], goal: int) -> int:
#     count = 0
#     for minute in minutes:
#         if minute >= goal:
#             count += 1
#     return count
#
# 目標と同じ日も数える。条件を満たさない日はそのまま次の反復に進む。
# 模範解答ここまで
