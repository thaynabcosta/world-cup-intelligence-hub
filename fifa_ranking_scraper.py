from playwright.sync_api import Page, sync_playwright
import csv

def scrape_fifa_ranking():

    def run(page: Page) -> None:
        page.goto("https://inside.fifa.com/pt/fifa-rankings/world-ranking", wait_until="domcontentloaded")
        print(page.title())

        print(f"A URL final da página é: {page.url}")

        page.get_by_role("button", name="Rejeitar todos").click()

        top_10 = []

        rows = page.locator("tbody tr")
        rows.first.wait_for(state="visible", timeout=5000)

        rows_count = rows.count()
        top_10_limit = min(rows_count, 10)

        for i in range(top_10_limit):

            current_row = rows.nth(i)

            rank = current_row.locator("td").nth(0).locator("h3")
            team = current_row.locator("td").nth(1).locator("a")
            points = current_row.locator("td").last.locator("h4 span")

            rank_entry = {
                "Rank": int(rank.inner_text().strip()),
                "Team": team.inner_text().strip(),
                "Points": float(points.inner_text().strip())
            }

            top_10.append(rank_entry)

        filename = "data/fifa_ranking.csv"
        with open(filename, mode="w", newline="", encoding="utf-8") as csvfile:
            fieldnames = ["Rank", "Team", "Points"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for entry in top_10:
                writer.writerow(entry)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) 
        page = browser.new_page()
        run(page)
        browser.close()

if __name__ == "__main__":
    scrape_fifa_ranking()