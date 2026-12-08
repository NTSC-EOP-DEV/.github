"""抓取 NTSC 英文官网 About Us 栏目的实景图片，供宣传册排版使用。

运行方式：python 20261208-NTSC-Brochure-fetch-assets.py
输出目录：20261208-NTSC-Brochure-assets/，并生成 00-contact-sheet.jpg 作为选图预览。
依赖库：requests、beautifulsoup4、pillow
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
from PIL import Image,ImageOps,ImageDraw

folder=Path(__file__).parent/'20261208-NTSC-Brochure-assets'
folder.mkdir(exist_ok=True)
base='http://english.ntsc.cas.cn/aboutus/'
items=[]
for sec in ['multimedia','administration','directors']:
    url=base+sec+'/'
    html=BeautifulSoup(requests.get(url,timeout=20).content,'html.parser')
    for n,i in enumerate(html.select('img[src^="./"]')):
        items.append((sec+str(n),urljoin(url,i['src'])))
def get(item):
    key,url=item
    r=requests.get(url,timeout=45)
    r.raise_for_status()
    path=folder/(key+Path(url).suffix)
    path.write_bytes(r.content)
    with Image.open(path) as im:
        return key,im.size,ImageOps.contain(im.convert('RGB'),(190,110))
sheet=Image.new('RGB',(800,((len(items)+3)//4)*138),'white')
d=ImageDraw.Draw(sheet)
with ThreadPoolExecutor(8) as ex:
    for j,(name,size,thumb) in enumerate(ex.map(get,items)):
        x=j%4*200;y=j//4*138
        sheet.paste(thumb,(x,y))
        d.text((x,y+110),f'{name} {size}',fill='black')
sheet.save(folder/'00-contact-sheet.jpg')
