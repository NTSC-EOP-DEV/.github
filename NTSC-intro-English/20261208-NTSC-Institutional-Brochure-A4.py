"""生成《中国科学院国家授时中心》英文宣传册（A4 纵向，10 页）。

运行方式：在本目录下执行 python 20261208-NTSC-Institutional-Brochure-A4.py
依赖资源：
  - 20261208-NTSC-Brochure-assets/   官网 About Us 栏目下载的台站与人物图片
  - 2020姚当-RAA-NTSC-VLBI-UT1.pdf   第 7 页吉林站 13 米望远镜照片的来源论文
依赖库：reportlab、pymupdf、qrcode
"""
from pathlib import Path
from math import sin,cos,pi,atan2,radians
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.utils import ImageReader
import qrcode

HERE=Path(__file__).parent
folder=HERE/'20261208-NTSC-Brochure-assets'
out=HERE/'20261208-NTSC-Institutional-Brochure-A4-VLBI-UT1.pdf'
for name,fn in [('Serif','georgia'),('Sans','segoeui'),('Bold','seguisb')]:
    pm.registerFont(TTFont(name,'C:/Windows/Fonts/'+fn+'.ttf'))
W,H=A4
c=Canvas(str(out),pagesize=A4,pageCompression=1)
c.setTitle('National Time Service Center | Institutional Profile')
c.setSubject('Timekeeping, time dissemination and satellite navigation at NTSC, Chinese Academy of Sciences')
ink='#142F46'; muted='#405668';teal='#006A70';gold='#A56221';rule='#B7CACC';pale='#EDF4F3'
L=45;R=W-L;wid=R-L
base='http://english.ntsc.cas.cn/aboutus/'
def txt(x,y,s,font='Sans',sz=12,col=ink):
    c.setFillColor(HexColor(col));c.setFont(font,sz);c.drawString(x,H-y,s)
def line(x,y,x2,y2,col=rule,th=.65):
    c.setStrokeColor(HexColor(col));c.setLineWidth(th);c.line(x,H-y,x2,H-y2)
