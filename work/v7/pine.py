# tapered, leaning paired trees on the street side, pruned stems
grain('松树皮','544537',.83,(9,9,2),.36)
for j,co in enumerate(['1f2a16','2e391d','172416','3a4820','2e3f26','213016','46502a','263320']):material('常绿'+str(j),co,.77);b=mat['常绿'+str(j)].node_tree.nodes.get('Principled BSDF');b.inputs['Emission Color'].default_value=mat['常绿'+str(j)].diffuse_color;b.inputs['Emission Strength'].default_value=.29
for s in [-1,1]:
 g=G();low=G();x=52.87+8.49*s;y=8.31;h=12.23+.22*s
 def center(t):return Vector((x-s*(1.56*t+.091*sin(7*t)),y+.43*t,.116+h*t))
 for j in range(26):
  a=center(j/26);b=center((j+1)/26);m='白灰剥落' if j<3 else '松树皮'
  rod(g,a,b,.209*(1-j/31),m,10);rod(low,a,b,.209*(1-j/31),m,7)
 def tuft(mesh,p,r,h,m,n=6):
  pts=[p+Vector((0,0,-h*.56)),p+Vector((.02,.03,h*.91))]
  for i in range(n):
   t=i*tau/n;u=r*rnd(.72,1.18)
   pts.append(p+Vector((u*cos(t),u*sin(t),h*rnd(-.23,.37))))
  mesh.add([tuple(q) for q in pts],[(d,i+2,2+(i+1)%n)for d in (0,1)for i in range(n)],m)
 for i in range(105):
  t=.259+.743*(i/105);a=i*2.4+rnd(-.34,.34);P=center(t);r=rnd(1.54,2.66)*(1-((t-.246)/.761)**2)**.67
  F=Vector((cos(a),sin(a),0));T=Vector((-sin(a),cos(a),0));U=Vector((0,0,1))
  Q=P+r*F+U*rnd(.19,.821);V=P.lerp(Q,.52)-U*.18
  rod(g,P,V,.056*(1-t*.54),'松树皮',6);rod(g,V,Q,.028,'松树皮',5)
  tuft(low,P.lerp(Q,.76),.464+r*.158,.848,'常绿'+str(random.randrange(8)))
  for j in range(8):
   f=(j+1)/8
   p=V.lerp(Q,f)+T*((-1)**j)*rnd(.09,.447)*(1.15-f*.63)+U*rnd(-.203,.291)
   m=random.choice([0,1,2,3,4,5,6,7])
   tuft(g,p,.208+.081*r,.411,'常绿'+str(m))
   for k in range(16):
    A=rnd(0,tau);w=rnd(.068,.361)
    E=p+Vector((w*cos(A),w*sin(A),rnd(-.123,.28)))
    u=Vector((cos(A)*.215,sin(A)*.215,rnd(.041,.32)))
    v=Vector((-sin(A)*.094,cos(A)*.094,.083))
    g.add([tuple(E),tuple(E+u*.6+v),tuple(E+u*1.41),tuple(E+u*.54-v)],[(0,1,2),(0,2,3)],'常绿'+str(random.choice([m,m,random.randrange(8)])))
 n=('东' if s==1 else '西')+'侧 · 倾斜常绿树'
 o=g.put(n,ng);o.hide_viewport=True
 o=low.put('预览 · '+n,ng);o.hide_render=True
# gate front relief lettering
script=D.fonts.load('C:/Windows/Fonts/STXINGKA.TTF');script.pack()
for s,c,X,Y in [(1,ng,52.84,10.54),(-1,sg,52.02,-9.62)]:
 for j,ch in enumerate('东莞中学'):
  o=txt(ch,(X+s*(j-1.5)*.673,Y-.681*s,5.49),.883,c,'莞红',0 if s==1 else pi)
  o.data.font=script;o.data.extrude=.014;o.data.bevel_depth=.002;o.data.bevel_resolution=2
  o.scale=(.815,.816,1)
  o.name=('北' if s==1 else '南')+' · 立体校名 '+ch
# bridge-side corner wall return and details
g=G();B=g.box
B(67.156,9.736,.082,.266,1.739,2.65,cream)
B(66.649,-9.284,.08,.231,.875,2.754,cream)
for x in [46.95,58.73]:
 B(x,10.49,.053,.942,1.394,.105,cream)
for x in [40.15,43.375]:
 B(x,-14.397,.079,.103,.105,2.912,'钢蓝灰')
B(41.51,-14.448,2.961,3.997,1.148,.102,'巷墙旧灰')
for i in range(7):B(39.819+i*.561,-14.46,3.056,.045,1.149,.043,'灰墙')
for j in range(2):
 x=47.021+j*2.31
 B(x,-14.527,.217,.058,.383,.07,'铁')
 B(x,-14.527,.237,.044,.044,.903,'铁')
 for k in range(6):B(x,-14.527,.267+k*.137,.069,.069,.082,'珊瑚')
for j in range(15):
 x=47.023+j*.154
 for z in [.286,1.07]:B(x,-14.527,z,.155,.053,.069,'暗铜' if j%2 else '珊瑚')
 rod(g,(x,-14.53,.298),(x+.154,-14.53,1.079),.013,'铁',6)
g.put('两侧收口与移动围栏',sg)

