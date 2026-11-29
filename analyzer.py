import csv
import matplotlib.pyplot as plt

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


def summarize(records):
    """Compute the findings and return them as a dict."""
    hottest = max(records, key=lambda r: r["max_temp_c"])
    coldest = min(records, key=lambda r: r["min_temp_c"])
    avg_max = sum(r["max_temp_c"] for r in records) / len(records)
    avg_min = sum(r["min_temp_c"] for r in records) / len(records)
    total_rain = sum(r["rainfall_mm"] for r in records)
    rainiest = max(records, key=lambda r: r["rainfall_mm"])
    avg_humidity = sum(r["humidity_pct"] for r in records) / len(records)
    hot_days = sum(1 for r in records if r["max_temp_c"] >= 28)
    return {
        "hottest_day": hottest["date"],
        "hottest_temp": hottest["max_temp_c"],
        "coldest_day": coldest["date"],
        "coldest_temp": coldest["min_temp_c"],
        "avg_max": avg_max,
        "avg_min": avg_min,
        "total_rainfall": total_rain,
        "rainiest_day": rainiest["date"],
        "rainiest_rainfall": rainiest["rainfall_mm"],
        "avg_humidity": avg_humidity,
        "hot_days": hot_days,
    }


def write_report(summary, skipped):
    """Write the findings to report.txt, rounded to 1 decimal."""
    lines = [
        "Kathmandu Weather Report",
        "Sep-Oct 2026 (45 days of sample data)",
        "",
        f"Hottest day: {summary['hottest_day']} ({summary['hottest_temp']:.1f} C)",
        f"Coldest day: {summary['coldest_day']} ({summary['coldest_temp']:.1f} C)",
        f"Average max temperature: {summary['avg_max']:.1f} C",
        f"Average min temperature: {summary['avg_min']:.1f} C",
        f"Total rainfall: {summary['total_rainfall']:.1f} mm",
        f"Rainiest day: {summary['rainiest_day']} ({summary['rainiest_rainfall']:.1f} mm)",
        f"Average humidity: {summary['avg_humidity']:.1f}%",
        f"Days with max temp >= 28 C: {summary['hot_days']}",
        "",
        f"Skipped {skipped} incomplete rows.",
    ]
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("report.txt written")

def days_above(records, threshold):
    """Return the number of days with max_temp_c above threshold."""
    return sum(1 for r in records if r["max_temp_c"] > threshold)


def print_rainfall_chart(records):
    """Print a text bar chart of daily rainfall ('#' per 2 mm)."""
    for r in records:
        bars = "#" * int(r["rainfall_mm"] // 2)
        print(f"{r['date']} | {bars} {r['rainfall_mm']:.1f} mm")

def plot_rainfall_chart(records):
    """Save a bar chart of daily rainfall as rainfall_chart.png."""
    dates = [r["date"][5:] for r in records]
    rain = [r["rainfall_mm"] for r in records]
    plt.figure(figsize=(12, 4))
    plt.bar(dates, rain)
    plt.title("Daily Rainfall — Kathmandu, Sep-Oct 2026")
    plt.xlabel("Date")
    plt.ylabel("Rainfall (mm)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("rainfall_chart.png")
    print("rainfall_chart.png saved")


if __name__ == "__main__":
    records, skipped = load_data("kathmandu_weather_sample.csv")
    print(f"loaded {len(records)} rows")
    summary = summarize(records)
    write_report(summary, skipped)
    print(f"days above 30 C: {days_above(records, 30)}")
    print_rainfall_chart(records)
    plot_rainfall_chart(records)