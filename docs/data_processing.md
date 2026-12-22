# Data Processing

## Overview

This document describes the data processing pipeline used to prepare Premier League match datasets for analysis and future applications.

## Input Data

- Source: Football-Data.co.uk
- Competition: English Premier League
- Format: CSV
- Location: `data/raw/`
- Each season contains 380 matches.

Raw datasets are preserved without modifications.

## Processing Steps

1. Load all CSV files from `data/raw/`.
2. Select relevant core and optional columns.
3. Convert match dates to datetime.
4. Convert statistical columns to numeric types.
5. Add a `Season` column based on the source filename.
6. Combine all seasons into a single dataset.
7. Sort matches chronologically.
8. Validate the consolidated dataset.
9. Export the result to `data/processed/`.

## Column Selection

Core columns contain match identification, teams, scores and results.

Optional columns contain match statistics such as shots, corners, fouls, cards, referee and attendance information.

Betting odds columns are excluded from the processed dataset.

## Missing Values

Missing values in optional columns are preserved.

Rows are not removed solely because optional information is unavailable. No arbitrary imputation is performed.

## Output

- File: `premier_league_matches.csv`
- Location: `data/processed/`
- Expected initial size: 1,140 matches across three seasons.

## Validation

The pipeline checks:

- Expected total number of matches.
- 380 matches per season.
- Missing values in required columns.
- Duplicate matches.
- Valid match result categories.
- Negative values in numeric statistics.

## Execution

Run the pipeline from the project root:

```bash
python scripts/clean_data.py
```