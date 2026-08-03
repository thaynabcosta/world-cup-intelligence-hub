import os

import psycopg
from dotenv import load_dotenv

def initialize_database():

    load_dotenv()

    database_connection = psycopg.connect(
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
    )

    database_cursor = database_connection.cursor()

    database_cursor.execute("""
    CREATE TABLE IF NOT EXISTS team_statistics (

        id SERIAL PRIMARY KEY,

        team VARCHAR(100) UNIQUE NOT NULL,

        wins INTEGER NOT NULL,

        ranking_points DECIMAL(10,2) NOT NULL,

        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    );
    """)

    database_connection.commit()

    print("Tabela criada com sucesso!")

    database_cursor.close()
    database_connection.close()

if __name__ == "__main__":
    initialize_database()
