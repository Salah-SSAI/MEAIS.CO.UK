"""Render the public one-page AI setup checklist (requires reportlab)."""
from pathlib import Path
from textwrap import wrap
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('MEAIS-Sans','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('MEAIS-Bold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/resources/ai-setup-checklist.pdf'
OUT.parent.mkdir(exist_ok=True)
width,height=A4
pdf=canvas.Canvas(str(OUT),pagesize=A4)
pdf.setTitle('Business AI Setup Checklist | MEAIS')
pdf.setAuthor('MEAIS')
pdf.setFillColor(HexColor('#081e30'));pdf.rect(0,height-165,width,165,fill=1,stroke=0)
pdf.setFillColor(HexColor('#58e6c5'));pdf.setFont('MEAIS-Bold',13);pdf.drawString(42,height-42,'MEAIS / OPEN-SOURCE AI SETUP & SUPPORT')
pdf.setFillColor(HexColor('#ffffff'));pdf.setFont('MEAIS-Bold',25);pdf.drawString(42,height-83,'Before you install local AI')
pdf.setFont('MEAIS-Sans',12);pdf.drawString(42,height-110,'Eight decisions to make before choosing a model or machine.')
pdf.drawString(42,height-132,'Use this checklist with your business owner and technical lead.')

items=[
 ('The task','What should the system do? Write down the input, useful output, reviewer and representative examples.'),
 ('Software and model rights','Record the exact software version and model. Check their licences separately for the intended use.'),
 ('Hardware and demand','List memory, storage, GPU if available, concurrent users and an acceptable response time.'),
 ('Information flow','Map inputs, outputs, storage, external APIs, telemetry, updates and backup locations.'),
 ('Access and administration','Name approved users and administrators. Decide who can change settings, tools and model endpoints.'),
 ('Acceptance checks','Test representative work, resource use, restart behaviour and important failure cases.'),
 ('Backup and recovery','Agree what needs backing up, who owns it and how a restoration will be checked.'),
 ('Cost and ongoing owner','Include hosting or hardware, support and review effort. Name the update and escalation owner.')
]
col_width=(width-100)/2
for index,(heading,body) in enumerate(items):
 col=index%2;row=index//2;x=42+col*(col_width+16);y=height-200-row*116
 pdf.setStrokeColor(HexColor('#dbe4e9'));pdf.setLineWidth(1);pdf.line(x,y-92,x+col_width,y-92)
 pdf.setStrokeColor(HexColor('#1a8069'));pdf.rect(x,y-2,10,10,fill=0,stroke=1)
 pdf.setFillColor(HexColor('#102d43'));pdf.setFont('MEAIS-Bold',12);pdf.drawString(x+17,y,heading)
 pdf.setFont('MEAIS-Sans',11);pdf.setFillColor(HexColor('#385164'))
 for line_index,line in enumerate(wrap(body,width=40)):
  pdf.drawString(x,y-25-line_index*15,line)

pdf.setFillColor(HexColor('#edf8f5'));pdf.roundRect(42,65,width-84,83,10,fill=1,stroke=0)
pdf.setFillColor(HexColor('#102d43'));pdf.setFont('MEAIS-Bold',14);pdf.drawString(57,123,'Want help turning the checklist into a working setup?')
pdf.setFont('MEAIS-Sans',11);pdf.drawString(57,101,'Tell us the AI tool, available environment and task you need it to perform.')
pdf.setFont('MEAIS-Bold',11);pdf.drawString(57,80,'salah@meais.co.uk  |  www.meais.co.uk')
pdf.linkURL('https://www.meais.co.uk/services/open-source-ai-setup-support/',(42,65,width-42,148),relative=0)
pdf.setFillColor(HexColor('#506675'));pdf.setFont('MEAIS-Sans',9);pdf.drawString(42,35,'A planning aid. Deployment choices and support responsibilities depend on the agreed scope.')
pdf.save()
print(OUT)
