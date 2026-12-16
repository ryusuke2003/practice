from answer import completed_minutes


CASES = [(0, 0), (1, 0), (59, 0), (60, 1), (61, 1),
         (119, 1), (120, 2), (86399, 1439), (86400, 1440)]


def main():
    failures = 0
    for seconds, expected in CASES:
        try:
            actual = completed_minutes(seconds)
        except NotImplementedError:
            raise SystemExit("未実装です。answer.py の completed_minutes を実装してください。")
        if type(actual) is not int or actual != expected:
            failures += 1
            print(f"{seconds}秒 → 期待 {expected} (int), "
                  f"実際 {actual!r} ({type(actual).__name__})")
    print(f"{len(CASES) - failures}/{len(CASES)} 件成功")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
