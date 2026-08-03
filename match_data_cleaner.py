from match_data_transformer import transform_match_data

def clean_match_data():

    match_data_transformed = transform_match_data()
    cleaned_matches = match_data_transformed.copy()
    cleaned_matches = cleaned_matches.drop_duplicates(subset=['fixture_id'], keep='first')
    valid_match_statuses = ["FT", "PEN"]
    cleaned_matches = cleaned_matches[cleaned_matches["status"].isin(valid_match_statuses)]
    essencial_match_columns = ["fixture_id", "home_team", "away_team", "home_goals", "away_goals", "status"]
    cleaned_matches = cleaned_matches.dropna(subset=essencial_match_columns, how='any')
    cleaned_matches = cleaned_matches[(cleaned_matches["home_goals"]>= 0) & (cleaned_matches["away_goals"]>= 0)]

    return cleaned_matches

if __name__ == "__main__":
    clean_match_data()