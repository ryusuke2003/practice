from answer import can_join


CASES = [
    ("0", "0", True),
    ("1", "0", False),
    ("3", "5", True),
    ("5", "5", True),
    ("6", "5", False),
    ("8", "12", True),
    ("100", "99", False),
    ("999", "999", True),
]


def main():
    failures = 0
    for requested, capacity, expected in CASES:
        try:
            actual = can_join(requested, capacity)
        except NotImplementedError:
            raise SystemExit("answer.py の can_join を実装してください。")
        if type(actual) is not bool or actual != expected:
            failures += 1
            print(f"申込 {requested} 人、定員 {capacity} 人 → 期待 {expected} (bool)、"
                  f"実際 {actual!r} ({type(actual).__name__})")
    print(f"{len(CASES) - failures}/{len(CASES)} 件成功")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
