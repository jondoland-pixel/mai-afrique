import segno, io, os, sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image

# Dossier des polices Poppins : variable d'environnement MAI_FONTS, sinon chemin Linux par défaut
F=os.environ.get('MAI_FONTS','/usr/share/fonts/truetype/google-fonts/')
SUF=os.environ.get('MAI_FONTS_SUFFIX','')
for n in ['Regular','Medium','Bold','Light']:
    pdfmetrics.registerFont(TTFont('P-'+n,os.path.join(F,f'Poppins-{n}{SUF}.ttf')))

URL=sys.argv[1] if len(sys.argv)>1 else 'https://jondoland-pixel.github.io/mai-afrique/'
VERT=HexColor('#1D3A14'); VERT2=HexColor('#1F8A3C'); BRUN=HexColor('#3A2B2B'); CREME=HexColor('#F7F3E8'); OR=HexColor('#C9A227')
B=3*mm; W=85*mm+2*B; H=55*mm+2*B

# logo -> png transparent
lg=Image.open('../assets/logo-mai-afrique.webp').convert('RGBA')
lg.save('logo_tmp.png')  # transparence conservée

# QR
q=segno.make(URL,error='m')
buf=io.BytesIO(); q.save(buf,kind='png',scale=12,border=0,dark='#1D3A14',light='#FFFFFF'); buf.seek(0)
qr=ImageReader(buf)

c=canvas.Canvas('carte-de-visite-mai-afrique.pdf',pagesize=(W,H))
c.setTitle('Carte de visite Maï Afrique'); c.setAuthor('Maï Afrique')

# ---------- RECTO ----------
c.setFillColor(CREME); c.rect(0,0,W,H,stroke=0,fill=1)
# bande verte gauche (fond perdu inclus)
c.setFillColor(VERT); c.rect(0,0,B+3*mm,H,stroke=0,fill=1)
c.setFillColor(VERT2); c.rect(B+3*mm,0,1.2*mm,H,stroke=0,fill=1)
# logo
ls=30*mm
c.drawImage('logo_tmp.png',B+6.5*mm,B+(55*mm-ls)/2,ls,ls,mask='auto')
# texte
x=B+40*mm
c.setFillColor(VERT); c.setFont('P-Bold',13); c.drawString(x,H-B-12*mm,'Mayi Bathily')
c.setFillColor(VERT2); c.setFont('P-Medium',8); c.drawString(x,H-B-16.5*mm,'Fondatrice')
c.setStrokeColor(OR); c.setLineWidth(.6); c.line(x,H-B-19.5*mm,x+10*mm,H-B-19.5*mm)
c.setFillColor(BRUN); c.setFont('P-Light',6.2)
c.drawString(x,H-B-24*mm,'Tisanes, thés et gourmandises')
c.drawString(x,H-B-27*mm,'du terroir malien')
c.setFont('P-Regular',7)
c.drawString(x,B+13.5*mm,'+223 76 61 23 54')
c.drawString(x,B+9.5*mm,'mayiafrique.contact@gmail.com')
c.drawString(x,B+5.5*mm,'Bamako, Mali')
c.showPage()

# ---------- VERSO ----------
c.setFillColor(VERT); c.rect(0,0,W,H,stroke=0,fill=1)
c.setFillColor(VERT2); c.rect(0,0,W,1.6*mm+B,stroke=0,fill=1)
c.setFillColor(CREME); c.setFont('P-Bold',11.5); c.drawString(B+6*mm,H-B-11*mm,'Maï Afrique')
c.setFillColor(OR); c.setFont('P-Medium',6.6); c.drawString(B+6*mm,H-B-15.5*mm,'Agriculture durable au cœur de l’Afrique')
c.setStrokeColor(OR); c.setLineWidth(.6); c.line(B+6*mm,H-B-18.5*mm,B+16*mm,H-B-18.5*mm)
c.setFillColor(CREME); c.setFont('P-Light',7)
y=H-B-24.5*mm
for t in ['Tisanes et thés','Confitures','Poudres, sirops et coffrets']:
    c.drawString(B+6*mm,y,'•  '+t); y-=4.6*mm
# QR dans carré blanc
qs=20*mm; px=W-B-9*mm-qs-2*mm; py=B+10*mm
c.setFillColor(white); c.roundRect(px,py,qs+4*mm,qs+4*mm,1.2*mm,stroke=0,fill=1)
c.drawImage(qr,px+2*mm,py+2*mm,qs,qs)
c.setFillColor(CREME); c.setFont('P-Regular',5)
c.drawCentredString(px+2*mm+qs/2,py-3*mm,'Scannez pour découvrir la gamme')
c.showPage(); c.save()
print('ok',URL)
