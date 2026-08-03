import pandas as pd

from match_data_analyzer import analyze_match_data

import os

import psycopg
from dotenv import load_dotenv

def merge_team_data():

    wins_teams_df = analyze_match_data()
    ranking_df = pd.read_csv("data/fifa_ranking.csv")

    ranking_df = ranking_df.rename(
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

    ranking_df["team"] = ranking_df["ranking_team"].replace(team_name_mapping)

    team_statistics_df = wins_teams_df.merge(
        ranking_df[["team", "ranking_points"]],
        on="team",
        how="inner"
    )

    team_statistics_df = team_statistics_df[
        ["team", "wins", "ranking_points"]
    ]

    print("\nDados cruzados:")
    print(team_statistics_df)

    load_dotenv()

    connection = psycopg.connect(
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
    )

    cursor = connection.cursor()

    for _, row in team_statistics_df.iterrows():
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

    print(f"\n{len(team_statistics_df)} registros sincronizados com sucesso!")

if __name__ == "__main__":
    merge_team_data()