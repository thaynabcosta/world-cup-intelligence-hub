import http.client
import json
import os
import time
from pathlib import Path
from typing import Any

from dotenv import load_dotenv


API_HOST = "v3.football.api-sports.io"
WORLD_CUP_LEAGUE_ID = 1
REQUEST_INTERVAL_SECONDS = 1

PROJECT_ROOT = Path(__file__).resolve().parents[3]
OUTPUT_PATH = PROJECT_ROOT / "data" / "world_cup_matches.json"


def build_headers() -> dict[str, str]:
    load_dotenv()

    api_key = os.getenv("API_KEY")

    return {
        "x-apisports-key": api_key,
    }


def request_json(
    endpoint: str,
    headers: dict[str, str],
) -> tuple[dict[str, Any], int]:
    connection = http.client.HTTPSConnection(API_HOST)

    connection.request(
        method="GET",
        url=endpoint,
        headers=headers,
    )

    response = connection.getresponse()
    response_status = response.status
    response_body = response.read().decode("utf-8")

    connection.close()

    return json.loads(response_body), response_status


def fetch_world_cup_seasons(
    headers: dict[str, str],
) -> list[int]:
    endpoint = f"/leagues?id={WORLD_CUP_LEAGUE_ID}"

    league_data, _ = request_json(
        endpoint=endpoint,
        headers=headers,
    )

    return [
        season["year"]
        for season in league_data["response"][0]["seasons"]
    ]


def fetch_world_cup_matches() -> dict[int, list[dict[str, Any]]]:
    headers = build_headers()
    seasons = fetch_world_cup_seasons(headers)

    world_cup_matches = {}

    for season in seasons:
        endpoint = (
            f"/fixtures?"
            f"league={WORLD_CUP_LEAGUE_ID}"
            f"&season={season}"
        )

        fixtures_data, response_status = request_json(
            endpoint=endpoint,
            headers=headers,
        )

        season_matches = fixtures_data["response"]
        world_cup_matches[season] = season_matches

        print(
            f"{season}: "
            f"{len(season_matches)} jogos, "
            f"status={response_status}"
        )

        time.sleep(REQUEST_INTERVAL_SECONDS)

    return world_cup_matches


def save_matches_to_json(
    world_cup_matches: dict[int, list[dict[str, Any]]],
) -> None:
    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT_PATH.open(
        mode="w",
        encoding="utf-8",
    ) as output_file:
        json.dump(
            world_cup_matches,
            output_file,
            ensure_ascii=False,
            indent=2,
        )


def main() -> None:
    world_cup_matches = fetch_world_cup_matches()
    save_matches_to_json(world_cup_matches)

    print(f"Arquivo salvo em: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()