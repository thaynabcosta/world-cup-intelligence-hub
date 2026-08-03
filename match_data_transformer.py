import pandas as pd
import json

def transform_match_data():
    with open('data/world_cup_matches.json', 'r', encoding='utf-8') as file:
        match_data = json.load(file)

    transformed_matches = []

    for year, matches_list in match_data.items():
        for match in matches_list:
            if "fixture" in match and "league" in match and "teams" in match and "goals" in match:
                transformed_matches.append({
                    "fixture_id": match["fixture"]["id"],
                    "date": match["fixture"]["date"],
                    "round": match["league"]["round"],
                    "status": match["fixture"]["status"]["short"],
                    "home_team": match["teams"]["home"]["name"],
                    "away_team": match["teams"]["away"]["name"],
                    "home_goals": match["goals"]["home"],
                    "away_goals": match["goals"]["away"],
                    "home_winner": match["teams"]["home"]["winner"],
                    "away_winner": match["teams"]["away"]["winner"],
                })

    match_data_transformed = pd.DataFrame(transformed_matches)
    return match_data_transformed

if __name__ == "__main__":
    match_data_transformed = transform_match_data()
