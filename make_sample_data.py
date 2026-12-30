"""Creates sample_data.csv. All ads and numbers are made up."""
import csv
import random
from datetime import date, timedelta

random.seed(7)
START = date(2026, 1, 1)

# name, days live, CTR and frequency at the start, daily change once it gets tired, lead rate
ADS = [
    ("Video - Morning Class",  14, 0.018, 1.6, -0.09, 0.10),
    ("Static - Free Trial",    14, 0.015, 1.4,  0.00, 0.12),
    ("Carousel - Teachers",    14, 0.014, 2.6,  0.00, 0.11),
    ("Video - Student Story",  14, 0.017, 1.3,  0.00, 0.10),
    ("Static - New Year Promo", 5, 0.020, 1.1,  0.00, 0.12),
]

with open("sample_data.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["date", "ad_name", "spend", "impressions", "clicks", "leads", "frequency"])
    for name, days, ctr, freq, change, lead_rate in ADS:
        for d in range(days):
            day = START + timedelta(days=14 - days + d)
            tired_days = max(0, d - 8) if change else 0
            impressions = random.randint(9500, 10500)
            clicks = round(impressions * ctr * (1 + change) ** tired_days * random.uniform(0.97, 1.03))
            leads = round(clicks * lead_rate)
            f_now = freq + 0.05 * d + 0.3 * tired_days
            w.writerow([day, name, round(random.uniform(48, 52), 2), impressions, clicks, leads, round(f_now, 2)])
