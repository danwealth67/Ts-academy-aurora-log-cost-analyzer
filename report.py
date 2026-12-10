def summarize_logs(entries):
    summary = {}

    for entry in entries:
        service = entry["service"]

        if service not in summary:
            summary[service] = {
                "ERROR": 0,
                "WARNING": 0
            }

        if entry["level"] in ["ERROR", "WARNING"]:
            summary[service][entry["level"]] += 1

    return summary


def summarize_billing(rows):
    summary = {}

    for row in rows:
        team = row["team"]

        if team not in summary:
            summary[team] = {
                "total_cost": 0.0,
                "total_budget": 0.0
            }

        summary[team]["total_cost"] += row["cost"]
        summary[team]["total_budget"] += row["budget"]

    for team in summary:
        summary[team]["over_budget"] = (
            "Yes"
            if summary[team]["total_cost"] > summary[team]["total_budget"]
            else "No"
        )

    return summary
