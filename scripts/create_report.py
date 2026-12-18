"""Generate the public market briefing from the saved Eurostat SQL outputs."""
import csv
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

ROOT = Path(__file__).resolve().parents[1]

def rows(name):
    with (ROOT / 'outputs' / name).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

annual = {int(r['year']): r for r in rows('02_import_trends.csv')}
shares = {(int(r['year']), r['partner']): r for r in rows('03_supplier_concentration.csv')}
bounds = {int(r['year']): r for r in rows('06_concentration_bounds.csv')}
countries = {(int(r['year']), r['reporter']): r for r in rows('07_importer_comparison.csv')}
years = range(2021, 2026)
def volume(year):
    return float(annual[year]['lng_mcm']) / 1000
def partner(year, code, field='share_pct'):
    return float(shares[year, code][field])
def country(year, code):
    return float(countries[year, code]['lng_mcm']) / 1000
def hhi(year, field):
    return float(bounds[year][field])

navy = HexColor('#17374d')
teal = HexColor('#167d79')
muted = HexColor('#566c78')
grey = HexColor('#b8cbd3')
pale = HexColor('#e8f1f2')
ink = HexColor('#243642')
rule = HexColor('#d6e0e4')
W, H = A4
M = 42
CW = W - 2*M
out = ROOT / 'reports/LNG_Market_Briefing.pdf'
out.parent.mkdir(exist_ok=True)
c = canvas.Canvas(str(out), pagesize=A4)
c.setTitle('European LNG market intelligence')
c.setAuthor('Lakshana Sridhar')
body = ParagraphStyle('body', fontName='Helvetica', fontSize=10.3, leading=14.1, textColor=ink)
note = ParagraphStyle('note', parent=body, fontSize=8.6, leading=11.3, textColor=muted)

def p(s, y, width=CW, x=M, style=body):
    obj = Paragraph(s, style)
    _, h = obj.wrap(width, H)
    obj.drawOn(c, x, y-h)
    return y-h

def label(s, x, y, size=10, color=ink, bold=False, align='left'):
    c.setFillColor(color)
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    (c.drawRightString if align=='right' else c.drawString)(x, y, s)

def header(title, subtitle):
    label('EUROPEAN LNG MARKET INTELLIGENCE', M, H-43, 9, teal, True)
    label(title, M, H-73, 23, navy, True)
    label(subtitle, M, H-92, 10, muted)
    c.setStrokeColor(rule); c.line(M,H-103,W-M,H-103)

def section(s, y):
    label(s, M, y, 13, navy, True)
    return y-17

def footer(page):
    c.setStrokeColor(rule); c.line(M, 42, W-M, 42)
    label('Lakshana Sridhar  |  Independent research  |  December 2026', M, 27, 8, muted)
    label(str(page), W-M, 27, 8, muted, align='right')
    c.showPage()

def comparison(items, top, maxv, unit):
    """Paired horizontal bars for two years; values remain directly readable."""
    x = M+104; barw = CW-104-43
    c.setFillColor(grey); c.rect(x,top,9,7,fill=1,stroke=0)
    label('2021', x+13, top, 9, muted, True)
    c.setFillColor(teal); c.rect(x+58,top,9,7,fill=1,stroke=0)
    label('2025', x+71, top, 9, teal, True)
    label(unit, W-M, top, 8.5, muted, align='right')
    for i,(name,v1,v2) in enumerate(items):
        y = top-23-i*29
        label(name,M,y-5,10,ink)
        for j,(v,col) in enumerate(((v1,grey),(v2,teal))):
            yy = y-j*10
            c.setFillColor(col); c.rect(x, yy-4, v/maxv*barw,7,fill=1,stroke=0)
            label(f'{v:.1f}', x+v/maxv*barw+5, yy-3,8.4,ink)
    return top-23-len(items)*29

header('Europe’s LNG trade after 2021','Market briefing | EU-27 monthly reporting, 2021-2025')
y=H-119
y=p('How did Europe’s reported LNG trade change during and after the energy crisis, and what does the shift in trading partners mean for supply exposure?',y)
# Headline numbers
top=y-13; boxh=61; gap=9; bw=(CW-2*gap)/3
for i,(big,caption) in enumerate([
    (f'+{(volume(2025)/volume(2021)-1)*100:.0f}%','Reported LNG volume, 2021-25'),
    (f'{partner(2025,"US"):.1f}%','US share in 2025'),
    (f'{partner(2025,"RU","volume_mcm")/1000:.1f} bcm','Russian LNG entries, 2025')]):
    x=M+i*(bw+gap)
    c.setFillColor(pale); c.roundRect(x,top-boxh,bw,boxh,5,fill=1,stroke=0)
    label(big,x+10,top-25,20,teal,True)
    label(caption,x+10,top-44,8.1,muted)
