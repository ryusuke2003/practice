# 011 読み込みの回帰テストを1件書く

[answer.py](answer.py) の `check_study_lines(load_study_lines, path)` に、不正な行の後も読めることを確かめるテストを1件書いてください。

```python
# 比較の例。ファイルの中身が "音楽,12\n" の場合
load_study_lines(str(path))
# → [("音楽", 12)]
```

## テストを書く前に

まず次の例で、`"12"` と `"不明"` のそれぞれで何が表示されるか予想してください。ターミナルで `python3` を起動して試せます。この例は `answer.py` に書く必要はありません。

```python
def show_minutes(text):
    try:
        minutes = int(text)
        print(minutes, "分")
    except ValueError:
        print("数字で入力してください")
    print("終了")

show_minutes("12")
show_minutes("不明")
```

`int("不明")` は整数を返せず、Python に用意されている例外 `ValueError` を出します。Python は `try` の残りを飛ばし、種類が合う `except` の中を実行します。その後は「終了」の行に進みます。

次に `except ValueError:` を `except TypeError:` に変えて、もう一度 `show_minutes("不明")` を試してください。種類が合わないので「終了」には進まず、例外が関数を呼んだ側に伝わります。表示されたエラーの最後の行で種類を、その上で失敗した行を確認してください。

## テストの条件

1. 今回は、**分数を整数に変換できない行が2行続き、その直後に0分の行がある**入力を考えます。各行の形式は `科目名,分数` です。科目名や不正な分数の値は自分で決めます。
2. 渡された `path` に `path.write_text(入力文字列, encoding="utf-8")` でデータを書き、渡された関数を `load_study_lines(str(path))` で呼びます。
3. 分数を整数に変換できた行だけを期待値に含めます。`(科目名の文字列, 分数の整数)` のタプルを元の順に並べたリストを作り、実際の戻り値と `assert` で比較します。

配布テストが一時ファイルのパスと、010の修正前・修正後の読み込み関数を渡します。ファイルの後片付けも配布テストが行います。

- 分数を変換できないときの `ValueError` は読み込み関数の中で捕まえます。修正前はそこで読み込みを終え、修正後は次の行に進みます。
- 戻り値と期待値が違うと、`assert` が `AssertionError` を出します。修正前のこの例外は配布テストが捕まえます。自分で `try` / `except` や `raise` を書く必要はありません。

目安は例の確認を含めて25〜30分です。`python3` の対話画面は `exit()` で終了し、リポジトリのルートで実行します。

```sh
python3 python/course/011-study-lines-regression/test_answer.py
```

修正前で `AssertionError` が出て、修正後で通れば、010の不具合を検出できています。提出時は「採点して」と一緒に、入力と期待値を選んだ理由、修正前後の結果を伝えてください。
