# Practice

「問題作って」「次の問題」「採点して」は Python 1 問が標準。Go は明示時のみ。
毎回このリポジトリの [.agents/skills/daily-go-python-practice/SKILL.md](.agents/skills/daily-go-python-practice/SKILL.md) と、Python では [進捗](python/progress.md) を先に読む。旧版の同名スキルと異なる場合はこの運用を採用する。
ChatGPT・Codex ともに、Python の実装・修正課題は説明入りの解答用ファイルを上記スキルに従って毎回用意する。課題フォルダ直下の `answer.py` を開いて始める形とし、README だけで済ませたり、リネームを求めたりしない。
旧ログ、解答、個人情報を公開しない。解答例は求められるまで書かない。

## 採点後の自動プッシュ

Python の採点・再採点が終わったら、毎回、追加の指示を待たずに `python/progress.md` の今回の採点に関する変更だけを GitHub の `ryusuke2003/practice` の `main` にコミットしてプッシュする。テストの実行だけでは採点扱いにしない。
更新前にリモートの最新版と差分を確認し、同じ提出を二重に記録しない。本人の解答、模範解答、個人情報、無関係な変更や未送信のコミットを含めない。競合時は強制プッシュしない。
反映後は GitHub 上の進捗を確認し、採点結果と一緒に成否を伝える。失敗時はローカルの記録を残し、未反映の理由を伝える。
