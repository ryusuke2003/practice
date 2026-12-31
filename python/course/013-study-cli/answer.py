# 端末から受け取った学習時間のうち、有効な記録の件数と合計分数を表示する main(args) を作ってください。
# 例　main(["15", "欠席", "0", "20"]) → 3 35 と1行に表示
#
# 12月30日分・目安25分。answer.py の main に引数と戻り値の型ヒントを付け、raise NotImplementedError（未実装の印）を自分の処理に置き換えます。
#
# - args は文字列のリストです。先頭から1回だけ読み、各要素を int() で整数に変換します。
# - int() が出す ValueError だけを捕まえます。変換できない記録と負の数は飛ばし、後続も調べます。0 分は1件です。
# - print(件数, 合計分数) は2つの値を半角スペースで区切り、最後に改行します。集計後に1回だけ表示し、有効な記録がなければ 0 0 と表示します。戻り値は None（値を返さない関数の型ヒントは -> None）です。
#
# リポジトリ直下で次の2つを順に実行します。1つ目は例の動作確認、2つ目は配布テストです。
#
# python3 python/course/013-study-cli/answer.py 15 欠席 0 20
# python3 python/course/013-study-cli/test_answer.py
#
# 提出時は「採点して」と一緒に、テスト結果、自分で試した別の入力と期待する表示・理由を伝えてください。変換に失敗したとき、ループ内で try〜except の後に集計処理があると、except 内の pass と continue で何が変わるかも一言で説明してください。
#
# ## 用意済みの処理
#
# 端末からコマンドで操作する仕組みを CLI と呼びます。末尾の if __name__ == "__main__": はこのファイルを直接実行したときだけ中の処理を動かします。sys.argv はファイル名と後ろに並べた引数を文字列で持つリストです。[1:] は先頭のファイル名を除いた部分を取り出し、main に渡します。ここは編集不要です。
#
# 配布テストはコマンドを別のプロセスで実行し、正常に終了したかと標準出力（print の表示先）の内容を確認します。全件通ると「8/8 件成功」と表示します。
#
# 参考　[Python 公式 sys.argv](https://docs.python.org/ja/3/library/sys.html#sys.argv)（ページ内検索は sys.argv）。資料を使った場合は URL と、何を確かめるために選び、何が分かったかも添えてください。


import sys


def main(args: list[str]) -> None:
    count = 0
    sum = 0
    for arg in args:
        try:
            time = int(arg)
            if time >= 0:
                count += 1
                sum += time
        except ValueError:
            continue
    if count == 0 and sum == 0:
        print(0, 0)
    else:
        print(count, sum)
        
if __name__ == "__main__":
    main(sys.argv[1:])


# 模範解答
# def main(args: list[str]) -> None:
#     count = 0
#     total = 0
#     for arg in args:
#         try:
#             minutes = int(arg)
#         except ValueError:
#             continue
#         if minutes < 0:
#             continue
#         count += 1
#         total += minutes
#     print(count, total)
#
# int("-3") は成功する。負の数は minutes < 0 で除くので、-3 -1 10 の表示は 1 10。
# int("欠席") は ValueError を出す。continue は今回の残りを飛ばして次の引数へ進む。
# ここで pass にすると、変換に失敗しても下の minutes < 0 の判定に進んでしまう。
# 有効な記録がなければ count と total はどちらも 0 のままなので、表示は最後の 1 回でよい。
# 模範解答ここまで
