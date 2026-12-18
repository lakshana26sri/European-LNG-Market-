from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

R=Path(__file__).resolve().parents[1];out=R/'outputs';figdir=R/'figures';figdir.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.titleweight':'bold','savefig.facecolor':'white'})
navy,teal,gold='#203c55','#258a80','#e5a74b'

annual=pd.read_csv(out/'02_import_trends.csv').dropna(subset=['lng_mcm','gas_mcm'])
fig,ax=plt.subplots(figsize=(8,4.2),layout='constrained')
ax.bar(annual.year,annual.gas_mcm/1000,color='#c8d5df',label='Reported natural gas total')
ax.bar(annual.year,annual.lng_mcm/1000,color=teal,label='LNG (part of natural gas total)')
ax.set_title('EU-reported LNG and natural gas import entries',loc='left');ax.set_ylabel('Billion m³ / year');ax.set_xticks(annual.year)
ax.legend(frameon=False);ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
fig.text(.02,-.08,'Eurostat nrg_ti_gasm. Gas total includes LNG; aggregate entries may include intra-EU flows.\n2019–2020 EU LNG totals unavailable. Volumes use the published MIO_M3 unit.',fontsize=8,color='#53636e')
fig.savefig(figdir/'01_import_mix.png',dpi=170,bbox_inches='tight');plt.close(fig)

partners=pd.read_csv(out/'03_supplier_concentration.csv',keep_default_na=False)
select=partners[partners.partner.isin(['US','QA','RU','DZ','NG']) & partners.year.isin([2021,2025])]
pivot=select.pivot(index='partner_label',columns='year',values='share_pct').sort_values(2025)
fig,ax=plt.subplots(figsize=(8,4.4),layout='constrained');y=range(len(pivot))
ax.barh([v-.18 for v in y],pivot[2021],height=.34,color=navy,label='2021')
ax.barh([v+.18 for v in y],pivot[2025],height=.34,color=teal,label='2025')
ax.set_yticks(list(y),pivot.index);ax.set_xlabel('% of reported EU LNG imports');ax.set_title('Named partner shares changed',loc='left');ax.legend(frameon=False);ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
fig.text(.02,-.08,'Eurostat monthly data record partner / last consignment, not verified ultimate origin.\nUnspecified and missing partners are excluded from the bars, not assumed to be zero.',fontsize=8,color='#53636e')
fig.savefig(figdir/'02_partners.png',dpi=170,bbox_inches='tight');plt.close(fig)

c=pd.read_csv(out/'06_concentration_bounds.csv');fig,ax=plt.subplots(figsize=(8,4.3),layout='constrained')
ax.fill_between(c.year,c.hhi_lower_bound,c.hhi_upper_bound,color='#c8e6e1',label='Illustrative bounds from unattributed volume')
ax.plot(c.year,c.hhi_lower_bound,'o-',color=teal,label='Named-partner contribution')
ax.set_title('Partner concentration: uncertainty matters',loc='left');ax.set_ylabel('HHI points (0–10,000)');ax.set_xticks(c.year);ax.set_ylim(0,max(c.hhi_upper_bound)*1.15);ax.legend(frameon=False,fontsize=9);ax.grid(axis='y',alpha=.15)
fig.text(.02,-.08,'Bounds treat unassigned volume as potentially spread across partners or assigned to the largest.\nThey are descriptive limits, not observed supplier HHI or a risk forecast.',fontsize=8,color='#53636e')
fig.savefig(figdir/'03_concentration.png',dpi=170,bbox_inches='tight');plt.close(fig)

season=pd.read_csv(out/'04_seasonality.csv')
fig,ax=plt.subplots(figsize=(8,4.3),layout='constrained')
ax.bar(season.month_number,season.mean_import_mcm/1000,color=teal,width=.68)
ax.set_xticks(range(1,13),['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
ax.set_ylabel('Mean LNG entries (billion m³/month)')
ax.set_title('Monthly pattern in reported LNG entries',loc='left')
ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
fig.text(.02,-.07,'Eurostat nrg_ti_gasm; mean for each calendar month in 2021–2025 (five observations per month).\nChanging volumes and infrastructure can influence the pattern; it is not a causal seasonality estimate.',fontsize=8,color='#53636e')
fig.savefig(figdir/'04_seasonality.png',dpi=170,bbox_inches='tight');plt.close(fig)

price_file=out/'05_price_analysis.csv'
if price_file.exists():
    p=pd.read_csv(price_file);p['month']=pd.to_datetime(p.month)
    fig,axes=plt.subplots(2,1,figsize=(8,5.2),sharex=True,layout='constrained')
    axes[0].plot(p.month,p.lng_imports_mcm/1000,color=teal,lw=1.6);axes[0].set_ylabel('LNG imports\nbillion m³/month');axes[0].set_title('Imports and gas-price context',loc='left')
    axes[1].plot(p.month,p.usd_per_mmbtu,color=gold,lw=1.6);axes[1].set_ylabel('IMF EU benchmark\nUS$/MMBtu');axes[1].set_xlabel('Month')
    for ax in axes: ax.grid(axis='y',alpha=.15)
    fig.text(.02,-.06,'Source: Eurostat; IMF, Global price of Natural gas, EU [PNGASEUUSDM], via FRED.\nMonthly values; association does not establish causation.',fontsize=8,color='#53636e')
    fig.savefig(figdir/'04_price_context.png',dpi=170,bbox_inches='tight');plt.close(fig)
