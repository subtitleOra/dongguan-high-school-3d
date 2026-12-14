from pathlib import Path
import cv2,numpy as np
im=cv2.imread('entrySource.jpg')
def project(xy):
 src=np.float32([[0,0],[1,0],[1,1],[0,1]])
 dst=(np.float32(xy)/2+[320,405])*2.4
 a,b=np.meshgrid(np.linspace(0,1,326),np.linspace(0,1,50))
 uv=cv2.perspectiveTransform(np.float32(np.stack((a,b),-1)),cv2.getPerspectiveTransform(src,dst.astype('f')))
 gray=cv2.remap(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),uv,None,cv2.INTER_CUBIC)
 return np.dstack((uv[:,:,0]/3840,1-uv[:,:,1]/2160,np.clip((gray.astype('f')-156)/50,0,1)))
np.savez('relief.npz',wall=project([[152,331],[684,423],[684,502],[151,405]]),top=project([[389,94],[678,131],[559,187],[254,147]]),left=project([[93,333],[142,310],[145,415],[97,406]]),right=project([[691,418],[739,432],[742,532],[693,524]]))
p=Path('hall.py');a=p.read_text('utf-8-sig');a=a[:a.index("B(-1.96,0")]+"""B(-.21,0,.03,53.47,67.54,3.692,'暖釉')
B(-.21,0,3.704,53.47,67.57,.098,'芝麻灰')
B(-30.21,0,.01,6.65,49,.0+3.79,'暖釉')
for i in range(51):
 for j in range(57):
  x=(i-25)*1.178-3.45;y=(j-28)*1.184
  if x<-26.7 and abs(y)>24:continue
  B(x,y,3.778,1.172,1.178,.042,random.choice(['外廊米砖','外廊米砖','外廊米砖','外廊米砖','香槟釉']))
"""+a[a.index('# arched'):]
a=a[:a.index(' stairs(g,-33.56')]+"""
 for j in range(2):
  start=24.11+5.246*j
  for i in range(12):
   z=3.82-((j*12)+i+1)*3.661/24
   y=k*(start+(i+.5)*.355)
   B(-30.76,y,.085,5.83,.357,z-.08,'香槟釉')
   B(-30.76,y,z-.071,5.62,.355,.074,'外廊米砖')
   B(-30.76,y+.156*k,z-.005,5.61,.034,.013,'灰银边')
   for x in [-33.56,-27.98]:B(x,y,.08,.243,.363,z+.565,'暖釉')
  for x in [-33.49,-31.68,-29.85,-28.038]:
   path=[(x,k*(start+i*.355),3.82-(j*12+i)*3.661/24) for i in range(13)]
   for xx,yy,zz in path[::3]:g.cyl(xx,yy,zz-.182,.026,1.16,'镜面钢',9)
   for h in [.59,.968]:chain(g,[(xx,yy,zz+h)for xx,yy,zz in path],.032,'镜面钢')
 B(-30.76,k*28.86,.092,5.84,1.052,1.92,'外廊米砖')
 B(-27.412,k*29.05,.09,.64,10.03,4.63,'暖釉')
 B(-34.166,k*24.241,.085,.87,19.54,.133,'草深')
 for j in range(61):
  x=-34.32+rnd(-.26,.31);y=k*rnd(15.3,33.71);g.cyl(x,y,.196,.21,rnd(.213,.547),'叶2' if j%3 else '叶3',7)
 for j in range(19):
  y=k*(14.3+j*.53);B(-33.582,y,3.82,.059,.072,1.06,'铁')
 for h in [4.05,4.78]:B(-33.582,19*k,h,.074,9.577,.072,'铁')
"""+a[a.index("B(-34.799,"):]
a=a[:a.index('B(-32.27,')]+"""B(-33.921,0,.08,1.15,26.6,3.74,'香槟釉')
B(-34.812,0,.12,.594,26.42,.39,'石柱')
B(-34.821,0,.51,.569,26.407,.049,'草深')
for k in [-1,1]:
 B(-34.21,k*13.96,.09,1.61,1.53,4.461,'米灰花岗岩')
 for j in range(3):B(-34.21,k*13.96,4.55+j*.106,1.71-.184*j,1.715-.184*j,.11,'米灰花岗岩')
 for j in range(7):g.cyl(-34.21,k*13.96,4.86+.081*j,.393+.071*j,.08,'灰砖',24)
for j in range(2):
 for k in range(16):B(-34.55,-12.58+k*1.674,.64+1.549*j,.054,1.671,1.546,'米灰花岗岩')
for j in range(16):
 B(-34.417,-12.36+j*1.649,3.81,.036,.032,.579,'镜面钢')
for j in [.16,.48]:B(-34.419,0,3.82+j,.052,26.72,.042,'镜面钢')
"""+a[a.index("for j in range(3):\n x=-32.78"):]
a=a.replace('x=-32.78;y=10.235+1.94*j','x=-34.28;y=-18.76-1.94*j').replace('1.40*t','1.40*t').replace('a=1.40*t','a=1.40*t').replace('28.67*sin(a)','28.67*sin(a)-1.76*t**19').replace('Y=6.6+34.44*cos(a)','Y=6.6+34.44*cos(a)-1.371*t**16').replace('171','171').replace('t=1.40','t=1.40')
p.write_text(a,'utf-8-sig')
p=Path('bridge.py');a=p.read_text('utf-8-sig')
a=a[:a.index("cut('篮球场")]+"""def generate():
 exec('def basket('+Path('../v3/gym.py').read_text('utf-8-sig').split('def basket(')[1].split('g=G()')[0],globals())
 exec('def rect('+src('sport').split('def rect(')[1].split('g=G();B=g.box')[0],globals())
 def hoop(g,x,y,z,s):
  if abs(x-73.4)<.01 and y>-20:return
  basket(g,x,y,z,s,False)
 globals()['hoop']=hoop
 code=src('sport').split("g.put('六道环形跑道 · 八道直道与足球场',sc)")[1].split("g.put('篮球场 · 半场")[0]
 code=code.replace('g.box(91,-40.35,.06,55.4,60,.07','g.box(91,-42,.06,55.4,64,.07').replace('for y in [-54.4,-25.6]:court(g,x,y,.144)','for y in [-59.4,-31.84]:court(g,x,y,.144)')
 exec(code,globals())
 D.objects['篮球场 · 半场 · 排球与网球'].data=g.mesh('天桥南梯外 · 球场退距')
generate()
"""+a[a.index("o=D.objects.get('乔木"):]
p.write_text(a,'utf-8-sig')

