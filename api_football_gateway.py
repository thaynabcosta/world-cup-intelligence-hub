import http.client
import os
from dotenv import load_dotenv
import json
import time

def fetch_world_cup_matches():
    load_dotenv()

    API_KEY = os.getenv("API_KEY")
    HEADERS = {
        'x-apisports-key': API_KEY
        }

    api_connection = http.client.HTTPSConnection("v3.football.api-sports.io")
    api_connection.request("GET", "/leagues?id=1", headers=HEADERS)
    api_response = api_connection.getresponse()
    league_data = json.loads(api_response.read().decode("utf-8"))
    api_connection.close()

    seasons = []

    for s in league_data['response'][0]['seasons']:
        seasons.append(s['year'])

    world_cup_matches = {}

    for year in seasons:
        api_connection = http.client.HTTPSConnection("v3.football.api-sports.io")
        api_connection.request("GET", f"/fixtures?league=1&season={year}", headers=HEADERS)
        api_response = api_connection.getresponse()
        fixtures_data = json.loads(api_response.read().decode("utf-8"))
        api_connection.close()

        world_cup_matches[year] = fixtures_data['response']
        print(f"{year}: {len(fixtures_data['response'])} jogos, status={api_response.status}")

        time.sleep(1) 

    with open('world_cup_matches.json', 'w', encoding='utf-8') as f:
        json.dump(world_cup_matches, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    fetch_world_cup_matches()