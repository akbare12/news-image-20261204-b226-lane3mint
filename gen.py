from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W,H=1800,1350
BG=(207,238,224); DARK=(7,59,42); MINT=(11,93,67); TEAL=(13,148,136)
CREAM=(255,251,235); WHITE=(255,255,255); INK=(18,32,28); RED=(190,35,45)
ORANGE=(234,120,30); GOLD=(245,197,66); NAVY=(16,42,67); GREY=(90,105,100)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
def B(s): return F("DejaVuSans-Bold.ttf",s)
def R(s): return F("DejaVuSans.ttf",s)
def C(s): return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf",s)
def CR(s): return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf",s)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
def rr(box,fill,outline=None,width=2,r=14):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill=INK,anchor=None):
    d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def para(x,y,s,font,maxw,lh,fill=INK,maxlines=9):
    lines=wrap(s,font,maxw)[:maxlines]
    for i,ln in enumerate(lines): text(x,y+i*lh,ln,font,fill)
    return y+len(lines)*lh
def badge(x,y,s,fill):
    f=B(15); w=d.textlength(s,font=f)+18
    rr((x,y,x+w,y+24),fill,r=6); text(x+9,y+3,s,f,WHITE); return x+w
# masthead mint, date large left, DATECHECK top right
d.rectangle((0,0,W,140),fill=MINT)
d.rectangle((0,132,W,140),fill=GOLD)
text(24,10,"FRIDAY",B(30),GOLD)
text(22,42,"4 DEC 2026",B(58),WHITE)
text(24,106,"41 stories · two sources each",CR(19),CREAM)
text(760,16,"THE MINT BRIEFING",B(60),WHITE,anchor="ma")
text(760,88,"World front page — Friday developments only",CR(24),CREAM,anchor="ma")
rr((1146,12,1784,126),CREAM,RED,3,10)
text(1162,18,"DATE CHECK — NOT FRI 4 DEC",B(21),RED)
para(1162,46,"Thu 3 Dec: Gonzalez return · Carney 2030 miss · Kyiv mall attack, 4 dead · 1-tanker Hormuz claim · Houthi debris, 4 hurt · 22,500 Gaza tents announced. Wed 2 Dec: Gaza child drowned · Thaksin released.",CR(18),606,21,INK,4)
# left lead stack
rr((18,152,502,326),WHITE,DARK,2,12)
badge(34,164,"1 · INDONESIA · PAPUA",RED); badge(300,164,"OFFICIAL",NAVY)
text(34,194,"64 DEAD IN PAPUA–",B(34),INK); text(34,232,"KENDARI EVENTS",B(34),INK)
para(34,272,"Police Friday: 62 dead Papua + 2 Kendari, 69 injured, 11,111 displaced; Wamena 39. Riots mainly 1–2 Dec. Reuters · AP",CR(19),452,22)
rr((18,336,502,502),CREAM,DARK,2,12)
badge(34,348,"2 · RUSSIA · SAROV",NAVY); badge(290,348,"OFFICIAL",TEAL)
text(34,378,"5 DEAD AT NUCLEAR-",B(32),INK); text(34,414,"WEAPONS CENTRE",B(32),INK)
para(34,450,"Thu night 3 Dec, disclosed Fri. Powder charge self-detonated, conventional unit; radiation normal. Reuters · AP",CR(19),452,22)
# hero centre-right: Hormuz scene
rr((516,152,1782,502),WHITE,DARK,3,12)
# sea scene
d.rounded_rectangle((530,166,1160,488),radius=10,fill=(125,205,220))
d.rectangle((530,166,1160,250),fill=(255,214,150))
d.ellipse((1040,182,1115,257),fill=GOLD,outline=ORANGE,width=3)
for i in range(7):
    y=400+i*13
    for x in range(545,1140,72):
        d.arc((x,y,x+52,y+18),0,180,fill=(20,110,150),width=3)
