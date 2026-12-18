"""Acquire official source data; raw IMF data are not included for redistribution."""
from pathlib import Path
import argparse
import json
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw'
RAW.mkdir(parents=True, exist_ok=True)
parser=argparse.ArgumentParser()
parser.add_argument('--with-prices',action='store_true',help='Also download optional copyrighted IMF/FRED price data for local use')
args=parser.parse_args()
url='https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_gasm'
params={'lang':'en','freq':'M','unit':'MIO_M3','siec':['G3200','G3000'],
        'geo':['EU27_2020','ES','FR','NL','IT','BE'],
        'sinceTimePeriod':'2019-01','untilTimePeriod':'2025-12'}
response=requests.get(url,params=params,timeout=120); response.raise_for_status()
payload=response.json()
if payload.get('class')!='dataset' or not payload.get('value'):
    raise ValueError('Eurostat response did not contain data')
(RAW/'eurostat_nrg_ti_gasm.json').write_text(json.dumps(payload),encoding='utf-8')
if args.with_prices:
    response=requests.get('https://fred.stlouisfed.org/graph/fredgraph.csv',
                          params={'id':'PNGASEUUSDM','cosd':'2019-01-01','coed':'2025-12-31'},timeout=60)
    response.raise_for_status()
    if 'PNGASEUUSDM' not in response.text[:200]:raise ValueError('Unexpected FRED response')
    (RAW/'fred_pngaseuusdm.csv').write_text(response.text,encoding='utf-8')
print('Downloaded sources. Historical revisions may change results.')
