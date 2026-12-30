# Metadata: monthly-temperature-anomalies.csv

How much warmer or colder each month was than usual, by country, from January 1940 to November 2026.

- **One row** = one country or area x one month.
- **Rows:** 222,159, plus one header row. 213 countries and areas.
- **Colombia:** 1,043 rows, 1940-01 to 2026-11.
- **Format:** comma-separated.

## Columns

| Column | Meaning | Unit | Example |
|---|---|---|---|
| `Entity` | Country or area name | text | `Colombia` |
| `Code` | Short code for the entity (ISO 3-letter for countries; `OWID_` codes are Our World in Data's own) | text | `COL` |
| `Month` | Month of the observation | year-month | `2026-11` |
| `Temperature anomaly` | Average temperature of that month minus the 1991-2020 average of the same calendar month, for the same place | degrees Celsius | `1.8` = 1.8 °C warmer than usual |

A positive value is warmer than the 1991-2020 average, a negative value is colder.

## Method (as described by Our World in Data)

- Based on ERA5, a reanalysis: a weather model combined with observations. It is not a direct set of station readings.
- Temperatures were converted from kelvin to Celsius.
- Country averages cover land only and are weighted by latitude. Global averages cover land and ocean.

## Caveats

- Each month is compared with its own calendar month, so a November value is compared with past Novembers.
- Recent months are preliminary and can be revised.
- These values will not match IDEAM station records.

## Source

- **Original data:** Copernicus Climate Change Service, ERA5 monthly averaged data. Contains modified Copernicus Climate Change Service information (2026).
- **Processing:** Our World in Data.
- **Link:** https://ourworldindata.org/grapher/monthly-temperature-anomalies
- **Downloaded:** 25 December 2026, full data ZIP. The page showed a last update of 10 December 2026.
