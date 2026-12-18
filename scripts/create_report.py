"""Create a three-page research briefing from generated charts and saved results."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import csv

root=Path(__file__).resolve().parents[1]
with (root/'outputs/02_import_trends.csv').open(newline='') as f:
    annual={int(row['year']):row for row in csv.DictReader(f)}
with (root/'outputs/03_supplier_concentration.csv').open(newline='') as f:
    shares={(int(row['year']),row['partner']):row for row in csv.DictReader(f)}
with (root/'outputs/06_concentration_bounds.csv').open(newline='') as f:
    bounds={int(row['year']):row for row in csv.DictReader(f)}
try:
    first=float(annual[2021]['lng_mcm'])/1000;last=float(annual[2025]['lng_mcm'])/1000
    share_first=float(shares[(2021,'US')]['share_pct']);share_last=float(shares[(2025,'US')]['share_pct'])
    unassigned=float(bounds[2025]['unexplained_pct'])
except (KeyError,ValueError) as exc:
    raise ValueError('Required 2021 and 2025 input results are incomplete; refusing to generate report') from exc
out=root/'reports/LNG_Market_Briefing.pdf';out.parent.mkdir(exist_ok=True)
c=canvas.Canvas(str(out),pagesize=A4);c.setTitle('European LNG trade flows and supply security');W,H=A4
style=ParagraphStyle('body',fontName='Helvetica',fontSize=9.4,leading=13,textColor=HexColor('#263c4c'))
small=ParagraphStyle('small',parent=style,fontSize=8,leading=10.5)

def text(content,x,y,width,style=style):
    p=Paragraph(content,style);_,h=p.wrap(width,H);p.drawOn(c,x,y-h);return y-h

def heading(title,subtitle):
    c.setFillColor(HexColor('#17374d'));c.setFont('Helvetica-Bold',19);c.drawString(42,H-51,title)
    c.setFillColor(HexColor('#55717d'));c.setFont('Helvetica',10);c.drawString(42,H-69,subtitle)
    c.setStrokeColor(HexColor('#d5e0e5'));c.line(42,H-79,W-42,H-79)

def figure(name,x,y,w,h):c.drawImage(ImageReader(str(root/'figures'/name)),x,y,width=w,height=h,preserveAspectRatio=True,anchor='c',mask='auto')
def footer(page):
    c.setFont('Helvetica',8);c.setFillColor(HexColor('#647984'));c.drawString(42,27,'Independent research | Eurostat | December 2026')
    c.drawRightString(W-42,27,str(page))

heading('European LNG trade flows','Executive briefing | Monthly reporting, 2021-2025')
y=H-99
y=text('<b>Research question.</b> How did reported LNG import patterns and supplier concentration change after 2021, and what does this imply for supply exposure?',42,y,W-84)
y-=10
y=text(f'<b>Three findings.</b> Reported EU-aggregate LNG entries rose from {first:.1f} bcm in 2021 to {last:.1f} bcm in 2025. The US share of reported LNG entries rose from {share_first:.1f}% to {share_last:.1f}%. In 2025, {unassigned:.1f}% of the reported total was not accounted for by individually named partner-country rows, limiting concentration estimates.',42,y,W-84)
y-=8
y=text('These are reported entries by partner / last consignment, not vessel movements or verified ultimate production origin. They do not establish that a geopolitical event caused a change. Aggregate natural-gas entries may include intra-EU flows.',42,y,W-84)
figure('01_import_mix.png',45,270,W-90,245)
text('<b>Commercial implication.</b> A larger LNG role can increase exposure to global cargo competition and infrastructure constraints. Quantify supplier and route exposure with independent cargo, contract and destination data before making supply decisions.',42,260,W-84,small)
footer(1);c.showPage()

heading('Partners and concentration','Reported partners are not always ultimate production origins')
figure('02_partners.png',45,405,W-90,280)
figure('03_concentration.png',45,130,W-90,270)
text('HHI bounds are conditional: the lower bound sums known named-country squared shares; the upper assigns all unattributed volume to the largest known partner. Unreported and aggregate partners make a point estimate misleading, especially in 2024 and 2025.',42,123,W-84,small)
footer(2);c.showPage()

heading('Seasonality and limitations','Historical patterns are descriptive, not causal')
figure('04_seasonality.png',45,355,W-90,285)
y=345
y=text('<b>Interpretation.</b> The chart averages each calendar month over 2021-2025. The comparison spans only five years; changing annual volumes, weather, infrastructure, contracts and other factors can influence the pattern. It does not isolate a causal seasonal effect.',42,y,W-84)
y-=8
y=text('<b>Data quality.</b> Eurostat monthly LNG totals for EU-27 are unavailable in 2019-2020 in this extract. Do not substitute zeros. Named-partner reconciliation gaps are material; missing partner observations are not necessarily zero. The reported EU gas aggregate should not be interpreted as EU external import dependency or as the share of consumption supplied by LNG.',42,y,W-84)
y-=8
text('<b>Source.</b> Eurostat nrg_ti_gasm, million m³. The included reference extract was retrieved 16 December 2026; newer downloads may differ. Eurostat generally permits reuse with attribution, subject to exceptions. See README and data/README for methodology and reproducibility.',42,y,W-84,small)
footer(3);c.save();print(out)
