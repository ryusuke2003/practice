def load_study_lines(path: str) -> list:
    records = []
    with open(path, "r", encoding="utf-8") as file:
        try:
            for line in file:
                subject, minutes = line.split(",")
                records.append((subject, int(minutes)))
        except ValueError:
            pass
    return records
