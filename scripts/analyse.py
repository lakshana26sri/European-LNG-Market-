"""Execute named SQL analyses over local source tables."""
from pathlib import Path
import duckdb

ROOT=Path(__file__).resolve().parents[1]
con=duckdb.connect()
imports=str(ROOT/'data/processed/eurostat_observed.csv').replace("'","''")
con.execute(f"CREATE VIEW imports AS SELECT * FROM read_csv('{imports}', all_varchar=false, nullstr='')")
price_path=ROOT/'data/processed/fred_prices_local.csv'
if price_path.exists():
    prices=str(price_path).replace("'","''")
    con.execute(f"CREATE VIEW prices AS SELECT * FROM read_csv('{prices}', all_varchar=false, nullstr='')")
duplicate=con.execute("SELECT count(*) FROM (SELECT product,partner,reporter,month,count(*) n FROM imports GROUP BY ALL HAVING n>1)").fetchone()[0]
if duplicate:raise ValueError(f'{duplicate} duplicate keys in data')
negative=con.execute('SELECT count(*) FROM imports WHERE volume_mcm<0').fetchone()[0]
if negative:raise ValueError(f'{negative} negative import volumes in data')
out=ROOT/'outputs';out.mkdir(exist_ok=True)
for sqlfile in sorted((ROOT/'sql').glob('*.sql')):
    if sqlfile.name=='05_price_analysis.sql' and not price_path.exists():
        print('Skipping optional price analysis: no locally downloaded IMF/FRED prices')
        continue
    result=con.execute(sqlfile.read_text()).df()
    path=out/(sqlfile.stem+'.csv'); result.to_csv(path,index=False)
    print(sqlfile.name,':',len(result),'rows')
