from answer import first_goal_day


CASES = [
    ([], "1", 0),
    ([0, 0], "1", 0),
    ([9, 2], "8", 1),
    ([4, 6, 5], "10", 2),
    ([3, 8], "10", 2),
    ([3, 6], "10", 0),
    ([0, 5, 0, 6], "11", 4),
    ([2, 4, 8], "13", 3),
]


def main():
    failures = 0
    for daily_pages, goal, expected in CASES:
        pages = daily_pages.copy()
        try:
            actual = first_goal_day(pages, goal)
        except NotImplementedError:
            raise SystemExit("answer.py の first_goal_day を実装してください。")
        if type(actual) is not int or actual != expected or pages != daily_pages:
            failures += 1
            print(
                f"{daily_pages}, {goal!r} → 期待 {expected} (int)、"
                f"実際 {actual!r} ({type(actual).__name__})、実行後のリスト {pages}"
            )
    print(f"{len(CASES) - failures}/{len(CASES)} 件成功")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