def tanker(cx,cy,scale,flame=True):
    d.polygon([(cx-105*scale,cy),(cx+105*scale,cy),(cx+78*scale,cy+30*scale),(cx-78*scale,cy+30*scale)],fill=(45,55,70))
    d.rectangle((cx-70*scale,cy-26*scale,cx+55*scale,cy),fill=(190,60,50))
    d.rectangle((cx+58*scale,cy-48*scale,cx+88*scale,cy),fill=WHITE,outline=INK)
    d.line((cx-20*scale,cy-26*scale,cx-20*scale,cy-72*scale),fill=INK,width=4)
    if flame:
        for dx,hh in [(-45,78),(-10,105),(28,84)]:
            d.polygon([(cx+(dx-17)*scale,cy-24*scale),(cx+dx*scale,cy-(24+hh)*scale),(cx+(dx+17)*scale,cy-24*scale)],fill=ORANGE)
            d.polygon([(cx+(dx-8)*scale,cy-24*scale),(cx+dx*scale,cy-(24+hh*0.62)*scale),(cx+(dx+8)*scale,cy-24*scale)],fill=GOLD)
tanker(700,372,1.0); tanker(935,330,0.82); tanker(1085,412,0.68)
for (x,y) in [(590,455),(820,462),(1015,468)]:
    d.ellipse((x-17,y-17,x+17,y+17),fill=(30,30,35))
    for a in range(0,360,45):
        import math
        d.line((x,y,x+26*math.cos(math.radians(a)),y+26*math.sin(math.radians(a))),fill=(30,30,35),width=4)
text(548,176,"STRAIT OF HORMUZ",B(25),NAVY)
rr((544,448,900,480),CREAM,r=6); text(556,453,"2 north of Khasab · 1 near Musandam",B(19),NAVY)
badge(1180,166,"5 · IRAN · HORMUZ",RED); badge(1435,166,"CLAIM",ORANGE)
para(1180,198,"IRGC: 3 TANKERS HIT MINES, BURNED",B(42),582,46,INK,3)
para(1180,342,"Iran's IRGC claimed Friday three tankers struck mines overnight in the Strait of Hormuz and caught fire.",CR(23),582,27,INK,3)
rr((1180,428,1766,488), (255,232,220),RED,2,8)
para(1194,436,"UNVERIFIED — no ship names or casualties given. Distinct from 1 Dec and 3 Dec claims. AP · Arab News",B(18),558,22,RED,3)
# number strip middle
d.rectangle((0,514,W,576),fill=NAVY)
stats=[("64","Papua+Kendari dead"),("5","Sarov staff dead"),("-6,000","US Nov payroll"),("6.00%","India repo rate"),("~$51,100","Bitcoin Fri"),("~$50bn","OpenAI revenue")]
for i,(n,l) in enumerate(stats):
    x=28+i*298
    text(x,520,n,B(34),GOLD); text(x,556,l,CR(17),WHITE)
    if i: d.line((x-16,524,x-16,566),fill=TEAL,width=2)
