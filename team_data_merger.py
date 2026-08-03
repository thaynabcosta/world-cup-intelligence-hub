import pandas as pd

from match_data_analyzer import analyze_match_data

import os

import psycopg
from dotenv import load_dotenv

def merge_team_data():

    wins_teams_df = analyze_match_data()
    fifa_ranking_df = pd.read_csv("data/fifa_ranking.csv")

    fifa_ranking_df = fifa_ranking_df.rename(
        columns={
            "Team": "ranking_team",
            "Points": "ranking_points"
        }
    )

    team_name_mapping = {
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
        "Marrocos": "Marocco",
        "México": "Mexico",
    }

    fifa_ranking_df["team"] = fifa_ranking_df["ranking_team"].replace(team_name_mapping)

    merged_team_statistics_df = wins_teams_df.merge(
        fifa_ranking_df[["team", "ranking_points"]],
        on="team",
        how="inner"
    )

    merged_team_statistics_df = merged_team_statistics_df[
        ["team", "wins", "ranking_points"]
    ]

    print("\nDados cruzados:")
    print(merged_team_statistics_df)

    load_dotenv()

    connection = psycopg.connect(
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
    )

    cursor = connection.cursor()

    for _, row in merged_team_statistics_df.iterrows():
        cursor.execute(
            """
            INSERT INTO team_statistics (
                team,
                wins,
                ranking_points
            )
            VALUES (%s, %s, %s)
            ON CONFLICT (team)
            DO UPDATE SET
                wins = EXCLUDED.wins,
                ranking_points = EXCLUDED.ranking_points,
                updated_at = CURRENT_TIMESTAMP;
            """,
            (
                row["team"],
                int(row["wins"]),
                float(row["ranking_points"]),
            ),
        )

    connection.commit()

    cursor.close()
    connection.close()

    print(f"\n{len(merged_team_statistics_df)} registros sincronizados com sucesso!")

if __name__ == "__main__":
    merge_team_data()