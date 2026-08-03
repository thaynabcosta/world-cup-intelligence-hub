import json
from pathlib import Path
from typing import Any

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]
MATCHES_FILE_PATH = PROJECT_ROOT / "data" / "world_cup_matches.json"

REQUIRED_MATCH_SECTIONS = {
    "fixture",
    "league",
    "teams",
    "goals",
}


def load_match_data() -> dict[str, list[dict[str, Any]]]:
    with MATCHES_FILE_PATH.open(
        mode="r",
        encoding="utf-8",
    ) as input_file:
        return json.load(input_file)


def has_required_sections(match: dict[str, Any]) -> bool:
    return REQUIRED_MATCH_SECTIONS.issubset(match)


def build_match_record(
    match: dict[str, Any],
    season: str,
) -> dict[str, Any]:
    return {
        "season": int(season),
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
    }


def transform_match_data() -> pd.DataFrame:
    match_data = load_match_data()
    transformed_matches = []

    for season, season_matches in match_data.items():
        for match in season_matches:
            if has_required_sections(match):
                transformed_matches.append(
                    build_match_record(
                        match=match,
                        season=season,
                    )
                )

    return pd.DataFrame(transformed_matches)


def main() -> None:
    transformed_matches = transform_match_data()
    print(transformed_matches)


if __name__ == "__main__":
    main()