import http.client
import os
from dotenv import load_dotenv
import json
import time

def fetch_world_cup_matches():
    load_dotenv()

    API_KEY = os.getenv("API_KEY")
    headers = {
        'x-apisports-key': API_KEY
        }

    conn = http.client.HTTPSConnection("v3.football.api-sports.io")
    conn.request("GET", "/leagues?id=1", headers=headers)
    res = conn.getresponse()
    data = json.loads(res.read().decode("utf-8"))
    conn.close()

    seasons = []

    for s in data['response'][0]['seasons']:
        seasons.append(s['year'])

    matches = {}

    for year in seasons:
        conn = http.client.HTTPSConnection("v3.football.api-sports.io")
        conn.request("GET", f"/fixtures?league=1&season={year}", headers=headers)
        res = conn.getresponse()
        data = json.loads(res.read().decode("utf-8"))
        conn.close()

        matches[year] = data['response']
        print(f"{year}: {len(data['response'])} jogos, status={res.status}")

        time.sleep(1) 

    with open('world_cup_matches.json', 'w', encoding='utf-8') as f:
        json.dump(matches, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    fetch_world_cup_matches()