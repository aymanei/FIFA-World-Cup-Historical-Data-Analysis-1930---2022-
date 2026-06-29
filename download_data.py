import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# List of all CSV datasets in the Fjelstul World Cup Database
DATASETS = [
    "award_winners.csv",
    "awards.csv",
    "bookings.csv",
    "confederations.csv",
    "goals.csv",
    "group_standings.csv",
    "groups.csv",
    "host_countries.csv",
    "manager_appearances.csv",
    "manager_appointments.csv",
    "managers.csv",
    "matches.csv",
    "penalty_kicks.csv",
    "player_appearances.csv",
    "players.csv",
    "qualified_teams.csv",
    "referee_appearances.csv",
    "referee_appointments.csv",
    "referees.csv",
    "squads.csv",
    "stadiums.csv",
    "substitutions.csv",
    "team_appearances.csv",
    "teams.csv",
    "tournament_stages.csv",
    "tournament_standings.csv",
    "tournaments.csv"
]

BASE_URL = "https://raw.githubusercontent.com/jfjelstul/worldcup/master/data-csv/"
TARGET_DIR = os.path.join(os.path.dirname(__file__), "data")

def download_file(filename):
    url = BASE_URL + filename
    dest_path = os.path.join(TARGET_DIR, filename)
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, dest_path)
        print(f"Successfully downloaded {filename}")
        return True
    except Exception as e:
        print(f"Error downloading {filename}: {e}")
        return False

def main():
    # Ensure target directory exists
    os.makedirs(TARGET_DIR, exist_ok=True)
    
    print(f"Starting download of {len(DATASETS)} datasets to {TARGET_DIR}...")
    
    # Download in parallel using ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(download_file, DATASETS))
    
    success_count = sum(1 for r in results if r)
    print(f"\nDownload complete. Successfully downloaded {success_count}/{len(DATASETS)} files.")

if __name__ == "__main__":
    main()
