exec('def rect('+src('sport').split('def rect(')[1].split('g=G();B=g.box')[0])
# retain north infield and straights, move turf edge inside south curve
code=src('sport').split('g=G();B=g.box')[1].split('for i in range(12):B(0,-88')[0]
g=G();B=g.box
exec(code)
for i in range(12):
 for j in range(5):
  y=-88-i*5.35-j*1.07
  def width(y):return min(35.47,sqrt(36.48**2-max(0,-136.5-y)**2))
  r=width(y);r2=width(y-1.07)
  g.quad((-r,y,.18),(-r2,y-1.07,.18),(r2,y-1.07,.18),(r,y,.18),'绿茵' if i%2 else '操场草色')
tail=src('sport').split('rect(g,0,-119')[1].split("g.put('六道环形跑道")[0]
exec('rect(g,0,-119'+tail)
B(40.204,-152.68,.119,7.67,32.36,.032,'跑道')
for i in range(7):B(36.6+1.22*i,-152.47,.155,.078,31.94,.009,'线')
for y in [-150.54,-160.64,-168.39]:B(40.26,y,.171,7.39,.104,.009,'线')
for i in range(6):
 x=37.21+1.22*i
 for j in range(3):B(x,-135.1-j*4.11,.169,.54,.083,.008,'退黄标线')
 for j in range(4):B(x-.355+.177*j,-148.34+.169*j+i*.116,.17,.134,.053,.011,'线',.785)
 t=txt(str(i+1),(x,-161.61,.184),1.226,sc,'线');t.rotation_euler=(0,0,pi);t.scale.y=1.36
D.objects['六道环形跑道 · 八道直道与足球场'].data=g.mesh('南弯道 · 分道、冲刺线和草坪裁边')
g=G();B=g.box
for y in [-103.69,-135.45]:
 for x in [26.9,29.15]:
  B(x,y,.19,.066,5.027,.085,'白铝')
  for s in [1,-1]:
   B(x,y+s*2.48,.189,.071,.072,2.014 if x<28 else .561,'白铝')
   if x<28:
    g.beam((x,y+s*2.48,2.16),(x+2.25,y+s*2.48,.75),.041,.049,'白铝')
    g.beam((x,y+s*2.48,.21),(x+2.25,y+s*2.48,.21),.065,.06,'白铝')
    for j in range(12):
     u=.182*j;B(x+u,y+s*2.48,.215,.012,.012,1.94-u*.62,'线')
 B(26.9,y,2.175,.082,5.024,.071,'白铝')
 for j in range(31):g.beam((26.9,y+(j-15)*.165,2.16),(29.15,y+(j-15)*.165,.73),.013,.012,'线')
 for j in range(15):B(26.9+.16*j,y,2.168-.101*j,.012,4.96,.011,'线')
# west facade plaza
for s in [-1,1]:
 y=-110.24+19.4*s
 for j in range(5):B(50.322-j*.119,y,.412+.071*j,.103,4.21,.061,'桦木边')
 for v in [-1.72,1.72]:B(50.07,y+v,.134,.72,.158,.369,'铁')
 for j in range(6):
  x=61.06+j*1.93
  B(x,-110.24+33.603*s,3.819,.059,.066,1.061,'灰银边')
 for z in [4.173,4.838]:B(65.88,-110.24+33.603*s,z,9.66,.052,.044,'镜面钢')
# tennis side and yellow multi-use lines
for j in range(2):
 y=-32.74-25.716*j
 for v in [-1,1]:
  B(91.13+4.5*v,y,.213,.058,18.03,.007,'退黄标线')
  for q in [3,9]:B(91.13,y+q*v,.213,9,.055,.007,'退黄标线')
for z in [.97,2.059,3.84]:
 for s in [-1,1]:
  B(51.9+s*7.95,-167.4,z,.06,28.2,.073,'框')
  B(51.9,-167.4+14.1*s,z,15.95,.065,.073,'框')
for i in range(3):
 for j in range(2):B(46.98+4.92*i,-167.4+5.16*(2*j-1),.211,.055,10.28,.011,'线')
g.put('移动球门、场边长凳与复合球场划线',sc)
