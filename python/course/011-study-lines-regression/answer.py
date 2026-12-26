# check_study_lines(load_study_lines, path) に、不正な行の後も読めるか確かめるテストを1件書く。
#
# 比較の例。ファイルが "音楽,12\n" なら、読み込みの期待値は [("音楽", 12)]。
#
# 今回の入力は「変換できない分数の行が2行続き、その直後に0分の行がある」
# UTF-8のテキストにする。科目名、不正な分数、ほかに有効な行を入れるかは自分で決める。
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
