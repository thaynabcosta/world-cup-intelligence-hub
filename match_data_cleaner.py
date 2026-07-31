from match_data_transformer import match_data_transformed

df_copy = match_data_transformed.copy()
df_copy = df_copy.drop_duplicates(subset=['fixture_id'], keep='first')
valid_match_statuses = ["FT", "PEN"]
df_copy = df_copy[df_copy["status"].isin(valid_match_statuses)]
essencial_match_columns = ["fixture_id", "home_team", "away_team", "home_goals", "away_goals", "status"]
df_copy = df_copy.dropna(subset=essencial_match_columns, how='any')
df_copy = df_copy[(df_copy["home_goals"]>= 0) & (df_copy["away_goals"]>= 0)]

df_clean = df_copy

print(df_clean)