def rect(x,y,w,h,col):
    c.setFillColor(HexColor(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def para(x,y,s,w=wid,sz=12.6,lead=19,font='Sans',col=ink):
    for row in simpleSplit(s,font,sz,w):
        txt(x,y,row,font,sz,col);y+=lead
    return y
def label(x,y,s): txt(x,y,s,'Bold',9,teal)
def photo(n,x,y,w,caption):
    path=next(folder.glob('multimedia'+str(n)+'.*'))
    h=w*274/440
    c.drawImage(str(path),x,H-y-h,w,h,mask='auto')
    para(x,y+h+13,caption,w,9.2,12,col=muted)
def header(p,name):
    label(L,43,'NTSC   /   CHINESE ACADEMY OF SCIENCES')
    txt(R-pm.stringWidth(name,'Bold',9),43,name,'Bold',9,teal)
    line(L,54,R,54)
def foot(p,name):
    line(L,786,R,786);txt(L,805,name,'Sans',9,muted)
    txt(R-14,805,f'{p:02}','Bold',10,teal);c.showPage()
def title(k,t):
    label(L,104,k);txt(L,152,t,'Serif',34)
def row(y,k,heading,body):
    line(L,y,R,y);txt(L,y+27,k,'Serif',19,gold);txt(L+94,y+25,heading,'Bold',15)
    para(L+94,y+48,body,wid-94,12,17)
def circle(x,y,r,color,th=1):
    c.setStrokeColor(HexColor(color));c.setLineWidth(th);c.circle(x,H-y,r,stroke=1,fill=0)
def dial(x,y,r):
    circle(x,y,r,rule,.7)
    for a in range(60):
        ang=a*pi/30;rr=r-(13 if a%5==0 else 5)
        line(x+rr*sin(ang),y-rr*cos(ang),x+r*sin(ang),y-r*cos(ang),teal if a%5==0 else rule,1.3 if a%5==0 else .7)
    for a,length in [(51,r*.51),(8,r*.76)]:
        ang=a*pi/30;line(x,y,x+length*sin(ang),y-length*cos(ang),ink,2.3)
    circle(x,y,3,gold,2)
def mid(x,y,s,font='Sans',sz=11,col=ink):
    txt(x-pm.stringWidth(s,font,sz)/2,y,s,font,sz,col)
def oval(x,y,rw,rh,col,th=.9):
    c.setStrokeColor(HexColor(col));c.setLineWidth(th);c.ellipse(x-rw,H-y-rh,x+rw,H-y+rh,stroke=1,fill=0)
def arc_arrow(cx,cy,r,a0,a1,col=teal,th=1.4,steps=48):
    pts=[(cx+r*cos(radians(a0+(a1-a0)*i/steps)),cy+r*sin(radians(a0+(a1-a0)*i/steps))) for i in range(steps+1)]
    c.setStrokeColor(HexColor(col));c.setLineWidth(th)
    p=c.beginPath();p.moveTo(*pts[0])
    for q in pts[1:]:p.lineTo(*q)
    c.drawPath(p)
    (x1,y1),(x2,y2)=pts[-2],pts[-1]
    ang=atan2(y2-y1,x2-x1)
    for d in (2.5,-2.5):c.line(x2,y2,x2+7*cos(ang+d),y2+7*sin(ang+d))
def link(x,y,caption,url):
    txt(x,y,caption,'Bold',11,teal)
    c.linkURL(url,(x,H-y-3,x+pm.stringWidth(caption,'Bold',11),H-y+12),relative=0)

header(1,'INSTITUTIONAL PROFILE')
label(L,111,"XI'AN, CHINA   /   EST. 1966")
txt(L,193,'National Time','Serif',55);txt(L,257,'Service Center','Serif',55)
txt(L,295,'Chinese Academy of Sciences','Sans',20,muted)
line(L,328,R,328)
dial(173,493,110)
photo(18,326,420,219,'Star trails above Luonan Haoping Station.')
label(L,670,'TIME AND FREQUENCY')
para(L,702,"From maintaining China’s national standard time to measuring Earth’s rotation with radio telescopes.",wid,17,24,'Serif')
foot(1,'National Time Service Center')

header(2,'THE MISSION');title('01   /   NATIONAL STANDARD TIME','Keeping Beijing Time')
para(L,202,"Power grids, navigation systems, and research laboratories rely on a common time reference. The National Time Service Center (NTSC) generates, maintains, and disseminates Beijing Time, China’s national standard time.",wid,17,24,'Serif')
for i,(h,b) in enumerate([
    ('Generate','NTSC combines readings from an ensemble of atomic clocks to generate its time scales. Comparing each clock with the ensemble helps researchers identify changes in its rate.'),
    ('Maintain','NTSC maintains its atomic time scale, TA(NTSC), and its local realization of Coordinated Universal Time, UTC(NTSC). It participates in international atomic time comparisons.'),
    ('Disseminate','NTSC distributes timing signals by radio, satellite, and computer network. Users select a service according to their synchronization requirements.')]):
    row(329+i*102,'0'+str(i+1),h,b)
rect(L,666,wid,86,pale);label(L+15,690,'BASED IN SHAANXI')
para(L+15,714,"The center is based in Lintong, Xi'an, with research units at the Xi'an National Aerospace Industry Base and in Pucheng, Weinan.",wid-30,12,17)
foot(2,'National standard time   /   Institutional profile')

header(3,'MILESTONES');title('02   /   HISTORY','From observatory to time service')
para(L,191,'Shortwave and longwave broadcasts brought the observatory’s time and frequency standards to users across China.',wid,15,21,'Serif')
for i,(a,b,d) in enumerate([
    ('1966','Founding of the observatory','The Shaanxi Astronomical Observatory, NTSC’s predecessor, was established.'),
    ('1970','Shortwave time service','The BPM station began broadcasting standard time and frequency signals.'),
    ('1986','Microsecond timing','The BPL longwave station began broadcasting after national acceptance tests. The service improved timing accuracy from milliseconds to microseconds.'),
    ('1988','National recognition','The longwave time service project received first prize in China’s National Scientific and Technological Progress Awards.'),
    ('2001','A new name','In March, the observatory became the National Time Service Center of the Chinese Academy of Sciences.'),
    ('2018','International cooperation','NTSC co-organized the 13th meeting of the International Committee on Global Navigation Satellite Systems.')]):
    row(245+86*i,a,b,d)
foot(3,'History   /   Shaanxi Astronomical Observatory to NTSC')

header(4,'RESEARCH');title('03   /   CLOCKS AND COMPARISONS','How atomic clocks keep time')
para(L,204,'An atomic clock uses the frequency of an atomic transition to stabilize an oscillator. Counting the cycles of that oscillator gives a measure of elapsed time.',wid,16,23,'Serif')
rect(L,302,wid,115,pale)
for i,(a,b) in enumerate([('01   ATOMS','Frequency'),('02   CLOCKS','Elapsed time'),('03   ENSEMBLE','Time scale')]):
    x=L+16+i*168;label(x,340,a);txt(x,378,b,'Serif',19)
    if i<2:line(x+139,322,x+139,396,rule)
row(457,'01','Frequency standards','NTSC develops cesium fountain clocks and strontium optical clocks. These instruments give researchers independent references against which to evaluate a clock’s rate.')
row(555,'02','Satellite clocks','NTSC also develops atomic clocks for satellites. An error in the reported transmission time of a navigation signal causes an error in the range estimated by the receiver.')
row(653,'03','Comparing distant clocks','In common-view time transfer, two laboratories simultaneously observe the same navigation satellite. The difference between their measurements gives the time offset between their clocks after signal delays are accounted for.')
foot(4,'Research   /   Quantum frequency standards and time transfer')

header(5,'PUBLIC SERVICE');title('04   /   DISSEMINATION','Broadcasting standard time')
para(L,199,'NTSC broadcasts standard time and frequency signals through its BPM shortwave and BPL longwave services. Any number of receivers can use the same broadcast without a return link.',wid,16,23,'Serif')
photo(4,L,293,234,'BPM  /  Shortwave time service antenna.')
photo(10,R-234,293,234,'BPL  /  Longwave time service antenna.')
row(505,'Radio','Low-frequency time codes','In addition to the BPM and BPL services, NTSC operates the BPC station in Shangqiu, which continuously broadcasts a low-frequency time code.')
row(602,'Links','High-precision time transfer','To compare distant clocks, NTSC uses two-way satellite time transfer and precise point positioning based on signals from global navigation satellite systems (GNSS).')
para(L,733,'Users of NTSC’s timing services include power grid operators, telecommunications providers, transportation agencies, and surveying teams.',wid,13,18,'Serif',muted)
foot(5,'Dissemination   /   Radio, satellite and network services')

header(6,'NAVIGATION');title('05   /   SPACE AND GROUND','Position depends on time')
para(L,202,'Navigation satellites broadcast timing signals and orbital data. A receiver uses these data to determine where each satellite was at transmission and to estimate its own position and clock offset.',wid,16,23,'Serif')
photo(14,L,318,234,'An antenna of the China Area Positioning System.')
photo(15,R-234,318,234,"Antennas at the Xi'an National Aerospace Industry Base.")
row(529,'CAPS','From timing to positioning','NTSC drew on its expertise in time and frequency to develop the China Area Positioning System (CAPS). This work contributed to China’s BeiDou Navigation Satellite System.')
row(639,'Testing','System performance','NTSC evaluates the timing, signals, and orbit determination performance of satellite navigation systems. Its test platform combines satellite and ground equipment for navigation and timing experiments.')
foot(6,'Navigation   /   Satellite signals and precise orbit determination')

header(7,'RADIO ASTRONOMY');title('06   /   THE NTSC VLBI SYSTEM','Three telescopes, one array')
para(L,196,"NTSC’s geodetic VLBI array comprises three 13 m radio telescopes in Jilin, Kashi, and Sanya. Baselines between stations range from about 3,000 to 4,000 km. The team in Xi’an operates the telescopes remotely and analyzes the data.",wid,15.8,22,'Serif')
from io import BytesIO
import pymupdf
with pymupdf.open(next(HERE.glob('2020*UT1.pdf'))) as paper:
    image=paper[3].get_pixmap(clip=pymupdf.Rect(129.79,454.49,467.21,644.01),matrix=pymupdf.Matrix(8,8))
    antenna=ImageReader(BytesIO(image.tobytes('jpeg',jpg_quality=94)))
    c.drawImage(antenna,L,H-305-wid*2336/4160,wid,wid*2336/4160)
txt(L,607,'The 13 m Cassegrain radio telescope at the Jilin station. Photograph: Yao et al. (2020), Fig. 3.','Sans',10,muted)
line(L,630,R,630)
txt(L,663,'Measuring the delay between stations','Serif',21)
para(L,694,'In very long baseline interferometry (VLBI), stations observe the same quasar, each using a local hydrogen maser as its frequency reference. In Xi’an, researchers correlate pairs of recordings to measure the difference in signal arrival time between stations.',wid,12.6,19)
foot(7,'The NTSC VLBI array   /   Construction completed in 2016')

header(8,'EARTH ROTATION');title('07   /   UNIVERSAL TIME','Measuring Earth Rotation')
para(L,199,'Atomic clocks count seconds with great steadiness. Universal Time (UT1) describes something different: how far Earth has turned. Because that rotation is not perfectly uniform, the angle must be measured rather than simply counted.',wid,16,23,'Serif')
txt(L,300,'Why the rotation still matters','Serif',21)
para(L,332,'Civil timekeeping follows the sky. The change from day to night, and the way positions on the ground are related to directions in space, are set by Earth’s rotation. Universal Time is therefore an important part of time service: it keeps atomic time and the sky in agreement, and it supports astronomy, navigation and geodesy.',wid,12.6,19)
rect(L,452,wid,186,pale)
cl,cr=L+wid*.27,L+wid*.73
dial(cl,516,46)
mid(cl,586,'ATOMIC CLOCK','Bold',9,teal);mid(cl,604,'steady seconds','Sans',11)
circle(cr,516,46,teal,1.1);oval(cr,516,46,15,rule,.9)
line(cr-17,472,cr+17,560,ink,1.2)
arc_arrow(cr,H-516,58,20,160)
mid(cr,586,'EARTH ROTATION','Bold',9,teal);mid(cr,604,'varying angle','Sans',11)
line(W/2,470,W/2,616,rule)
mid(W/2,628,'Atomic clocks count seconds; the sky shows how far Earth has turned.','Sans',10.5,muted)
row(666,'01','A shared reference','NTSC maintains China’s atomic time scales and also measures Earth’s rotation with its radio telescopes. The results feed into the international services that link timekeeping with the rotating Earth.')
foot(8,'Earth rotation   /   Universal Time as part of time service')

header(9,'PEOPLE AND PLACES');title('08   /   THE INSTITUTION','Inside the center')
photo(12,L,193,234,'Lishan Astronomical Observatory.')
photo(19,R-234,193,234,'An exhibition inside the Time Science Museum.')
txt(L,408,'From laboratories to field stations','Serif',22)
para(L,438,'NTSC’s research divisions develop atomic clocks and study timekeeping, time transfer, precise orbit determination, and navigation. Field sites include Lishan Observatory, Luonan Haoping Station, and time service stations in Dunhuang, Korla, and Naqu.',wid)
line(L,536,R,536)
c.drawImage(str(folder/'directors0.png'),L,H-562-112,77,112,mask='auto')
label(L+97,579,'DIRECTOR   /   ZHANG SHOUGANG')
para(L+97,611,'Professor Zhang invites research institutes, universities, and industry partners to collaborate with NTSC. He also welcomes early-career scientists interested in time and frequency research.',wid-97,14,21,'Serif')
para(L,729,'Shared facilities include a library, an archive and a public technical service center.',wid,12.5,18,col=muted)
foot(9,'People and places   /   Organization and scientific exchange')

header(10,'CONTACT');title('09   /   CONTACT US','Get in touch')
para(L,201,"For research collaboration, student recruitment, or information about NTSC's time and frequency services, please contact us at the address below.",wid,16,23,'Serif')
line(L,300,R,300)
txt(L,342,'National Time Service Center (NTSC), Chinese Academy of Sciences','Bold',15)
txt(L,374,'P.O. Box 18, Lintong, Xi’an 710600, Shaanxi, China','Serif',18,teal)
line(L,414,R,414)
# Contact details in two columns
cL=L+10; cR=L+300
rect(cL-10,456,256,160,pale); rect(cR-10,456,256,160,pale)
label(cL,478,'DIRECTORY')
txt(cL,510,'Tel:','Bold',13,teal);txt(cL+40,510,'+86-29-83890423','Sans',13)
txt(cL,546,'Fax:','Bold',13,teal);txt(cL+40,546,'+86-29-83890326','Sans',13)
txt(cL,582,'E-mail:','Bold',13,teal);txt(cL+66,582,'gjhz@ntsc.ac.cn','Sans',13,teal)
c.linkURL('mailto:gjhz@ntsc.ac.cn',(cL+66,H-584,cL+66+pm.stringWidth('gjhz@ntsc.ac.cn','Sans',13),H-570),relative=0)
label(cR,478,'ONLINE')
txt(cR,510,'Website:','Bold',13,teal);txt(cR+82,510,'www.ntsc.ac.cn','Sans',13,teal)
c.linkURL('http://www.ntsc.cas.cn/',(cR+82,H-512,cR+82+pm.stringWidth('www.ntsc.ac.cn','Sans',13),H-499),relative=0)
txt(cR,546,'English:','Bold',13,teal);txt(cR+82,546,'english.ntsc.cas.cn','Sans',13,teal)
c.linkURL('http://english.ntsc.cas.cn/',(cR+82,H-548,cR+82+pm.stringWidth('english.ntsc.cas.cn','Sans',13),H-535),relative=0)
# QR code to English website
c.drawImage(ImageReader(qrcode.make('http://english.ntsc.cas.cn/aboutus/').convert('RGB')),cR+130,H-606-100,100,100,mask='auto')
txt(cR+118,718,'Scan to visit','Sans',10,muted)
txt(cR+118,734,'NTSC English site','Sans',10,muted)
foot(10,'Contact   /   December 2026')
c.save()
print(out)
