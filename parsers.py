import csv


def parse_log(filepath):
    entries = []
    skipped = 0

    with open(filepath, "r") as file:
        for line in file:
            try:
                date, time, level, service, message = line.strip().split(" ", 4)

                entries.append({
                    "date": date,
                    "time": time,
                    "level": level,
                    "service": service,
                    "message": message
                })

            except ValueError:
                skipped += 1

    return entries, skipped


def parse_billing(filepath):
    rows = []

    with open(filepath, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["cost"] = float(row["cost"])
            row["budget"] = float(row["budget"])
            rows.append(row)

    return rows
