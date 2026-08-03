import pandas as pd
from match_data_cleaner import clean_match_data

def analyze_match_data():
    cleaned_matches = clean_match_data().copy()
    cleaned_matches["total_goals"] = cleaned_matches["home_goals"] + cleaned_matches["away_goals"]
    total_matches = len(cleaned_matches["fixture_id"])

    print(f"Total de partidas: {total_matches}")

    total_goals = cleaned_matches["total_goals"].sum()
    print(f"Total de gols: {total_goals}")

    average_goals_per_match = cleaned_matches["total_goals"].mean()
    print(f"Média de gols por partida: {average_goals_per_match:.2f}")


    cleaned_matches['winner_team'] = None

    cleaned_matches.loc[cleaned_matches['home_winner'] == True, 'winner_team'] = cleaned_matches['home_team']
    cleaned_matches.loc[cleaned_matches['away_winner'] == True, 'winner_team'] = cleaned_matches['away_team']

    team_wins = cleaned_matches['winner_team'].value_counts()

    print("Total de vitórias por time:")
    print(team_wins)

    team_wins_dataframe = team_wins.reset_index()
    team_wins_dataframe.columns = ['team', 'wins']

    team_wins_dataframe = team_wins_dataframe.sort_values(by=['wins', 'team'], ascending=[False, True])
    top_five_teams = team_wins_dataframe.head(5)
    print("Top 5 times maiores vencedores de partidas: ")
    print(top_five_teams)

    top_five_report = top_five_teams.to_string(
        index=False,
        header=["Team", "Wins"]
    )

    report = f"""
    ╔══════════════════════════════════════════════════════════════╗
    ║            FIFA WORLD CUP 2022 - MATCH ANALYSIS             ║
    ╚══════════════════════════════════════════════════════════════╝

    GENERAL STATISTICS
    ──────────────────────────────────────────────────────────────

    Total Matches:              {total_matches}
    Total Goals:                {total_goals}
    Average Goals per Match:    {average_goals_per_match:.2f}

    ──────────────────────────────────────────────────────────────
    TOP 5 TEAMS WITH THE MOST WINS
    ──────────────────────────────────────────────────────────────

    {top_five_report}

    ──────────────────────────────────────────────────────────────
    DATA VALIDATION
    ──────────────────────────────────────────────────────────────

    Wins Recorded:              {team_wins.sum()}
    Draws:                      {cleaned_matches["winner_team"].isna().sum()}
    Matches Analyzed:           {total_matches}

    ════════════════════════════════════════════════════════════════
    Generated with Python + Pandas
    ════════════════════════════════════════════════════════════════
    """

    print(report)

    with open("reports/world_cup_analysis_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    return team_wins_dataframe

if __name__ == "__main__":
    team_wins_df = analyze_match_data()

