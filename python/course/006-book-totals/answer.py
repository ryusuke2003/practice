# 006　本ごとの読書記録を集計する
# 2026-12-19・Python・約25分。辞書での集計を型ヒントとテストまで仕上げます。
#
# summarize_reading_by_book(records) は、本ごとの合計ページ数と記録回数を辞書で返します。
# records は ("本のタイトル", "ページ数") の組を並べたリストです。
# タイトルは空でない文字列です。ページ数はフォームから受け取る文字列で、
# 0以上の整数を表す半角数字が入っています。
# 結果はタイトルをキーとし、各タイトルに {"pages": 合計ページ数, "sessions": 記録回数}
# を持つ辞書です。合計ページ数と記録回数はどちらも整数です。
# 同じタイトルの記録が離れていても、その本にまとめます。
# 0ページの記録も1回として数え、0ページの記録しかない本も含めます。
# キーの順序は自由です。空のリストには空の辞書を返します。
# 入力リストは先頭から一度だけたどり、書き換えません。仕様外の対応は不要です。
#
# summarize_reading_by_book([("Python", "8"), ("散歩", "4"), ("Python", "12")])
# → {"Python": {"pages": 20, "sessions": 2}, "散歩": {"pages": 4, "sessions": 1}}
# summarize_reading_by_book([("短編集", "0"), ("短編集", "0")])
# → {"短編集": {"pages": 0, "sessions": 2}}
# summarize_reading_by_book([]) → {}
#
# 1. 辞書にタイトルごとの合計ページ数と記録回数を持ちます。辞書の値に辞書を入れられます。
#    必要なら help(dict) を参照してください。
# 2. 引数と戻り値に型ヒントを付けます。引数にはフォームから受け取る型を書きます。
#    2要素の組は tuple[1つ目の型, 2つ目の型]、そのリストは list[要素の型]、
#    辞書は dict[キーの型, 値の型] と書きます。
# 3. 末尾の pass を消し、自作テストを1件書きます。2冊の合計ページ数が同じでも、
#    片方に0ページの記録があるため、記録回数は異なる入力を作ります。
#    結果が期待する辞書と等しいか、片方の本の pages と sessions がそれぞれ int 型かを確認します。
# 4. リポジトリ直下で自作テストと配布テストを実行します。
#    python3 python/course/006-book-totals/answer.py
#    python3 python/course/006-book-totals/test_answer.py
#
# 「採点して」と一緒に、保存した answer.py とテスト結果を共有します。
# 最初の例で3件目の処理前後に "Python" の pages と sessions がどう変わるかと、
# 入力と戻り値でページ数の型が異なる理由も添えます。


def summarize_reading_by_book(records):
    result = {}
    for title, page in records:
        if title not in result.keys():
            result[title] = int(page)
        else:
            result[title] += int(page)
    return result
        

if __name__ == "__main__":
    pass


# 模範解答
# def summarize_reading_by_book(
#     records: list[tuple[str, str]],
# ) -> dict[str, dict[str, int]]:
#     result = {}
#     for title, page in records:
#         if title not in result:
#             result[title] = {"pages": 0, "sessions": 0}
#         result[title]["pages"] += int(page)
#         result[title]["sessions"] += 1
#     return result
#
# 初めて出てきた本に、合計と回数を入れる辞書を作る。
# 各記録で同じ2項目を更新するので、0ページでも回数は1増える。
# 入力のページ数は文字列で、加算する前に整数に変換する。
# 模範解答ここまで
