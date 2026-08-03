import csv
from pathlib import Path

from playwright.sync_api import (
    Browser,
    Page,
    Playwright,
    sync_playwright,
)


FIFA_RANKING_URL = (
    "https://inside.fifa.com/pt/fifa-rankings/world-ranking"
)

TOP_RANKING_LIMIT = 10
PAGE_TIMEOUT_MILLISECONDS = 10_000

PROJECT_ROOT = Path(__file__).resolve().parents[3]
OUTPUT_PATH = PROJECT_ROOT / "data" / "fifa_ranking.csv"


def dismiss_cookie_banner(page: Page) -> None:
    reject_button = page.get_by_role(
        "button",
        name="Rejeitar todos",
    )

    if reject_button.is_visible():
        reject_button.click()


def extract_ranking_entry(
    row,
) -> dict[str, int | float | str]:
    rank_text = (
        row.locator("td")
        .nth(0)
        .locator("h3")
        .inner_text()
        .strip()
    )

    team_name = (
        row.locator("td")
        .nth(1)
        .locator("a")
        .inner_text()
        .strip()
    )

    points_text = (
        row.locator("td")
        .last
        .locator("h4 span")
        .inner_text()
        .strip()
    )

    return {
        "Rank": int(rank_text),
        "Team": team_name,
        "Points": float(points_text),
    }


def extract_top_ranking(page: Page) -> list[dict]:
    rows = page.locator("tbody tr")
    rows.first.wait_for(
        state="visible",
        timeout=PAGE_TIMEOUT_MILLISECONDS,
    )

    ranking_limit = min(
        rows.count(),
        TOP_RANKING_LIMIT,
    )

    ranking_entries = []

    for index in range(ranking_limit):
        current_row = rows.nth(index)

        ranking_entries.append(
            extract_ranking_entry(current_row)
        )

    return ranking_entries


def scrape_ranking_page(
    page: Page,
) -> list[dict]:
    page.goto(
        FIFA_RANKING_URL,
        wait_until="domcontentloaded",
    )

    dismiss_cookie_banner(page)

    return extract_top_ranking(page)


def save_ranking_to_csv(
    ranking_entries: list[dict],
) -> None:
    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT_PATH.open(
        mode="w",
        newline="",
        encoding="utf-8",
    ) as csv_file:
        fieldnames = [
            "Rank",
            "Team",
            "Points",
        ]

        writer = csv.DictWriter(
            csv_file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(ranking_entries)


def create_browser(
    playwright: Playwright,
) -> Browser:
    return playwright.chromium.launch(
        headless=True,
    )


def scrape_fifa_ranking() -> list[dict]:
    with sync_playwright() as playwright:
        browser = create_browser(playwright)
        page = browser.new_page()

        ranking_entries = scrape_ranking_page(page)

        browser.close()

    save_ranking_to_csv(ranking_entries)

    return ranking_entries


def main() -> None:
    ranking_entries = scrape_fifa_ranking()

    print(
        f"{len(ranking_entries)} registros exportados para "
        f"{OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()