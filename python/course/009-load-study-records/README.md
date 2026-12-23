# 009 JSON ファイルから学習記録を読み込む

[answer.py](answer.py) に、JSON ファイルを読み込んで学習記録をタプルのリストで返す `load_study_records(path)` を作ってください。

```python
# records.json の中身は [{"subject": "英語", "minutes": 0}]
load_study_records("records.json")
# → [("英語", 0)]
```

- パスは文字列で受け取り、UTF-8 のファイルを読み取り専用で開きます。読み込みが終わったらファイルを閉じます。
- JSON は配列で、各要素には文字列の `subject` と 0 以上の整数の `minutes` が入っています。各要素を `(科目名, 分数)` に変換し、元の順で返します。同じ科目の記録も 0 分の記録も残します。空の配列なら `[]` を返します。
- ファイルがなければ `FileNotFoundError`、JSON の構文が壊れていれば `json.JSONDecodeError` が呼び出し元に伝わるようにします。構文が正しい場合は指定どおりの形と型が入っている前提で構いません。
- 引数と戻り値に型ヒントを書きます。

目安は 20〜25 分です。リポジトリのルートで実行してください。

```sh
python3 python/course/009-load-study-records/test_answer.py
```

配布テストでは、日本語の科目名、0 分、重複、空の配列、読み込みに失敗する場合、型ヒントの有無を確認できます。読み込んだ直後の 1 件と、関数が返す 1 件の型を確認してください。

公式資料では `json.load` の引数と変換表、ファイルの節では `encoding` と `with` を探してください。[json モジュール](https://docs.python.org/ja/3/library/json.html#json.load) ／ [ファイルの読み書き](https://docs.python.org/ja/3/tutorial/inputoutput.html#reading-and-writing-files)

提出時は「採点して」と一緒に、テスト結果、読み込んだ直後と戻り値の 1 件の型、参考にした資料の URL と選んだ理由を伝えてください。