# 13 cards middle
cards=[
(1,"PAPUA","64 dead in Papua–Kendari events","62 Papua + 2 Kendari, 69 injured, 11,111 displaced; Wamena 39. Riots mainly 1–2 Dec.","Reuters·AP","OFFICIAL",RED),
(2,"SAROV, RUSSIA","5 dead at nuclear-weapons centre","Thu night, disclosed Fri. Powder charge self-detonated; conventional unit, radiation normal.","Reuters·AP","OFFICIAL",NAVY),
(3,"UKRAINE WAR","Kyiv hits Sverdlov explosives plant","Dzerzhinsk struck overnight into Fri; Arsenal No.53 GRAU targeted; 2 sites damaged — governor.","Reuters·Ukr GS","REPORTED",ORANGE),
(4,"GAZA AID","Displacement sites 'disaster zones'","Winter committee Fri urged move to higher ground. 22,500 tents figure was announced Thu.","Anadolu·ANTARA","REPORTED",TEAL),
(5,"HORMUZ","IRGC: 3 tankers hit mines, burned","Claimed Fri: 2 north of Khasab, 1 near Musandam. No names/casualties; unverified.","AP·Arab News","CLAIM",RED),
(6,"RUSSIA–UK/FRANCE","Transcript row escalates Friday","UK envoy Nigel Casey called Burnham–Macron transcript fake; Paris summoned Russian official.","Reuters·AP","CONFIRMED",NAVY),
(7,"US JOBS","November payroll falls 6,000","Forecast was +90,000. Jobless 4.1% to 4.0% as labour force shrank; Oct revised +144,000.","Reuters·BLS","OFFICIAL",TEAL),
(8,"INDIA RATES","RBI hikes repo rate to 6.00%","Up 50bp from 5.50% Fri, MPC 5–1. Oct inflation 6.09%, above 6% cap; tightening stance.","RBI·Reuters","OFFICIAL",ORANGE),
(9,"BITCOIN","BTC tests $50,000, near $51,100","Friday snapshot, lowest since Aug 2024 — CoinDesk. US spot ETFs lost $715.6m Thu.","CoinDesk·Reuters","TODAY",GOLD),
(10,"OPENAI","Revenue ~$50bn, flat two months","WSJ Fri: annualised to end-Nov, ~20% below Q4 internal target. Nvidia about -4% early.","WSJ·Investopedia","REPORTED",NAVY),
(11,"SEOUL COURT","Yoon sentence cut 30 to 23 years","Appeals court Fri, drone-to-North case. Kim Yong-hyun 23y; Yeo In-hyung 10y.","Reuters·Yonhap","CONFIRMED",TEAL),
(12,"N. KOREA SUB","Nuclear sub exterior nearing finish","Seoul intel disclosed Fri: said 8,700t, final construction stage; reactor status unclear.","Reuters·Yonhap","REPORTED",NAVY),
(13,"SAUDI DEFENCE","Houthi cruise missile intercepted","Toward Riyadh region Fri, 2nd straight night. Debris injuring 4 was Thursday.","Al Jazeera·SPA","REPORTED",RED),
]
def mini(x,y,w,idx,col):
    d.rounded_rectangle((x,y,x+w,y+30),radius=7,fill=col)
    # simple scene marks, different per card
    cx=x+w-42; cy=y+15
    if idx%4==0:
        d.polygon([(cx-24,cy+10),(cx-4,cy-11),(cx+10,cy+2),(cx+20,cy-8),(cx+28,cy+10)],fill=WHITE)
    elif idx%4==1:
        d.ellipse((cx-11,cy-11,cx+11,cy+11),outline=WHITE,width=3); d.ellipse((cx-3,cy-3,cx+3,cy+3),fill=GOLD)
        d.line((cx-24,cy,cx+24,cy),fill=WHITE,width=2)
    elif idx%4==2:
        for i,hh in enumerate([8,15,22]): d.rectangle((cx-22+i*16,cy+11-hh,cx-10+i*16,cy+11),fill=WHITE)
    else:
        d.polygon([(cx-26,cy+9),(cx+26,cy+9),(cx+15,cy-4),(cx-15,cy-4)],fill=WHITE)
        d.rectangle((cx-4,cy-14,cx+8,cy-4),fill=GOLD)
rows=[cards[0:4],cards[4:9],cards[9:13]]
y=586
for row in rows:
    n=len(row); gap=8; cw=(W-36-gap*(n-1))//n
    for i,(num,kick,head,body,src,status,col) in enumerate(row):
        x=18+i*(cw+gap)
        rr((x,y,x+cw,y+134),WHITE,DARK,1,9)
        mini(x+5,y+5,cw-10,num,col)
        text(x+13,y+9,f"{num} · {kick}",B(16),WHITE)
        para(x+11,y+40,head,C(21),cw-22,23,INK,2)
        para(x+11,y+74,body,CR(16),cw-22,18,(45,60,55),2)
        text(x+11,y+114,f"{src} · {status}",B(12),col if col!=GOLD else ORANGE)
    y+=142
# map left bottom, pinned
rr((18,1014,542,1292), (225,243,255),NAVY,2,10)
text(32,1022,"PINNED MAP — WHERE IT HAPPENED",B(19),NAVY)
# schematic continents
for poly in [[(45,1090),(150,1055),(205,1095),(175,1165),(110,1185),(60,1145)],
             [(150,1190),(205,1180),(225,1245),(185,1280),(155,1240)],
             [(270,1065),(360,1048),(430,1080),(405,1145),(320,1155),(275,1115)],
             [(300,1160),(365,1155),(390,1235),(335,1275),(305,1220)],
             [(430,1150),(505,1140),(525,1205),(465,1235),(435,1195)]]:
    d.polygon(poly,fill=(150,205,160),outline=MINT)
