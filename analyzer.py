import csv


def load_data(path):
    """Read the weather CSV and return (records, skipped).

    Each record is a dict with clean numbers. Rows with a missing
    or bad value are skipped and counted, never crashed on.
    """
    records = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                record = {
                    "date": row["date"],
                    "max_temp_c": float(row["max_temp_c"]),
                    "min_temp_c": float(row["min_temp_c"]),
                    "rainfall_mm": float(row["rainfall_mm"]),
                    "humidity_pct": int(row["humidity_pct"]),
                }
            except (ValueError, TypeError, KeyError):
                skipped += 1
                continue
            records.append(record)
    print(f"skipped {skipped} incomplete rows")
    return records, skipped


if __name__ == "__main__":
    records, skipped = load_data("kathmandu_weather_sample.csv")
    print(f"loaded {len(records)} rows")
    print(records[0])