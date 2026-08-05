import csv
import math
import sys


def load_rows(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        rows = []
        for row in reader:
            rows.append({"date": row["date"], "price": float(row["price"])})
        return rows


def add_returns(rows):
    enriched = []
    previous_price = None
    for row in rows:
        current = row["price"]
        if previous_price is None:
            simple_return = ""
            log_return = ""
        else:
            simple_return = (current / previous_price) - 1
            log_return = math.log(current / previous_price)
        enriched.append(
            {
                "date": row["date"],
                "price": current,
                "simple_return": simple_return,
                "log_return": log_return,
            }
        )
        previous_price = current
    return enriched


def save_rows(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(
            fh, fieldnames=["date", "price", "simple_return", "log_return"]
        )
        writer.writeheader()
        writer.writerows(rows)


def main():
    if len(sys.argv) != 3:
        print("Usage: python fx_returns.py <input.csv> <output.csv>")
        raise SystemExit(1)
    source_path = sys.argv[1]
    target_path = sys.argv[2]
    rows = load_rows(source_path)
    save_rows(target_path, add_returns(rows))
    print(f"Saved results to {target_path}")


if __name__ == "__main__":
    main()
