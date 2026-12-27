# check_study_lines(load_study_lines, path) に、不正な行の後も読めるか確かめるテストを1件書く。
#
# 比較の例。ファイルが "音楽,12\n" なら、読み込みの期待値は [("音楽", 12)]。
#
# まず同じフォルダの README.md「テストを書く前に」で、例外が起きた後の実行順を確認する。
# int() が出す ValueError は読み込み関数が捕まえる。修正前は読み込みを終え、修正後は次の行に進む。
# 戻り値と期待値が違うと assert が AssertionError を出す。修正前のこの例外は配布テストが捕まえる。
# 下の raise NotImplementedError をテストに置き換える。try / except や raise を書く必要はない。
#
# 今回の入力は「変換できない分数の行が2行続き、その直後に0分の行がある」
# UTF-8のテキストにする。各行は「科目名,分数」。科目名や不正な分数の値は自分で決める。
# ほかに有効な行を入れてもよい。分数を整数に変換できた行だけを期待値に含める。
# path.write_text(入力文字列, encoding="utf-8") で入力を書き込む。
# load_study_lines(str(path)) を呼び、戻り値と自分で書いた期待値を assert で比べる。
# 期待値は (科目名の文字列, 分数の整数) のタプルを、元の順に並べたリスト。
# 配布テストが一時パスを用意し、010の修正前と修正後の関数で同じテストを実行する。
# 自分で書くのは入力と期待値、呼び出し、assert。ファイルの後片付けは配布テストが行う。
#
# python3 python/course/011-study-lines-regression/test_answer.py
# 「採点して」と一緒に、入力と期待値を選んだ理由、修正前後の結果を伝える。


def check_study_lines(load_study_lines, path) -> None:
    raise NotImplementedError
