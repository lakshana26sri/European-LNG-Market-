# European LNG Market Intelligence

How did Europe's LNG trade change following the 2022 energy crisis, and what does the changing mix of trading partners mean for security of supply?

I used monthly Eurostat trade data, SQL (DuckDB) and Python to investigate changes in LNG imports, partner concentration and the geography of European gas trade. The analysis focuses on 2021-2025, the five years with complete EU-27 LNG totals in the retrieved dataset.

**[Read the two-page market briefing](reports/LNG_Market_Briefing.pdf)** for the main findings, geopolitical context and commercial implications.

## Key findings

- **A structural shift towards LNG.** Reported EU-27 LNG entries rose from 80.5 bcm in 2021 to 132.6 bcm in 2022 and 146.4 bcm in 2025, an increase of 82% over four years. LNG's share of reported natural gas entries rose from 12.5% to 30.7%.
- **A growing role for the US.** The US share of reported LNG volume increased from 20.9% to 37.8%. In contrast, Qatar's share fell from 20.7% to 6.6%.
- **A smaller Russian share did not mean less Russian LNG.** Russia's share fell from 15.8% to 8.7%, while its reported LNG volume was almost unchanged (12.75 bcm in 2021 and 12.73 bcm in 2025).
- **Partner concentration increased despite uncertainty.** The 2025 lower HHI estimate (1,912) exceeded the 2021 upper estimate (1,690), under the project's reconciliation assumptions. Around 12.8% of 2025 volume could not be allocated to individually named partner rows.

![Annual EU LNG entries within reported natural gas imports](figures/01_import_mix.png)

LNG is included in the natural gas total. The EU aggregate may include intra-EU transactions and is not a measure of external import dependency or LNG's share of consumption.

## Geopolitical and commercial context

In 2022, Russia's invasion of Ukraine and the reduction in Russian pipeline deliveries reshaped European gas procurement. LNG helped meet the shortfall, while the European Commission's REPowerEU plan prioritised diversification, energy savings and clean energy. ([IEA, 2023](https://www.iea.org/reports/gas-market-report-q1-2023); [European Commission, REPowerEU](https://commission.europa.eu/topics/energy/repowereu_en))

The findings illustrate an important distinction: diversifying away from pipeline gas does not necessarily eliminate dependence on particular LNG trading partners. Greater reliance on cargoes also increases the relevance of global competition, terminal access and shipping costs. Among the five selected reporting countries, the Netherlands recorded the largest absolute LNG increase, from 10.3 bcm to 28.1 bcm.

![Shares of selected reported trading partners in 2021 and 2025](figures/02_partners.png)

These patterns are consistent with the wider gas-market reorganisation, but annual trade statistics do not establish the causal impact of any specific event or policy. Eurostat's partner designation can refer to the country of last consignment rather than the original producer.

## Data and analytical approach

The analysis uses the Eurostat monthly natural gas import dataset (nrg_ti_gasm), covering EU-27 and five selected reporters: Belgium, France, Italy, the Netherlands and Spain.

- **Data quality:** retained observed values and source flags, checked reporting completeness and kept missing records separate from reported zeros.
- **SQL / DuckDB:** grouped monthly volumes into annual trends, calculated partner shares and rankings, reconciled named-partner totals, compared selected reporting countries and investigated seasonality.
- **Concentration sensitivity:** calculated conditional HHI bounds rather than assigning the unmatched volume to an arbitrary partner.
- **Python:** generated visualisations and the market briefing from saved SQL outputs.

The HHI lower bound sums squared named-partner percentage shares; the upper bound assigns all unmatched volume to the largest named partner. The assumptions are conditional on the published total and named entries being accurate. Unmatched volume may comprise unspecified or aggregate partners and reconciliation differences. These ranges describe concentration in reported partners, not verified ultimate-origin exposure.

## Explore the analysis

| Research area | Output |
|---|---|
| Annual import trends and mix | [SQL output](outputs/02_import_trends.csv) |
| Partner shares and rankings | [SQL output](outputs/03_supplier_concentration.csv) |
| Concentration and uncertainty | [Chart](figures/03_concentration.png), [SQL output](outputs/06_concentration_bounds.csv) |
| Importer comparison | [SQL output](outputs/07_importer_comparison.csv) |
| Monthly seasonality | [Chart](figures/04_seasonality.png), [SQL output](outputs/04_seasonality.csv) |
| Data quality | [Validation report](outputs/01_data_validation.csv) |
| Queries | [SQL files](sql/) |

## Reproduce the results

With Python and internet access:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py
python scripts/prepare_data.py
python scripts/analyse.py
python scripts/visualise_results.py
python scripts/create_report.py
python -m unittest discover -s tests -v
```

On Windows, use `.venv\Scripts\activate`. The briefing can also be regenerated directly from the committed CSV outputs with `python scripts/create_report.py` after installing dependencies. The reference extract was retrieved on 16 December 2026; revised source data may yield different results.

## Sources and limitations

- [Eurostat, natural gas imports (nrg_ti_gasm)](https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_gasm/default/table?lang=en), monthly volumes in million m³; converted to bcm for reporting. See [methodology](https://ec.europa.eu/eurostat/cache/metadata/en/nrg_ti_oilm_esms.htm) and [reuse policy](https://ec.europa.eu/eurostat/help/copyright-notice).
- [IEA, Gas Market Report Q1 2023](https://www.iea.org/reports/gas-market-report-q1-2023) and [European Commission, REPowerEU](https://commission.europa.eu/topics/energy/repowereu_en) provide historical context rather than model inputs.
- EU-27 LNG totals for 2019-2020 are unavailable in the extract. This is an aggregate trade study, not cargo tracking, freight modelling or a disruption forecast.

See [data documentation](data/README.md) for provenance and publication constraints. Optional local gas-price analysis uses the copyrighted IMF series [PNGASEUUSDM](https://fred.stlouisfed.org/series/PNGASEUUSDM) via FRED; run `python scripts/download_data.py --with-prices` before preparation and analysis. The price data and chart are excluded from Git. The public briefing uses only Eurostat numerical data and cited historical context.

Independent research project; not affiliated with Eurostat, the IEA, the European Commission, the IMF or FRED.
