# 012　整数に変換できない点数を飛ばし、合格者数を返す count_passes(scores, pass_mark) を作ってください。
# 例　count_passes(["12", "欠席", "", "9", "10"], 10) → 2
#
# まず、例の5人を順に処理したときの合格者数を1人ずつ予想してください。
# 下の raise NotImplementedError は未実装の印です。この1行を自分の処理に置き換えます。
# 配布テストが scores（1人1件の文字列リスト）と pass_mark（整数の合格点）を渡します。
# ファイル操作や import は不要です。
#
# ・scores を変更せず、for で先頭から1回だけ読みます。
# ・int() で点数を整数に変換します。変換できないと int() が ValueError を出します。
#   try と except ValueError: でこの例外だけを捕まえ、その人を飛ばして次の人も調べます。
# ・変換できた点数と合格点は 0〜100 です。合格点以上の人を数え、同点でも別々に数えます。
# ・人数を整数で返します。空リストや全員欠席など、合格者がいなければ 0 です。
#
# リポジトリ直下で python3 python/course/012-count-passes/test_answer.py を実行します。
# 「8/8 件成功」が目印です。「採点して」と一緒に、テスト結果、例の5人の累計、
# for 全体を1つの try で囲み、ループの外で例外を捕まえた場合にどこで読み取りが止まるかを伝えてください。


def count_passes(scores: list[str], pass_mark: int) -> int:
    count = 0
    for score in scores:
        try:
            if int(score) >= pass_mark:
                count += 1
        except ValueError:
            pass
    return count


# 模範解答
# def count_passes(scores: list[str], pass_mark: int) -> int:
#     count = 0
#     for score in scores:
#         try:
#             points = int(score)
#         except ValueError:
#             continue
#         if points >= pass_mark:
#             count += 1
#     return count
#
# try は整数変換だけを囲む。変換できなければ continue で比較を飛ばして次の人へ進む。
# 模範解答ここまで
