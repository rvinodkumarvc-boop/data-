from datetime import datetime
import os
import pandas as pd

# Reads SHEET_ID safely from GitHub Secrets
SHEET_ID = os.environ["1iDWVvMc5dmqKD4Jx1xuqBkpVlraTyI_cdrh9ShrFpSw"]
url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=xlsx"

# 1. Read both tables from Scat_Reason_View (exact layout from your screenshot)
df_reason = pd.read_excel(url, sheet_name="Scat_Reason_View", header=1, nrows=8)
df_sc = pd.read_excel(
    url, sheet_name="Scat_Reason_View", header=11, usecols="B:R"
).dropna(subset=["SC"])

# 2. Create monthly archive folder (e.g., data/2026-12) and main data folder
month_folder = datetime.now().strftime("%Y-%m")
os.makedirs(f"data/{month_folder}", exist_ok=True)
os.makedirs("data", exist_ok=True)

# 3. Save latest JSON (for the dashboard)
df_reason.to_json("data/reason_view.json", orient="records", indent=2)
df_sc.to_json("data/sc_view.json", orient="records", indent=2)

# 4. Save monthly historical snapshot
df_reason.to_json(
    f"data/{month_folder}/reason_view.json", orient="records", indent=2
)
df_sc.to_json(f"data/{month_folder}/sc_view.json", orient="records", indent=2)

print(f"Saved latest JSON and monthly snapshot for {month_folder}!")
