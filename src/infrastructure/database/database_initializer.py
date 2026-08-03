import os

import psycopg
from dotenv import load_dotenv


CREATE_TEAM_STATISTICS_TABLE = """
CREATE TABLE IF NOT EXISTS team_statistics (

    id SERIAL PRIMARY KEY,

    team VARCHAR(100) UNIQUE NOT NULL,

    wins INTEGER NOT NULL,

    ranking_points DECIMAL(10,2) NOT NULL,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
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


def initialize_database() -> None:
    connection = create_database_connection()

    with connection:
        with connection.cursor() as cursor:
            cursor.execute(CREATE_TEAM_STATISTICS_TABLE)

    connection.close()

    print("Database initialized successfully.")


def main() -> None:
    initialize_database()


if __name__ == "__main__":
    main()