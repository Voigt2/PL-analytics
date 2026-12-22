# Premier League Dataset — Data Dictionary

## 1. Overview

This document describes the variables available in the Premier League match datasets provided by Football-Data.co.uk.

Only match information, results and sporting statistics relevant to the project's analytical and predictive objectives are included.

Column availability may vary between seasons.

## 2. Match Information

| Column | Description |
|---|---|
| Div | League division |
| Date | Match date |
| Time | Match kick-off time |
| HomeTeam | Home team |
| AwayTeam | Away team |
| Attendance | Match attendance |
| Referee | Match referee |

## 3. Match Results

| Column | Description |
|---|---|
| FTHG / HG | Full-time home team goals |
| FTAG / AG | Full-time away team goals |
| FTR / Res | Full-time result (H, D, A) |
| HTHG | Half-time home team goals |
| HTAG | Half-time away team goals |
| HTR | Half-time result (H, D, A) |

### Result Codes

| Code | Meaning |
|---|---|
| H | Home team win |
| D | Draw |
| A | Away team win |

## 4. Expected Goals

| Column | Description |
|---|---|
| HxG | Home team expected goals |
| AxG | Away team expected goals |

## 5. Match Statistics

| Column | Description |
|---|---|
| HS | Home team shots |
| AS | Away team shots |
| HST | Home team shots on target |
| AST | Away team shots on target |
| HHW | Home team hits woodwork |
| AHW | Away team hits woodwork |
| HC | Home team corners |
| AC | Away team corners |
| HF | Home team fouls committed |
| AF | Away team fouls committed |
| HFKC | Home team free kicks conceded |
| AFKC | Away team free kicks conceded |
| HO | Home team offsides |
| AO | Away team offsides |
| HY | Home team yellow cards |
| AY | Away team yellow cards |
| HR | Home team red cards |
| AR | Away team red cards |
| HBP | Home team booking points |
| ABP | Away team booking points |

## 6. Important Notes

- Not all variables are available across every season.
- Missing values must be investigated before data processing.
- Free kicks conceded may include fouls, offsides and other offenses.
- Booking points follow the provider's scoring convention: 10 points for a yellow card and 25 points for a red card.
- The original datasets must remain unchanged in `data/raw/`.

## 7. Source

**Provider:** Football-Data.co.uk

**Official documentation:** https://www.football-data.co.uk/notes.txt