from pathlib import Path


CASES = [
    ([15, 20, 35, 20], 20, 3),
    ([0, 19], 20, 0),
    ([], 20, 0),
    ([1], 1, 1),
    ([1440, 1439, 1440], 1440, 2),
    ([30, 0, 10, 31], 30, 2),
    ([30, 0, 10, 31], 10, 3),
]


def check(count_goal_days):
    failures = 0
    for records, goal, expected in CASES:
        minutes = records.copy()
        actual = count_goal_days(minutes, goal)
        if type(actual) is not int or actual != expected or minutes != records:
            failures += 1
            print(f"入力 {records}, {goal} → 期待 {expected} (int), "
                  f"実際 {actual!r} ({type(actual).__name__})")
            if minutes != records:
                print("入力リストが変更されました。")
    print(f"{len(CASES) - failures}/{len(CASES)} 件成功")
    return failures


if __name__ == "__main__":
    if not Path(__file__).with_name("answer.py").is_file():
        raise SystemExit("リポジトリ直下で python3 python/course/start.py 003 を実行してください。")
    from answer import count_goal_days

    try:
        raise SystemExit(int(check(count_goal_days) > 0))
    except NotImplementedError:
        raise SystemExit("未実装です。answer.py の count_goal_days を実装してください。")
