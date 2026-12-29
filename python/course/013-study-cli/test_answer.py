import subprocess
import sys
from pathlib import Path


CASES = [
    (["15", "欠席", "0", "20"], "3 35"),
    ([], "0 0"),
    (["", "欠席", "2.5"], "0 0"),
    (["0", "0"], "2 0"),
    (["-1", "-20"], "0 0"),
    (["欠席", "", "-3", "9"], "1 9"),
    (["10", "10", "100"], "3 120"),
    (["8", "-2", "不明", "4", ""], "2 12"),
]


def check(script):
    for args, expected in CASES:
        result = subprocess.run(
            [sys.executable, str(script), *args], capture_output=True, text=True, timeout=5
        )
        if result.returncode and "NotImplementedError" in result.stderr:
            raise SystemExit("answer.py の main を実装してください。")
        if result.returncode:
            raise SystemExit(f"入力 {args!r}\n{result.stderr}")
        if result.stdout != expected + "\n":
            raise SystemExit(
                f"入力 {args!r}　期待 {expected!r} と改行　実際 {result.stdout!r}"
            )
    print(f"{len(CASES)}/{len(CASES)} 件成功")


if __name__ == "__main__":
    check(Path(__file__).with_name("answer.py"))
