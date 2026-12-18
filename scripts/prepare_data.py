"""Decode Eurostat JSON-stat values to tabular data, preserving missingness."""
from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
raw=ROOT/'data/raw'
out=ROOT/'data/processed';out.mkdir(exist_ok=True)
x=json.loads((raw/'eurostat_nrg_ti_gasm.json').read_text())
ids=x['id']; sizes=x['size']; dimensions=[]
for dim in ids:
    cat=x['dimension'][dim]['category']
    dimensions.append([k for k,v in sorted(cat['index'].items(),key=lambda p:p[1])])
labels=x['dimension']['partner']['category']['label']
statuses=x.get('status',{})
records=[]
for key,value in x['value'].items():
    index=int(key); positions=[]
    for size in reversed(sizes): positions.append(index%size);index//=size
    fields={name:dimensions[i][pos] for i,(name,pos) in enumerate(zip(ids,reversed(positions)))}
    records.append({'product':fields['siec'],'partner':fields['partner'],
                    'partner_label':labels.get(fields['partner'],fields['partner']),
                    'reporter':fields['geo'],'month':fields['time'],
                    'volume_mcm':value,'status':statuses.get(key,'')})
pd.DataFrame(records).to_csv(out/'eurostat_observed.csv',index=False)
price_file=raw/'fred_pngaseuusdm.csv'
if price_file.exists():
    prices=pd.read_csv(price_file)
    prices['month']=pd.to_datetime(prices.observation_date).dt.strftime('%Y-%m')
    prices=prices[(prices.month>='2019-01') & (prices.month<='2025-12')]
    prices[['month','PNGASEUUSDM']].rename(columns={'PNGASEUUSDM':'usd_per_mmbtu'}).to_csv(out/'fred_prices_local.csv',index=False)
    print('Optional FRED months:',len(prices))
print('Decoded observed Eurostat cells:',len(records))
