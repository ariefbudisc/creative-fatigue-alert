"""
Creative Fatigue Alert
Reads a daily ad report (CSV) and flags ads that are getting tired.

How to run:  python creative_fatigue_alert.py
"""
import csv
from collections import defaultdict

# ============ CONFIG ============
INPUT_FILE = "sample_data.csv"
OUTPUT_FILE = "alerts.csv"

RECENT_DAYS = 3          # the days we check
BASELINE_DAYS = 7        # the days before that, used as "normal"

CTR_DROP = 0.20          # flag if CTR drops 20% or more
CPL_RISE = 0.25          # flag if cost per lead goes up 25% or more
MAX_FREQUENCY = 3.0      # flag if people see the ad 3+ times on average

MIN_BASELINE_LEADS = 20  # below this, there is too little data to judge
# ================================


def load_ads(path):
    """Group the daily rows by ad, sorted by date."""
    ads = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            ads[row["ad_name"]].append({
                "date": row["date"],
                "spend": float(row["spend"]),
                "impressions": int(row["impressions"]),
                "clicks": int(row["clicks"]),
                "leads": int(row["leads"]),
                "frequency": float(row["frequency"]),
            })
    for rows in ads.values():
        rows.sort(key=lambda r: r["date"])
    return ads


def summarise(rows):
    """Add up the days first, then calculate CTR and cost per lead."""
    spend = sum(r["spend"] for r in rows)
    impressions = sum(r["impressions"] for r in rows)
    clicks = sum(r["clicks"] for r in rows)
    leads = sum(r["leads"] for r in rows)
    return {
        "ctr": clicks / impressions if impressions else 0,
        "cpl": spend / leads if leads else None,
        "leads": leads,
        "frequency": sum(r["frequency"] for r in rows) / len(rows),
    }


def check_ad(rows):
    """Return (status, reasons) for one ad."""
    if len(rows) < RECENT_DAYS + BASELINE_DAYS:
        return "TOO NEW", ["still learning, not enough days"]

    recent = summarise(rows[-RECENT_DAYS:])
    baseline = summarise(rows[-(RECENT_DAYS + BASELINE_DAYS):-RECENT_DAYS])

    if baseline["leads"] < MIN_BASELINE_LEADS or not baseline["ctr"]:
        return "LOW DATA", ["not enough leads to judge"]

    reasons = []
    ctr_change = recent["ctr"] / baseline["ctr"] - 1
    if ctr_change <= -CTR_DROP:
        reasons.append(f"CTR {ctr_change:+.0%}")

    if recent["cpl"] is None:
        reasons.append(f"no leads in the last {RECENT_DAYS} days")
    else:
        cpl_change = recent["cpl"] / baseline["cpl"] - 1
        if cpl_change >= CPL_RISE:
            reasons.append(f"cost per lead {cpl_change:+.0%}")

    if recent["frequency"] >= MAX_FREQUENCY:
        reasons.append(f"frequency {recent['frequency']:.1f}")

    # One signal can be noise. Two or more means it's time to refresh.
    if len(reasons) >= 2:
        return "REFRESH", reasons
    if len(reasons) == 1:
        return "WATCH", reasons
    return "OK", ["stable"]


def main():
    order = ["REFRESH", "WATCH", "OK", "LOW DATA", "TOO NEW"]
    results = [(name, *check_ad(rows)) for name, rows in load_ads(INPUT_FILE).items()]
    results.sort(key=lambda r: order.index(r[1]))

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ad_name", "status", "reasons"])
        for name, status, reasons in results:
            writer.writerow([name, status, "; ".join(reasons)])
            print(f"{status:<9} {name:<24} {', '.join(reasons)}")


if __name__ == "__main__":
    main()