y=section('01  The 2022 shift was substantial',top-boxh-23)
# Compact annual volume chart
base=y-121; chart_h=104; step=(CW-45)/5; bw=45
for i,yr in enumerate(years):
    x=M+22+i*step; v=volume(yr); h=v/160*chart_h
    c.setFillColor(teal if yr in (2022,2025) else grey)
    c.rect(x,base,bw,h,fill=1,stroke=0)
    label(f'{v:.1f}',x+bw/2-13,base+h+5,9,ink,True)
    label(str(yr),x+bw/2-10,base-15,9,muted)
label('bcm',M,y-9,8.5,muted)
c.setStrokeColor(rule); c.line(M,base,W-M,base)
y=p(f'Reported LNG entries rose by {(volume(2022)/volume(2021)-1)*100:.0f}% in 2022. The IEA links the wider European shift to the loss of Russian pipeline deliveries; REPowerEU, launched in May 2022, sought to diversify energy supply. [2, 3] The annual comparison is consistent with that context but cannot isolate its causal effect.',base-28)
y=section('02  A changing mix of reported partners',y-22)
y=comparison([(n,partner(2021,k),partner(2025,k)) for n,k in [('United States','US'),('Russia','RU'),('Qatar','QA')]],y,42,'% of reported LNG')
y=p(f'Russia’s reported share fell from {partner(2021,"RU"):.1f}% to {partner(2025,"RU"):.1f}%, yet absolute LNG entries were almost unchanged ({partner(2021,"RU","volume_mcm")/1000:.2f} vs {partner(2025,"RU","volume_mcm")/1000:.2f} bcm). The decline in share therefore does not demonstrate an equivalent reduction in Russian LNG exposure.',y-3)
y=p('<b>Market implication.</b> Greater access to LNG can diversify gas procurement away from pipelines, but reliance on internationally traded cargoes introduces exposure to competing buyers, freight and terminal capacity. A changing partner mix is therefore not the same as eliminating supply risk.',y-12)
p('Data: Eurostat nrg_ti_gasm [1]. Partner refers to reported last consignment, not necessarily the country of production.',y-9,style=note)
footer(1)

header('What changed in supply exposure?','Concentration, selected importing countries and commercial implications')
y=section('03  Higher concentration, despite incomplete attribution',H-125)
y=p('The Herfindahl-Hirschman Index (HHI) measures concentration by summing squared percentage shares. The range reflects alternative allocations of volume not reconciled to named partners.',y)
# Directly labelled HHI sensitivity intervals
top=y-18; x=M+65; barw=CW-65-86
label('HHI range',x,top,8.5,muted)
label('Unassigned',W-M,top,8.5,muted,align='right')
for i,yr in enumerate(years):
    yy=top-20-i*23
    lo=hhi(yr,'hhi_lower_bound'); hi=hhi(yr,'hhi_upper_bound')
    label(str(yr),M,yy-3,10,ink)
    start=x+(lo/3200)*barw; end=x+(hi/3200)*barw
    c.setStrokeColor(rule); c.setLineWidth(2); c.line(x,yy,x+barw,yy)
    c.setStrokeColor(teal); c.setLineWidth(4); c.line(start,yy,end,yy)
    c.setFillColor(teal); c.circle(start,yy,3,fill=1,stroke=0)
    label(f'{lo:.0f}-{hi:.0f}',x,yy+5,8,muted)
    label(f'{hhi(yr,"unexplained_pct"):.1f}%',W-M,yy-3,9,ink,align='right')
y=top-20-5*23
y=p(f'The 2025 lower estimate ({hhi(2025,"hhi_lower_bound"):.0f}) exceeds the 2021 upper estimate ({hhi(2021,"hhi_upper_bound"):.0f}) under the stated assumptions. Concentration among reported partners increased, although this is not a measure of ultimate supplier concentration or the impact of disruption.',y)
y=section('04  Import geography also changed',y-22)
y=comparison([(n,country(2021,k),country(2025,k)) for n,k in [('Netherlands','NL'),('France','FR'),('Spain','ES'),('Italy','IT'),('Belgium','BE')]],y,32,'bcm')
y=p('The Netherlands recorded the largest absolute increase among these five reporters. For market participants, the changing geography raises questions about terminal access, cargo competition, onward flows and contract flexibility.',y-1)
y=section('Scope and sources',y-20)
y=p('Public analysis uses Eurostat only. EU totals may include intra-EU flows; LNG is part of the natural gas category, not an additional volume. EU LNG totals for 2019-2020 are missing, not zero. Lower HHI sums named shares; the upper assigns residual volume to the largest named partner. No cargo, route or contract-level data are modelled.',y,style=note)
y=p('[1] <link href="https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_gasm/default/table?lang=en" color="#167d79">Eurostat, monthly natural gas imports</link> (extract: 16 Dec 2026). [2] <link href="https://www.iea.org/reports/gas-market-report-q1-2023" color="#167d79">IEA, Gas Market Report Q1 2023</link>. [3] <link href="https://commission.europa.eu/topics/energy/repowereu_en" color="#167d79">European Commission, REPowerEU</link>.',y-5,style=note)
assert y>48, f'Page 2 content exceeds footer: {y}'
footer(2)
c.save()
print(out)
