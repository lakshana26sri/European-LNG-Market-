# European LNG market intelligence

**How did reported EU LNG import patterns and partner concentration change after 2021?** This research project uses SQL and DuckDB to analyse monthly Eurostat import statistics, with Python charts and a short market briefing. It is an aggregate trade study, not vessel or cargo tracking.

## Findings

- Reported EU-aggregate LNG entries increased from **80.5 billion m³ in 2021** to **146.4 billion m³ in 2025**. The retrieved EU monthly LNG total has no data for 2019–2020, so those years are not treated as zero.
- The United States' share of the reported LNG total increased from **20.9% in 2021 to 37.8% in 2025**. In this monthly dataset a partner can mean **last consignment**, not the ultimate producing country.
- In 2025, individually named countries accounted for about 87.2% of the reported total; **12.8% was not accounted for by those rows**. This includes unspecified/aggregate partners and any reconciliation gap. The 2024 gap was 19.4%, so a single concentration estimate would imply more certainty than the data support.

![EU LNG imports and gas import entries](figures/01_import_mix.png)

LNG is included within the reported natural-gas category; the bars are not additive. EU aggregate entries may include intra-EU flows and must not be interpreted as EU external import dependency or the LNG share of EU consumption. This project cannot determine the actual impact of a supply disruption.

## Explore the work

| Question | Output |
|---|---|
| What are the main findings and caveats? | [Three-page market briefing](reports/LNG_Market_Briefing.pdf) |
| How did the partner mix change? | [Partner chart](figures/02_partners.png) and `outputs/03_supplier_concentration.csv` |
| How uncertain is concentration? | [Concentration chart](figures/03_concentration.png) and `outputs/06_concentration_bounds.csv` |
| Compare selected reporting countries | `outputs/07_importer_comparison.csv` (complete years only) |
| What does the monthly pattern look like? | [Seasonality chart](figures/04_seasonality.png) and `outputs/04_seasonality.csv` |
| What did the SQL do? | Numbered queries in `sql/`: checks, trends, partner shares, seasonality, price join and concentration bounds |

HHI bounds are conditional on the accuracy of reported totals and named partner volumes. The lower bound sums the squared named shares; the upper bound assigns all residual volume to the largest named country. Unassigned volume could include suppressed, unspecified, aggregated or otherwise unreconciled records. These are sensitivity bounds on reported partners, not true ultimate-origin concentration or a disruption forecast.

## Reproduce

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

On Windows, use `.venv\Scripts\activate`. The EU-27 Eurostat source is `nrg_ti_gasm`; the principal findings focus on the EU aggregate, and SQL also reports complete-year totals for five selected countries. Source data can be revised, so fresh downloads may produce different numbers. See [data documentation](data/README.md) for provenance and publication constraints.

## Sources and use

Eurostat, [natural gas imports, monthly data (nrg_ti_gasm)](https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_gasm/default/table?lang=en), retrieved 16 December 2026, MIO_M3. [Eurostat methodology](https://ec.europa.eu/eurostat/cache/metadata/en/nrg_ti_oilm_esms.htm) describes the last-consignment basis. Eurostat permits reuse of its statistical data with acknowledgement, subject to applicable exceptions; see the [reuse policy](https://ec.europa.eu/eurostat/help/copyright-notice).

An optional local analysis uses the International Monetary Fund's [Global price of Natural gas, EU (PNGASEUUSDM)](https://fred.stlouisfed.org/series/PNGASEUUSDM), via FRED. FRED marks the series as copyrighted. To use it locally, run `python scripts/download_data.py --with-prices` before preparation and analysis; its data, chart and earlier price-based briefing are excluded from Git. The public briefing and figures use Eurostat data only. The project is independent and not affiliated with Eurostat, the IMF or FRED.
