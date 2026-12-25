# JSON ファイルを読み込んで学習記録をタプルのリストで返す load_study_records(path) を作る。
#
# records.json の中身は [{"subject": "英語", "minutes": 0}]
# load_study_records("records.json")  → [("英語", 0)]
#
# パスは文字列。UTF-8 のファイルを読み取り専用で開き、読み込み後は閉じる。
# json.load で読み込む。JSON は配列で、各要素の subject は文字列、minutes は 0 以上の整数。
# (科目名, 分数) に変換して元の順で返す。同じ科目や 0 分の記録も残す。空なら []。
# 構文が正しければ、指定どおりの形と型が入っている前提でよい。
# 引数と戻り値に型ヒントを書く。
#
# python3 python/course/009-load-study-records/test_answer.py
# 配布テストが一時ファイルを用意してパスを渡し、戻り値や例外の種類を確認する。
# エラー時のために try / except や raise を追加する必要はない。
# ファイルがなければ open が FileNotFoundError を、JSON の構文が壊れていれば
# json.load が json.JSONDecodeError を出す。その例外は自動でテスト側に届く。
# 読み込んだ直後の 1 件と、関数が返す 1 件の型を確認する。
# 「採点して」と一緒に、テスト結果、確認した型、参考資料の URL と選んだ理由を伝える。
#
# json.load の引数と変換表を探す。https://docs.python.org/ja/3/library/json.html#json.load
# encoding と with を探す。https://docs.python.org/ja/3/tutorial/inputoutput.html#reading-and-writing-files

import json

def load_study_records(path: str) -> list:
    with open(path, "r", encoding="utf-8") as f:
            json_load = json.load(f)
    records = []
    for data in json_load:
        records.append((data["subject"], data["minutes"]))
    return records

# 模範解答
# import json
#
# def load_study_records(path: str) -> list[tuple[str, int]]:
#     with open(path, "r", encoding="utf-8") as file:
#         data = json.load(file)
#
#     records = []
#     for record in data:
#         records.append((record["subject"], record["minutes"]))
#     return records
#
# with を抜けると、読み込みに失敗した場合もファイルを閉じる。
# open と json.load が出した例外はそのまま呼び出し元に伝わる。
# 読み込んだ各辞書を (科目名, 分数) のタプルにして、元の順に並べる。
# 模範解答ここまで