pins=[(455,1198,"1 Papua"),(365,1072,"2 Sarov"),(330,1128,"5 Hormuz"),(312,1102,"4 Gaza"),(448,1105,"11 Seoul"),(292,1088,"6 Paris"),(120,1105,"7 USA"),(398,1152,"8 India"),(330,1185,"13 Riyadh")]
for x,yy,lab in pins:
    d.ellipse((x-7,yy-7,x+7,yy+7),fill=RED,outline=WHITE,width=2)
    text(x+9,yy-8,lab,B(13),NAVY)
text(32,1262,"Pins = 13 lead stories · schematic, not to scale",CR(15),GREY)
# ALSO 14-41 right bottom, two columns
rr((556,1014,1782,1292),WHITE,DARK,2,10)
text(570,1020,"ALSO FRIDAY — 14 TO 41",B(22),MINT)
also=[
"14 OECD lifts world growth 3.2% in 2026, 3.3% 2027–28 — OECD·Reuters",
"15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5y — Reuters·MLex",
"16 Mercosur leaders in Montevideo amid Milei–Lula tension — Reuters·CNA",
"17 Abby Choi ex-husband + 2 ex-in-laws guilty, life jail, Hong Kong — AP·BBC",
"18 Ethiopia amended constitution effective 8 Dec; passed Thu — Abay/Fana·EBC",
"19 France–UK lead Paris 'shadow fleet' talks, ~40 states — Reuters·Le Monde",
"20 Estonia: would close Baltic to Russia if it attacks EU/NATO — Spiegel·DW",
"21 Kyiv day of mourning; at times 700MW of 1,600MW needed — Reuters·SRN",
"22 4 Syrian officers' bodies reach Damascus; died Thu in Saudi — SANA·MEE",
"23 Trump: no Putin expected at Florida G20 14–15 Dec — AP·NY Post",
"24 Bolton sentencing Fri 09:30 EST; prosecutors seek 5y, $2.25m — Reuters·AP",
"25 Japan weighs ¥70tn/$439bn 5y defence budget vs ¥43tn plan — Reuters",
"26 France to back EU Tesla assisted-driving authorisation, vote 15 Dec — Reuters",
"27 Six EU public banks plan at least EUR500m defence funds, possible 2027 — Reuters",
"28 Tesla assisted-driving upgrade starts for some China models — Reuters",
"29 Kioxia files draft US listing; buyback up to 25%, ¥2.2tn — Reuters",
"30 AirAsia carbon surcharge RM2–RM15 intl from 15 Jan — Reuters·AFP",
"31 Sensex +429.57 (0.52%) to 83,796.94; Nifty 25,698.90 — Hindu BL",
"32 STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 gains — Reuters",
"33 Brent ~$93, gold ~$3,735/oz Friday snapshot — Moneycontrol·Hindu BL",
"34 Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254 — BBC·F1i",
"35 Real Madrid extend captain Valverde to 30 Jun 2031 — Real Madrid·Reuters",
"36 Andhra 204/5 beat Punjab 203/8, first Syed Mushtaq Ali final — IANS",
"37 KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters",
"38 Amarinder Singh quits BJP, returns to Congress after 5y — Hindu BL",
"39 Esther Wanja Muthoni back in Kenya with baby; sentence quashed — People Daily",
"40 M5.3 quake 12:47 UTC, 113km NW Lata, Solomon Is, 10km deep — USGS",
"41 Baroda 167/3 beat Vidarbha 162 by 7 wkts; final vs Andhra Sun — Hollywoodbets",
]
for i,s in enumerate(also):
    col=i//14; rowi=i%14; x=570+col*612; yy=1052+rowi*17
    # shrink to fit column
    f=CR(15)
    while d.textlength(s,font=f)>598 and f.size>11: f=CR(f.size-1)
    text(x,yy,s,f,INK)
# ticker bottom
d.rectangle((0,1302,W,H),fill=RED)
text(22,1314,"TICKER +++ BTC ~$51,100 Fri +++ Brent ~$93 +++ Gold ~$3,735 +++ Sensex 83,796.94 +++ STOXX 654.91 +++ RBI 6.00%",B(23),WHITE)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size)
