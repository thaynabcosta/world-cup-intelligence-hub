from pathlib import Path

import pandas as pd

from src.application.analyzers.match_data_analyzer import (
    analyze_match_data,
)

from src.infrastructure.database.team_statistics_repository import (
    synchronize_team_statistics,
)


PROJECT_ROOT = Path(__file__).resolve().parents[3]
FIFA_RANKING_PATH = (
    PROJECT_ROOT
    / "data"
    / "fifa_ranking.csv"
)

TEAM_NAME_MAPPING = {
    "Espanha": "Spain",
    "Argentina": "Argentina",
    "França": "France",
    "Inglaterra": "England",
    "Brasil": "Brazil",
    "Portugal": "Portugal",
    "Países Baixos": "Netherlands",
    "Holanda": "Netherlands",
    "Bélgica": "Belgium",
    "Alemanha": "Germany",
    "Croácia": "Croatia",
    "Marrocos": "Morocco",
    "México": "Mexico",
}


def load_fifa_ranking() -> pd.DataFrame:
    return pd.read_csv(FIFA_RANKING_PATH)


def normalize_ranking_team_names(
    fifa_ranking: pd.DataFrame,
) -> pd.DataFrame:
    normalized_ranking = fifa_ranking.rename(
        columns={
            "Team": "ranking_team",
            "Points": "ranking_points",
        }
    ).copy()

    normalized_ranking["team"] = (
        normalized_ranking["ranking_team"]
        .replace(TEAM_NAME_MAPPING)
    )

    return normalized_ranking


def merge_team_data() -> pd.DataFrame:
    analysis = analyze_match_data()
    team_wins = analysis["team_wins"]

    fifa_ranking = load_fifa_ranking()
    normalized_ranking = normalize_ranking_team_names(
        fifa_ranking
    )

    merged_team_statistics = team_wins.merge(
        normalized_ranking[
            ["team", "ranking_points"]
        ],
        on="team",
        how="inner",
        validate="one_to_one",
    )

    return merged_team_statistics[
        ["team", "wins", "ranking_points"]
    ].copy()


def main() -> None:
    merged_team_statistics = merge_team_data()

    print("\nDados cruzados:")
    print(
        merged_team_statistics.to_string(
            index=False
        )
    )

    synchronized_records = (
        synchronize_team_statistics(
            merged_team_statistics
        )
    )

    print(
        f"\n{synchronized_records} registros "
        "sincronizados com sucesso."
    )


if __name__ == "__main__":
    main()