import pandas as pd

from src.application.transformers.match_data_transformer import (
    transform_match_data,
)


VALID_MATCH_STATUSES = {"FT", "PEN"}

ESSENTIAL_MATCH_COLUMNS = [
    "fixture_id",
    "home_team",
    "away_team",
    "home_goals",
    "away_goals",
    "status",
]


def remove_duplicate_matches(matches: pd.DataFrame) -> pd.DataFrame:
    return matches.drop_duplicates(
        subset=["fixture_id"],
        keep="first",
    )


def filter_valid_match_statuses(matches: pd.DataFrame) -> pd.DataFrame:
    return matches[
        matches["status"].isin(VALID_MATCH_STATUSES)
    ]


def remove_matches_with_missing_data(
    matches: pd.DataFrame,
) -> pd.DataFrame:
    return matches.dropna(
        subset=ESSENTIAL_MATCH_COLUMNS,
        how="any",
    )


def remove_matches_with_invalid_goals(
    matches: pd.DataFrame,
) -> pd.DataFrame:
    return matches[
        (matches["home_goals"] >= 0)
        & (matches["away_goals"] >= 0)
    ]


def clean_match_data() -> pd.DataFrame:
    transformed_matches = transform_match_data()
    cleaned_matches = transformed_matches.copy()

    cleaned_matches = remove_duplicate_matches(cleaned_matches)
    cleaned_matches = filter_valid_match_statuses(cleaned_matches)
    cleaned_matches = remove_matches_with_missing_data(cleaned_matches)
    cleaned_matches = remove_matches_with_invalid_goals(cleaned_matches)

    return cleaned_matches


def main() -> None:
    cleaned_matches = clean_match_data()
    print(cleaned_matches)


if __name__ == "__main__":
    main()