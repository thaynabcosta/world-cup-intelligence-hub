from src.infrastructure.database.database_initializer import (
    initialize_database,
)

from src.infrastructure.api.api_football_gateway import (
    fetch_world_cup_matches,
    save_matches_to_json,
)

from src.application.transformers.match_data_transformer import (
    transform_match_data,
)

from src.application.cleaners.match_data_cleaner import (
    clean_match_data,
)

from src.application.analyzers.match_data_analyzer import (
    analyze_match_data,
)

from src.infrastructure.web.fifa_ranking_scraper import (
    scrape_fifa_ranking,
)

from src.application.services.team_data_merger import (
    merge_team_data,
)

from src.infrastructure.database.team_statistics_repository import (
    synchronize_team_statistics,
)

from src.presentation.reports.world_cup_report import (
    generate_world_cup_report,
    save_world_cup_report,
)


def main() -> None:

    print("=" * 60)
    print("WORLD CUP INTELLIGENCE HUB")
    print("=" * 60)

    print("\n[1/7] Initializing database...")
    initialize_database()

    print("\n[2/7] Collecting World Cup matches...")
    world_cup_matches = fetch_world_cup_matches()
    save_matches_to_json(world_cup_matches)

    print("\n[3/7] Transforming and cleaning data...")
    transform_match_data()
    clean_match_data()

    print("\n[4/7] Running analysis...")
    analysis = analyze_match_data()

    report = generate_world_cup_report(analysis)
    save_world_cup_report(report)

    print("\n[5/7] Scraping FIFA Ranking...")
    scrape_fifa_ranking()

    print("\n[6/7] Merging datasets...")
    merged_team_statistics = merge_team_data()

    print("\n[7/7] Persisting data...")
    synchronized_records = synchronize_team_statistics(
        merged_team_statistics
    )

    print(
        f"\n{synchronized_records} records synchronized successfully."
    )

    print("\nPipeline finished successfully.")


if __name__ == "__main__":
    main()