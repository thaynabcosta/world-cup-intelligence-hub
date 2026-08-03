import pandas as pd
import json

def transform_match_data():
    with open('data/world_cup_matches.json', 'r', encoding='utf-8') as f:
        match_data = json.load(f)

    matches = []

    for year, matches_list in match_data.items():
        for item in matches_list:
            if "fixture" in item and "league" in item and "teams" in item and "goals" in item:
                matches.append({
                    "fixture_id": item["fixture"]["id"],
                    "date": item["fixture"]["date"],
                    "round": item["league"]["round"],
                    "status": item["fixture"]["status"]["short"],
                    "home_team": item["teams"]["home"]["name"],
                    "away_team": item["teams"]["away"]["name"],
                    "home_goals": item["goals"]["home"],
                    "away_goals": item["goals"]["away"],
                    "home_winner": item["teams"]["home"]["winner"],
                    "away_winner": item["teams"]["away"]["winner"],
                })

    match_data_transformed = pd.DataFrame(matches)
    return match_data_transformed

if __name__ == "__main__":
    match_data_transformed = transform_match_data()
