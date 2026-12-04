import kagglehub
import pandas as pd

path = kagglehub.dataset_download("hubertsidorowicz/steam-games-dataset-daily-updates")
gamesData = pd.read_csv(path + "/steam_games.csv", low_memory=False)

cols_to_check = ["price", "estimated_owners", "release_date", "developers"]

for col in cols_to_check:
    if col in gamesData.columns:
        null_count = gamesData[col].isna().sum()
        print(f"{col}: {null_count} missing values | dtype = {gamesData[col].dtype}")
    else:
        print(f"{col}: column not found")

free_count = 0
paid_count = 0
other_count = 0

for p in gamesData["price"]:
    if p == 0:
        free_count += 1
    elif p > 0:
        paid_count += 1
    else:
        other_count += 1

print(f"\nFree (0): {free_count} | Paid (>0): {paid_count} | Other/NaN: {other_count}")
