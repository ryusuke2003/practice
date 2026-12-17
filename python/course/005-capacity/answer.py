# 005　勉強会の定員を超えた？
#
# 20〜30分・予測と修正。編集するのは answer.py だけです。before.py は修正前の原本です。
#
# ## 仕様
# フォームの申込人数と定員から、全員参加できるかを判定します。
# can_join(requested, capacity) の引数は順に申込人数と定員です。
# どちらも 0〜999 の整数を表す半角数字の文字列で、先頭に余分なゼロはありません。
# 申込人数が定員以下なら True、超えたら False を bool 型で返します。範囲外の対応は不要です。
# 例は ("3", "5") → True、("5", "5") → True、("6", "5") → False です。
#
# ## 1　実行前に予測する（5分）
# 桁数が違う2つの入力で、今の関数が仕様と違う結果を返す組を1つ選びます。
# その組について引数の値と型、修正前の戻り値の予想と型、仕様上の期待値と型をメモします。
#
# requsted: str = "30", capacity: str = "200"
# 戻り値の予想はfalse,bool型　期待値はtrue,bool型
#
# ## 2　自分のテストを書く（10分）
# answer.py 末尾の pass を消し、同じ字下げ（空白4つ）で次の2件を書きます。import は不要です。
# - 1件目は上で選んだ不具合の再現例です。
# - 2件目は定員を 20〜90 から自分で選び、申込人数を定員の1人下か1人上にした未配布の例です。
# 各例で expected に手で決めた期待値、actual に関数を呼んだ結果を代入します。
# 値の一致と、type(actual) が仕様の型そのものかを別々の assert で確認します。
# 無関係な例（文字数）　`expected = 3; actual = len("abc"); assert actual == expected`
# assert は条件が真なら次へ進み、偽なら AssertionError で止まります。
# 1.0 == 1 も True なので値だけでは型を保証できません。型の確認には type(値) is 型名 を使えます。
#
# ## 3　失敗を確かめ、直す（10分）
# 以下はすべてリポジトリ直下で実行します。自分のテストは A、配布テストは B です。
#
# A　`python3 python/course/005-capacity/answer.py`
#
# B　`python3 python/course/005-capacity/test_answer.py`
#
# 1. A の1件目が失敗することを確認します。通ったら入力と期待値を見直します。B でも不具合を確認します。
# 2. 関数名と引数名を保ち、両引数と戻り値に型ヒントを付け、必要最小限の修正をします。
# 3. A と B を再実行します。A は2件を書いた状態で何も表示されず正常終了すれば成功です。
# 4. 2件目の expected だけを一時的に逆の真偽値にして A で AssertionError を確認します。
# 5. 正しい期待値に戻し、もう一度 A が成功することを確かめます。
#
# ## 提出
# 「採点して」と一緒に修正とテストを保存した answer.py、予測、A と B の結果、わざと失敗させて戻した結果を共有します。
# 元の比較がずれた理由、修正後に比較する値と型、型ヒントだけで直るかを一言ずつ添えてください。
# 必要なら Python 公式資料で「文字列の比較」「型注釈」「assert 文」を調べ、使った資料やヒントも教えてください。


def can_join(requested: int, capacity:int) -> bool:
    return int(requested) <= int(capacity)


if __name__ == "__main__":
   expected = True
   actual = can_join("30", "200")
   assert actual == expected
   assert type(actual) is bool

   expected = True
   actual = can_join(29, 30)
   assert actual == expected
   assert type(actual) is bool

# 模範解答
# def can_join(requested: str, capacity: str) -> bool:
#     return int(requested) <= int(capacity)
#
# 文字列は左から比べ、最初に違う文字で順序が決まる。
# "30" と "200" は先頭の "3" が "2" より大きいので、変換前は False。
# 引数は仕様どおり str で受け取り、int に変換して人数を比較する。
# 型ヒントは受け取る型と返す型を示す。変換は int() が行う。
# 境界テストにも can_join("29", "30") のように文字列を渡す。
# 模範解答ここまで
