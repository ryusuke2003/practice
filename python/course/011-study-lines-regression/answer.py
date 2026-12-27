# check_study_lines に、010の関数が不正な2行を飛ばして次の0分の行を読めるか確かめるテストを書く。
# 例 "英語,不明\n数学,欠席\n音楽,0\n" → [("音楽", 0)]
#
# test_answer.py が010の関数を読み込み、下の check_study_lines を呼ぶ。自分で import する必要はない。
# 第1引数 load_study_lines は読み込み関数そのもの（1回目は修正前、2回目は修正後）。
# 第2引数 path は保存先を表す pathlib.Path 型の値。
#
# 1. 「科目名,分数」を改行（\n）でつないだ文字列 data を作る。分数は整数にできない値が2行、直後に0分。
# 2. path.write_text(data, encoding="utf-8") で文字列 data を UTF-8 で保存する。
#    write_text はファイルを作り、文字列を書いて閉じる。すでにある場合は上書きする。
#    https://docs.python.org/ja/3/library/pathlib.html#pathlib.Path.write_text
# 3. 受け取った関数を load_study_lines(str(path)) で呼び、戻り値を変数に入れる。
# 4. 残るはずの記録を順に並べたリストを自分で書き、戻り値と等しいか assert で確かめる。
#
# int が出す ValueError は010の関数が処理する。try / except や raise は不要。
# python3 python/course/011-study-lines-regression/test_answer.py
# 修正前に assert が失敗し、修正後に通れば成功。「採点して」に入力と期待値を選んだ理由と実行結果を添える。

data = "英語,不明\n数学,欠席\n音楽,0\n"

def check_study_lines(load_study_lines, path) -> None:
    path.write_text(data, encoding="utf-8")
    answer = load_study_lines(str(path))
    expected = [("音楽", 0)]
    assert answer == expected


# 模範解答
# def check_study_lines(load_study_lines, path) -> None:
#     data = "英語,不明\n数学,欠席\n音楽,0\n"
#     path.write_text(data, encoding="utf-8")
#     actual = load_study_lines(str(path))
#     expected = [("音楽", 0)]
#     assert actual == expected
#
# 「不明」と「欠席」は整数に変換できないが、0 分は有効な記録なので残す。
# 修正前は最初の行で読み込みが止まり、[] が返るので assert が失敗する。
# 修正後は 3 行目まで読み込めるので、同じ期待値でテストが通る。
# 模範解答ここまで
