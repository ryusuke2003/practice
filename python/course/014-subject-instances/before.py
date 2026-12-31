class Subject:
    pass


def study_totals(records: list[tuple[str, str]]) -> tuple[Subject, Subject]:
    math = Subject()
    english = math
    math.minutes = 0
    english.minutes = 0

    for name, raw_minutes in records:
        try:
            minutes = int(raw_minutes)
        except ValueError:
            continue
        if minutes < 0:
            continue
        if name == "数学":
            math.minutes += minutes
        else:
            english.minutes += minutes

    return math, english
