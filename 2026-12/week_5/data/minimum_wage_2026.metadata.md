# Methodology: minimum_wage_2026.csv

- **Source:** DANE, GEIH 2026 microdata, "Ocupados" files, February to October. Own calculations. https://microdatos.dane.gov.co/index.php/catalog/900
- **Unit:** thousands of workers; `pct_` columns are % of `total`.
- **Workers:** all employed people except unpaid family workers (`P6430` = 6). `Asalariados` = codes 1, 2, 3, 7; `Cuenta propia y patronos` = 4, 5; `Otra posicion` = 8.
- **Hours:** usual weekly hours in the main job (`P6800`): 40 or more, or fewer than 40.
- **Pay, employees:** last month's gross pay (`P6500`). If the worker received transport aid and included it in that pay (`P6585S2` = 1 and `P6585S2A2` = 1), the reported amount (`P6585S2A1`) is subtracted, or $249,095 if unknown.
- **Pay, everyone else:** DANE's labour income (`INGLABO`).
- **Not reported or zero:** pay is blank, 0, 98 or 99, or is zero or less after subtracting the aid.
- **Weights:** each person counts as `FEX_C18` people.
- **Average (`promedio-feb-oct`):** the nine monthly counts added and divided by 9; its percentages use those average counts.
- **Ranges:** pay divided by the 2026 minimum wage, $1,750,905:

| Times the minimum wage | Pay |
|---|---|
| Under 0.5 | below $875,453 |
| 0.5 to 0.9 | $875,453 to $1,575,814 |
| 0.9 to 1.1 | $1,575,815 to $1,925,996 |
| 1.1 to 1.5 | $1,925,997 to $2,626,357 |
| 1.5 to 2 | $2,626,358 to $3,501,810 |
| Over 2 | above $3,501,810 |
