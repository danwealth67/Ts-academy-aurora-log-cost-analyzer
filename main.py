import sys
import json
import csv
from tabulate import tabulate

from parsers import parse_log, parse_billing
from report import summarize_logs, summarize_billing


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 main.py <log_file> <billing_file>")
        sys.exit(1)

    log_file = sys.argv[1]
    billing_file = sys.argv[2]

    try:
        entries, skipped = parse_log(log_file)
        billing_rows = parse_billing(billing_file)

    except FileNotFoundError as error:
        print(f"Error: File not found - {error.filename}")
        sys.exit(1)

    log_summary = summarize_logs(entries)
    billing_summary = summarize_billing(billing_rows)

    log_table = [
        [service, values["ERROR"], values["WARNING"]]
        for service, values in log_summary.items()
    ]

    billing_table = [
        [
            team,
            f'{values["total_cost"]:.2f}',
            f'{values["total_budget"]:.2f}',
            values["over_budget"]
        ]
        for team, values in billing_summary.items()
    ]

    print("\nSERVICE LOG SUMMARY")
    print(tabulate(
        log_table,
        headers=["Service", "ERROR", "WARNING"],
        tablefmt="grid"
    ))

    print("\nTEAM BILLING SUMMARY")
    print(tabulate(
        billing_table,
        headers=["Team", "Total Cost", "Total Budget", "Over Budget?"],
        tablefmt="grid"
    ))

    print(f"\nMalformed log lines skipped: {skipped}")

    report_data = {
        "log_summary": log_summary,
        "billing_summary": billing_summary,
        "skipped_log_lines": skipped
    }

    with open("report.json", "w") as file:
        json.dump(report_data, file, indent=4)

    with open("report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["SERVICE LOG SUMMARY"])
        writer.writerow(["Service", "ERROR", "WARNING"])

        for service, values in log_summary.items():
            writer.writerow([
                service,
                values["ERROR"],
                values["WARNING"]
            ])

        writer.writerow([])
        writer.writerow(["TEAM BILLING SUMMARY"])
        writer.writerow([
            "Team", "Total Cost", "Total Budget", "Over Budget?"
        ])

        for team, values in billing_summary.items():
            writer.writerow([
                team,
                f'{values["total_cost"]:.2f}',
                f'{values["total_budget"]:.2f}',
                values["over_budget"]
            ])

    print("\nReports saved: report.json and report.csv")


if __name__ == "__main__":
    main()
