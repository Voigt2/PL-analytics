# Dataset Source and Research

## 1. Data Source

- **Provider:** Football-Data.co.uk
- **Website:** https://www.football-data.co.uk/england.php
- **Dataset:** English Premier League historical match data
- **Format:** CSV
- **Competition:** English Premier League

## 2. Why This Source?

Football-Data.co.uk was selected because it provides historical football match data in CSV format, making it suitable for data analysis and statistical modeling using Python.

## 3. Selected Seasons

| Season | Purpose |
|---|---|
| 2023/24 | Historical data and model training |
| 2024/25 | Historical data and model training |
| 2025/26 | Main exploratory and statistical analysis |


## 4. Available Data

The dataset contains information about matches, including:
- Match date
- Home and away teams
- Full-time and half-time results
- Goals scored
- Match statistics, when available

## 5. Initial Considerations

- Column availability may vary between seasons.
- Some fields may contain missing values.
- Team names and date formats may require standardization.
- Data quality must be checked before analysis.

## 6. Source Documentation

https://www.football-data.co.uk/notes.txt

## 7. Data Usage

Original CSV files are stored locally in `data/raw/`. Processed datasets will be stored in `data/processed/`.

Source access date: 2026-12-22