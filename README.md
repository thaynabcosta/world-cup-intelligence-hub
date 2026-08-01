# World Cup Intelligence Hub


## Technologies

- Python
- Pandas
- Requests
- Playwright
- python-dotenv

## Structure

├── data/
│   ├── world_cup_matches.json
│   └── fifa_ranking.csv
│
├── reports/
│   └── world_cup_analysis_report.txt
│
├── api_football_gateway.py
├── match_data_transformer.py
├── match_data_cleaner.py
├── match_data_analyzer.py
├── fifa_ranking_scraper.py
├── main.py
├── requirements.txt
└── README.md

## Features

### Task 1 - World Cup Match Analysis

- API data consumption
- JSON transformation into Pandas DataFrame
- Data validation and cleaning
- Match statistics generation
- Top 5 teams by number of wins
- Analysis report generation

### Task 2 - FIFA Ranking Web Scraping

- Browser automation with Playwright
- Navigation to FIFA World Ranking
- Cookie banner handling
- Top 10 ranking extraction
- CSV export

## Next Steps

- Relational database integration (SQLite/PostgreSQL)
- Idempotent persistence
- LLM integration
- Docker support
- Clean Architecture refactoring
- Logging
- Exception handling