# 004　録音時間を分で表示する
#
# 20〜30分・関数と公式資料の復習
#
# 語学練習の録音一覧に、録音が何分続いたかを表示します。
# 1分に満たない端数は表示に含めません。例えば119秒は1分59秒なので、表示するのは1です。
#
# ## 実装
# answer.py の completed_minutes(seconds: int) -> int を実装します。
# - seconds は0〜86400の整数です。範囲外の処理は不要です。
# - 経過した分数を整数で返します。表示用の文字列や単位は付けません。
# - Python 標準の math モジュールから仕様に合う丸め関数を選んで使います。
# - 例は 0秒 → 0、59秒 → 0、60秒 → 1、119秒 → 1、120秒 → 2 です。
#
# ## 調べて確かめる
# python3 --version でバージョンを確認し、math の Python 公式資料から関数を探します。
# 実行前に、119秒と120秒で結果が変わる理由を自分の言葉で考えてください。
# リポジトリ直下から次のコマンドで値と型を確認できます。
#
# `python3 python/course/004-recording/test_answer.py`
#
# ## 自分でテストを1件書く
# 配布テストにない分の境目を一つ選び、その直前・ちょうど・直後のどれか1件を試します。
# 課題フォルダに local フォルダを作り、local/test_extra.py に次の3行を書きます。
# 1. `from answer import completed_minutes`
# 2. 選んだ秒数で関数を呼び、結果を actual に代入します。
# 3. `assert` で actual が予想した値と等しく、かつ type(actual) is int であることを確認します。
# 期待値は手計算で決めてください。リポジトリ直下で次を実行し、無出力で正常終了すれば成功です。
#
# `(cd python/course/004-recording && python3 -m local.test_extra)`
#
# ## 提出
# 「採点して」と一緒に、実装・追加テスト1件・両方の実行結果を共有してください。
# 参照した公式ページのURL、選んだ関数が端数をどう扱うか、戻り値の型と119秒・120秒の違いを添えてください。
# local 内のファイルは Git の対象外です。分かれば所要時間とヒントの有無も教えてください。

from math import floor

def completed_minutes(seconds: int) -> int:
    return floor(seconds/60)

# 模範解答
# from math import floor
#
# def completed_minutes(seconds: int) -> int:
#     return floor(seconds / 60)
#
# / の結果は float。floor はその値以下の最大の整数を返す。
# 119秒は1分59秒、120秒で初めて2分になる。
# この範囲の整数なら seconds // 60 も同じ整数を返し、浮動小数点を経由しない。
# 今回は math を使う指定があるため floor を選ぶ。
# 模範解答ここまで
