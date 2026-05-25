from __future__ import annotations

import csv
from pathlib import Path

rows = [
    ["lead_id", "source", "industry", "budget", "urgency", "days_since_contact", "engagement_events", "appointment_booked"],
    ["lead_1001", "google_ads", "immigration", "3500", "high", "1", "5", "true"],
    ["lead_1002", "referral", "clinic", "7000", "high", "0", "7", "true"],
    ["lead_1003", "facebook", "real_estate", "1200", "medium", "4", "2", "false"],
    ["lead_1004", "manual", "other", "500", "low", "8", "0", "false"],
]

out = Path("data/demo_leads.csv")
out.parent.mkdir(exist_ok=True)

with out.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print(f"Wrote {out}")
