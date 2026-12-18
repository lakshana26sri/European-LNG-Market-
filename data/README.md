# Data and provenance

## Eurostat

Dataset `nrg_ti_gasm`, retrieved 16 December 2026 using the public Eurostat API. Parameters: monthly; natural gas `G3000` and LNG `G3200`; units `MIO_M3`; reporters EU27_2020, BE, ES, FR, IT and NL; 2019-01 to 2025-12; all partner categories. `data/processed/eurostat_observed.csv` contains observed cells only; a missing row is not assumed to be a zero. The `status` column retains Eurostat flags where provided. Dataset updates can revise results.

Eurostat generally permits reuse of its statistical data with attribution, subject to dataset-specific exceptions; see its [copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice).

The EU aggregate's LNG `TOTAL` has no observed monthly records in 2019–2020 in this extract, but all months in 2021–2025 are present. Natural gas `G3000` includes LNG; do not add it to `G3200`. The monthly partner dimension may represent the last consignment, not ultimate extraction. Re-exports, transit and intra-EU movements complicate any interpretation of EU-aggregate totals as external supply. See [Eurostat monthly energy metadata](https://ec.europa.eu/eurostat/cache/metadata/en/nrg_ti_oilm_esms.htm) and [gas supply statistics](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Natural_gas_supply_statistics).

For concentration, SQL includes only two-letter individual partner rows as named countries and uses the reported `TOTAL` as denominator; `TOTAL` and the `NSP` and other aggregate groups are not counted as individual suppliers. Missing or aggregate partner amounts remain in the residual. Partial coverage can cause partner sums to be lower than reported totals. The bounds group unassigned volume under explicit extreme assumptions and do not correct data errors or prove the original country of production.

## IMF / FRED price data

International Monetary Fund, Global price of Natural gas, EU [PNGASEUUSDM], retrieved from FRED, Federal Reserve Bank of St. Louis, 16 December 2026, https://fred.stlouisfed.org/series/PNGASEUUSDM. Monthly period averages in nominal US dollars per million metric British thermal units; no currency or energy conversion is applied. Prices are market context, not proof of cause, and may be revised.

FRED marks this series copyrighted and points to IMF terms. Raw and processed price datasets, the price-joined table, the price chart and the older price-based PDF are excluded from Git. The optional `download_data.py --with-prices` retrieves the series locally. Full external reuse rights were not independently established. The public PDF and seasonality chart use Eurostat only.
