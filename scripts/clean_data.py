
from pathlib import Path

import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed"

# Columns required for the project
CORE_COLUMNS = [
    "Div", "Date", "Time",
    "HomeTeam", "AwayTeam",
    "FTHG", "FTAG", "FTR",
    "HTHG", "HTAG", "HTR"
]

# Additional columns that may be useful for analysis
OPTIONAL_COLUMNS = [
    "HS", "AS", "HST", "AST",
    "HC", "AC", "HF", "AF",
    "HY", "AY", "HR", "AR",
    "Referee", "Attendance"
]

SELECTED_COLUMNS = CORE_COLUMNS + OPTIONAL_COLUMNS

NUMERIC_COLUMNS = [
    "FTHG", "FTAG", "HTHG", "HTAG",
    "HS", "AS", "HST", "AST",
    "HC", "AC", "HF", "AF",
    "HY", "AY", "HR", "AR",
    "Attendance"
]


def load_datasets():
    """Load all Premier League CSV files from the raw data directory."""
    datasets = {}

    csv_files = sorted(RAW_DATA_PATH.glob("PL_*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No Premier League CSV files found in {RAW_DATA_PATH}"
        )

    for file in csv_files:
        season = file.stem.replace("PL_", "")
        datasets[season] = pd.read_csv(file)

    return datasets


def process_dataset(data, season):
    """Select and standardize columns for a single season."""

    # Check whether all required columns are available
    missing_columns = [
        column for column in CORE_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Season {season} is missing required columns: {missing_columns}"
        )

    # Keep required columns and optional columns that are available
    available_columns = [
        column for column in SELECTED_COLUMNS
        if column in data.columns
    ]

    processed = data[available_columns].copy()

    # Convert dates
    processed["Date"] = pd.to_datetime(
        processed["Date"],
        dayfirst=True,
        errors="coerce"
    )

    if processed["Date"].isna().any():
        raise ValueError(
            f"Invalid or missing dates found in season {season}"
        )

    # Convert numeric columns
    for column in NUMERIC_COLUMNS:
        if column in processed.columns:
            processed[column] = pd.to_numeric(
                processed[column],
                errors="raise"
            )

    # Add season identification
    processed["Season"] = season

    return processed


def combine_datasets(datasets):
    """Process and combine all seasons into a single DataFrame."""

    processed_datasets = []

    for season, data in datasets.items():
        processed = process_dataset(data, season)
        processed_datasets.append(processed)

        print(f"Processed season {season}: {processed.shape[0]} matches")

    combined = pd.concat(
        processed_datasets,
        ignore_index=True,
        sort=False
    )
    combined = combined.sort_values(
    by=["Date", "HomeTeam"]
).reset_index(drop=True)
    
    return combined



def validate_dataset(data, expected_rows):
    """Validate the final processed dataset."""

    # Check total number of rows
    if len(data) != expected_rows:
        raise ValueError(
            f"Unexpected number of rows: {len(data)}. "
            f"Expected: {expected_rows}"
        )

    # Check required columns
    if data[CORE_COLUMNS].isna().any().any():
        raise ValueError("Missing values found in required columns.")

    # Check duplicate matches
    duplicate_columns = ["Season", "Date", "HomeTeam", "AwayTeam"]

    if data.duplicated(subset=duplicate_columns).any():
        raise ValueError("Duplicate matches found.")

    # Check number of matches per season
    matches_per_season = data.groupby("Season").size()

    if not (matches_per_season == 380).all():
        raise ValueError(
            f"Unexpected number of matches per season:\n"
            f"{matches_per_season}"
        )

    # Check valid match results
    valid_results = ["H", "D", "A"]

    if not data["FTR"].isin(valid_results).all():
        raise ValueError("Unexpected values found in FTR.")

    # Check negative values in numeric statistics
    numeric_columns = [
        column for column in NUMERIC_COLUMNS
        if column in data.columns
    ]

    if (data[numeric_columns].dropna() < 0).any().any():
        raise ValueError("Negative values found in numeric columns.")

    print("Dataset validation passed.")



def save_dataset(data):
    """Export the processed dataset to a CSV file."""

    PROCESSED_DATA_PATH.mkdir(parents=True, exist_ok=True)

    output_file = PROCESSED_DATA_PATH / "premier_league_matches.csv"

    data.to_csv(output_file, index=False)

    print(f"Processed dataset saved to: {output_file}")


def main():
    datasets = load_datasets()

    expected_rows = sum(len(data) for data in datasets.values())

    combined = combine_datasets(datasets)

    validate_dataset(combined, expected_rows)

    save_dataset(combined)

    print("\nProcessing completed successfully.")
    print(f"Total matches: {len(combined)}")
    print(f"Seasons: {combined['Season'].nunique()}")
    print(f"Dataset shape: {combined.shape}")


if __name__ == "__main__":
    main()
