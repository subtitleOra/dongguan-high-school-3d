import urllib.request as ur,re,concurrent.futures as ft,io
from PIL import Image,ImageDraw
from html.parser import HTMLParser
urls=['https://pub.timedg.com/a/2024-06/10/AP6666b61ce4b0281f4f86e4d1.html','https://pub.timedg.com/a/2024-05/13/AP6641c738e4b07716e76cc6a4.html','https://www.sohu.com/a/466282222_177239','https://www.sohu.com/a/502525204_121123813','https://pc.nfnews.com/41/5341026.html']
def read(u):return ur.urlopen(ur.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=7).read()
class Page(HTMLParser):
 def handle_starttag(self,tag,a):
  if tag=='img':
   d=dict(a);src=d.get('data-src') or d.get('src') or d.get('data-original') or ''
   if src and not src.startswith('data:') and not any(t in src for t in ['logo','qrcode','svg','icon','avatar']):self.src.append(ur.urljoin(self.url,src))
def readPage(u):
 try:
  a=Page();a.url=u;a.src=[];a.feed(read(u).decode('utf8','ignore'));print(u,len(a.src));return list(dict.fromkeys(a.src))[:22]
 except Exception as ex:print(ex);return []
def readpic(pair):
 k,u=pair
 try:
  im=Image.open(io.BytesIO(read(u)));w,h=im.size
  if w<390 or h<210:return
  im.thumbnail((218,137));return k,im
 except:pass
with ft.ThreadPoolExecutor(7) as t:
 pages=list(t.map(readPage,urls));todo=[('%d-%d'%(i,j),url)for i,page in enumerate(pages)for j,url in enumerate(page)];open('urls.txt','w').write('\n'.join(k+' '+u for k,u in todo));imgs=list(filter(None,t.map(readpic,todo)))
 if imgs:
  out=Image.new('RGB',(1100,155*((len(imgs)+4)//5)))
  for i,(k,im) in enumerate(imgs):
   x,y=i%5*220,i//5*155;out.paste(im,(x,y));ImageDraw.Draw(out).text((x,y+137),k)
  out.save('public.jpg',quality=90)
