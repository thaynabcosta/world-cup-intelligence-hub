import os

import pandas as pd
import psycopg
from dotenv import load_dotenv


UPSERT_TEAM_STATISTICS_SQL = """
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
"""


def create_database_connection():
    load_dotenv()

    return psycopg.connect(
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
    )


def synchronize_team_statistics(
    team_statistics: pd.DataFrame,
) -> int:
    connection = create_database_connection()

    with connection:
        with connection.cursor() as cursor:
            for row in team_statistics.itertuples(
                index=False
            ):
                cursor.execute(
                    UPSERT_TEAM_STATISTICS_SQL,
                    (
                        row.team,
                        int(row.wins),
                        float(row.ranking_points),
                    ),
                )

    connection.close()

    return len(team_statistics)