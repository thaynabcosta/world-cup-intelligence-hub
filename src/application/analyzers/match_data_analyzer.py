import pandas as pd

from src.application.cleaners.match_data_cleaner import clean_match_data


def add_total_goals(matches: pd.DataFrame) -> pd.DataFrame:
    analyzed_matches = matches.copy()

    analyzed_matches["total_goals"] = (
        analyzed_matches["home_goals"]
        + analyzed_matches["away_goals"]
    )

    return analyzed_matches


def add_winner_team(matches: pd.DataFrame) -> pd.DataFrame:
    analyzed_matches = matches.copy()
    analyzed_matches["winner_team"] = None

    home_winners = analyzed_matches["home_winner"].eq(True)
    away_winners = analyzed_matches["away_winner"].eq(True)

    analyzed_matches.loc[
        home_winners,
        "winner_team",
    ] = analyzed_matches.loc[
        home_winners,
        "home_team",
    ]

    analyzed_matches.loc[
        away_winners,
        "winner_team",
    ] = analyzed_matches.loc[
        away_winners,
        "away_team",
    ]

    return analyzed_matches


def calculate_team_wins(matches: pd.DataFrame) -> pd.DataFrame:
    team_wins = (
        matches["winner_team"]
        .value_counts()
        .rename_axis("team")
        .reset_index(name="wins")
    )

    return team_wins.sort_values(
        by=["wins", "team"],
        ascending=[False, True],
    ).reset_index(drop=True)


def analyze_match_data() -> dict:
    cleaned_matches = clean_match_data()

    analyzed_matches = add_total_goals(cleaned_matches)
    analyzed_matches = add_winner_team(analyzed_matches)

    team_wins = calculate_team_wins(analyzed_matches)
    top_five_teams = team_wins.head(5).copy()

    seasons = sorted(
        analyzed_matches["season"]
        .dropna()
        .astype(int)
        .unique()
        .tolist()
    )

    return {
        "seasons": seasons,
        "total_matches": len(analyzed_matches),
        "total_goals": int(
            analyzed_matches["total_goals"].sum()
        ),
        "average_goals_per_match": float(
            analyzed_matches["total_goals"].mean()
        ),
        "wins_recorded": int(team_wins["wins"].sum()),
        "draws": int(
            analyzed_matches["winner_team"].isna().sum()
        ),
        "team_wins": team_wins,
        "top_five_teams": top_five_teams,
    }


def main() -> None:
    analysis = analyze_match_data()

    print(f"Total de partidas: {analysis['total_matches']}")
    print(f"Total de gols: {analysis['total_goals']}")
    print(
        "Média de gols por partida: "
        f"{analysis['average_goals_per_match']:.2f}"
    )

    print("\nTop 5 seleções com mais vitórias:")
    print(analysis["top_five_teams"].to_string(index=False))


if __name__ == "__main__":
    main()