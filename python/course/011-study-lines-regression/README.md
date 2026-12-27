# 011 不正な行のあとも読み込めるかテストする

[answer.py](answer.py) の `check_study_lines` に、010の関数が不正な2行を飛ばして次の0分の記録を返すか確かめるテストを書きます。

入力例　`"英語,不明\n数学,欠席\n音楽,0\n"` → 期待する戻り値　`[("音楽", 0)]`

**編集するのは011の `answer.py` だけです。** 010の関数を自分で `import` したり、手で `.txt` を作ったりする必要はありません。

## 010の関数はどこから来る？

Pythonでは関数そのものを引数として渡せます。[test_answer.py](test_answer.py) が010の関数を読み込み、あなたの `check_study_lines` を次のように呼びます。この2行はすでに書いてあります。

```python
check_study_lines(before, folder / "before.txt")
check_study_lines(after, folder / "after.txt")
```

| あなたの関数が受け取る引数 | 1回目 | 2回目 |
|---|---|---|
| `load_study_lines` | 010の修正前の関数（`before`） | 010の修正後の関数（`after`） |
| `path` | `before.txt` の保存先 | `after.txt` の保存先 |

関数の中で `load_study_lines(str(path))` と書くと、その回に渡された関数がファイルを読みます。これで同じテストを修正前後の両方に使えます。

## 自分で書くこと

1. `科目名,分数` を改行（`\n`）でつないだ文字列 `data` を作る。分数には整数に変換できない値を2行続け、その直後に0分を入れる。科目名と不正な値は自由。
2. `path.write_text(data, encoding="utf-8")` で文字列 `data` を UTF-8 で保存する。
   `path` は保存先を表す `pathlib.Path` 型の値です。[Python公式の `Path.write_text`](https://docs.python.org/ja/3/library/pathlib.html#pathlib.Path.write_text) はファイルを作り、文字列を書いて閉じます。すでにファイルがある場合は中身を上書きします。
3. `load_study_lines(str(path))` で今書いたファイルを読み、戻り値を変数に入れる。`str(path)` は010の関数に渡すために保存先を文字列に変換する。
4. 残るはずの記録を順に並べたリストを自分で書き、戻り値と等しいか `assert` で確かめる。

## 成功の見分け方

リポジトリのルートで実行すると、同じテストが010の修正前と修正後に1回ずつ走ります。

```sh
python3 python/course/011-study-lines-regression/test_answer.py
```

次の2行が出れば成功です。

```text
修正前: AssertionError を確認
修正後: テスト成功
```

修正前は最初の「不明」で読み込みが止まり、`[]` を返します。ここで `assert` が失敗すれば、音楽の記録が消えるバグを検出できています。修正後は音楽の0分が残り、同じテストが通ります。

「採点して」と一緒に、入力と期待値を選んだ理由と実行結果を送ってください。目安は25分です。

<a id="テストを書く前に"></a>

## 補足　例外の処理

分数を変換する `int` が出す `ValueError` は010の関数が処理します。修正前の `assert` が出す `AssertionError` は配布テストが処理します。自分で `try` / `except` や `raise` を書く必要はありません。

<details>
<summary>整数への変換に失敗するとどうなる？（復習用・提出不要）</summary>

次の例で、`"12"` と `"不明"` のそれぞれで何が表示されるか予想してください。ターミナルで `python3` を起動して試せます。この例は `answer.py` に書く必要はありません。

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

試し終えたら `exit()` で対話画面を閉じます。

</details>
