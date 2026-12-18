import requests
from pathlib import Path

SEASONS = [2019, 2020, 2021, 2022, 2023]  # 2023 = the 2023-24 season
RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

for season in SEASONS:
    url = f"https://moneypuck.com/moneypuck/playerData/seasonSummary/{season}/regular/skaters.csv"
    print(f"Downloading {season}...")
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    (RAW_DIR / f"skaters_{season}.csv").write_bytes(response.content)

print("Done.")