# 001 一覧のページ数を返す（目安15〜20分）
#
# 学習記録を一覧表示するとき、最後のページが何ページ目かを返す。
# total: 総件数（0〜100万の整数）
# per_page: 1ページの表示件数（1〜100の整数）
# 戻り値: ページ数を表す整数。範囲外の入力は扱わない。
# 例: (21, 10) → 3、(20, 10) → 2、(0, 10) → 0。
#
# 標準ライブラリ math を使う。公式資料を開き、ページ内検索で ceil と floor を比べる。
# https://docs.python.org/ja/3/library/math.html
# それぞれに 2.1 を渡した結果を予想し、使う関数を選ぶ。
#
# テスト（リポジトリ直下）: python3 python/course/001-pages/test_answer.py
# 自己確認: 整数を返しているか。割り切れる場合と1件余る場合の違いは何か。
# 提出: answer.py のコード、テスト結果、関数を選んだ理由をチャットに送る。
# このファイルは採点後に進捗と一緒に GitHub に保存されます。

from math import ceil

def page_count(total, per_page):
    return ceil(total/per_page)
