import pandas as pd
from match_data_cleaner import clean_match_data

def analyze_match_data():
    df = clean_match_data().copy()
    df["total_goals"] = df["home_goals"] + df["away_goals"]
    match_total = len(df["fixture_id"])

    print(f"Total de partidas: {match_total}")

    goals_total = df["total_goals"].sum()
    print(f"Total de gols: {goals_total}")

    average_goals_per_match = df["total_goals"].mean()
    print(f"Média de gols por partida: {average_goals_per_match:.2f}")


    df['winner_team'] = None

    df.loc[df['home_winner'] == True, 'winner_team'] = df['home_team']
    df.loc[df['away_winner'] == True, 'winner_team'] = df['away_team']

    wins_teams = df['winner_team'].value_counts()

    print("Total de vitórias por time:")
    print(wins_teams)

    wins_teams_df = wins_teams.reset_index()
    wins_teams_df.columns = ['team', 'wins']

    wins_teams_df = wins_teams_df.sort_values(by=['wins', 'team'], ascending=[False, True])
    top_five_teams = wins_teams_df.head(5)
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

    Total Matches:              {match_total}
    Total Goals:                {goals_total}
    Average Goals per Match:    {average_goals_per_match:.2f}

    ──────────────────────────────────────────────────────────────
    TOP 5 TEAMS WITH THE MOST WINS
    ──────────────────────────────────────────────────────────────

    {top_five_report}

    ──────────────────────────────────────────────────────────────
    DATA VALIDATION
    ──────────────────────────────────────────────────────────────

    Wins Recorded:              {wins_teams.sum()}
    Draws:                      {df["winner_team"].isna().sum()}
    Matches Analyzed:           {match_total}

    ════════════════════════════════════════════════════════════════
    Generated with Python + Pandas
    ════════════════════════════════════════════════════════════════
    """

    print(report)

    with open("reports/world_cup_analysis_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    return wins_teams_df

if __name__ == "__main__":
    wins_teams_df = analyze_match_data()

