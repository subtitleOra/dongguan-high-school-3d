o=D.objects['体育馆东侧 · 老城民居']
bm=bmesh.new();bm.from_mesh(o.data)
bm.verts.ensure_lookup_table()
end=next(j for j in range(1696,4520) if bm.verts[j].co.z==0 and bm.verts[j+4].co.z>2 and bm.verts[j+2].co.x-bm.verts[j].co.x>5)
for v in bm.verts:
 if 1688<=v.index<end:v.co.z*=.57
vs=[v for v in bm.verts if 8<=v.index<1688 or 4520<=v.index<5702 or 8662<=v.index<9782 or v.index>=18870]
bmesh.ops.delete(bm,geom=vs,context='VERTS');bm.to_mesh(o.data);bm.free()
m=material('东巷 · 实景屋面','978579',.77)
nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.location=(-420,70)
im=D.images.load(str(Path.cwd()/'0348.jpg'));im.pack();im.name='DJI 0348 · 东巷 118s'
t.image=im;b=nt.nodes.get('Principled BSDF');nt.links.new(t.outputs[0],b.inputs[0]);nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.18
view=np.load('../views.npz')['02_030.jpg']
def roofpic(o):
 me=o.data;uv=me.uv_layers.new()
 idx=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',idx)
 v=np.array([tuple(o.matrix_world@a.co) for a in me.vertices])
 v=(v-view[:3,3])@view[:3,:3].T;w=v[:,:2]/v[:,2:]
 c=.5+w*(1+.010782*(w*w).sum(1,keepdims=True))*[1146.2/1600,-1146.2/900]
 uv.data.foreach_set('uv',c[idx].astype('f').ravel())
def house(n,x,y,w,d,h,angle,wall,kind):
 g=G();B=g.box
 B(0,0,.02,w,d,h-.02,wall)
 floors=round(h/3.3)
 for k in range(floors):
  z=k*h/floors
  for s in [-1,1]:
   for a in [0,1]:
    wid,dep=(d,w) if a else (w,d)
    def slab(u,p,z,l,r,h,m):
     if a:B(s*(dep*.5+p),u,z,r,l,h,m)
     else:B(u,s*(dep*.5+p),z,l,r,h,m)
    count=max(1,round(wid/3.08))
    slab(0,.029,z+.04,wid,.079,.113,'巷墙旧灰')
    for j in range(count):
     u=wid*((j+.5)/count-.5);l=min(wid/count*.62,1.94)
     slab(u,.031,z+.88,l+.13,.121,1.67,'铝窗')
     slab(u,.091,z+.937,l,.051,1.54,random.choice(['巷窗','巷窗','框','玻璃']))
     slab(u,.145,z+.86,l+.2,.324,.095,'白灰剥落')
     slab(u,.121,z+.957,.038,.046,1.53,'铝窗')
     slab(u,.123,z+2.159,l,.034,.036,'铝窗')
     if k and random.random()<.33:
      slab(u,.221,z+.184,.85,.42,.554,'灰墙')
      for i in range(6):slab(u-.1,.443,z+.253+i*.071,.531,.029,.037,'巷墙旧灰')
   g.cyl(s*(w/2+.06),d/2-.21,.03,.064,h+.28,'灰砖',7)
 if kind=='tile':
  for s in [-1,1]:
   cap(g,[(-w*.53,s*d*.55,h),(w*.53,s*d*.55,h),(w*.53,0,h+1.42),(-w*.53,0,h+1.42)],.16,'旧陶瓦')
   for u in np.arange(-w*.53,w*.53,.236):g.beam((u,s*d*.55,h),(u,0,h+1.42),.057,.056,random.choice(['旧陶瓦','砖墙褪红','旧红']))
   g.add([(w*.5*s,-d/2,h),(w*.5*s,d/2,h),(w*.5*s,0,h+1.42)],[(0,1,2)],wall)
  B(0,0,h+1.413,1.09*w,.241,.14,'砖墙褪红')
 else:
  B(0,0,h-.114,w+.15,d+.15,.114,'巷墙旧灰')
  g.quad((-w/2,-d/2,h+.01),(w/2,-d/2,h+.01),(w/2,d/2,h+.01),(-w/2,d/2,h+.01),'东巷 · 实景屋面')
  for s in [-1,1]:
   for i,q in enumerate([wall,'巷墙旧灰']):
    B(0,s*(d/2-.09),h+i*.55,w,.185+i*.085,.55 if i==0 else .065,q)
    B(s*(w/2-.09),0,h+i*.55,.186+i*.085,d,.55 if i==0 else .065,q)
  if kind=='tank':
   for i in range(2):
    u=w*.07;v=d*.28-1.56*i
    B(u,v,h,1.21,1.15,.236,'巷墙旧灰');g.cyl(u,v,h+.236,.506,1.26,'钛银',16)
    for j in range(4):g.cyl(u,v,h+.26+j*.39,.531,.04,'灰银边')
   for j in range(3):B(w*.35,d*(j-1)*.23,h,.73,1.29,.39,'白灰剥落');g.cyl(w*.35,d*(j-1)*.23,h+.39,.268,.025,'枪黑')
  if kind=='shed':
   u=w*.21
   B(u,.07,h,w*.448,d*.71,2.15,'白灰剥落')
   B(u,.07,h+2.15,w*.518,d*.79,.095,'灰银边')
   for j in range(16):B(u+w*.032*(j-7.5),.07,h+2.24,.042,d*.79,.049,'灰墙')
 o=g.put(n,hc,(x,y,0),angle);bpy.context.view_layer.update();roofpic(o)
for q in [
 ('01 · 东侧老楼红砖天台',135.78,-112.42,19.78,9.31,19.92,-.018,'白灰剥落','tank'),
 ('02 · 沿巷转角楼',133.77,-126.16,23.48,7.52,19.43,.551,'巷墙旧灰','tank'),
 ('03 · 小巷北侧',126.51,-100.83,7.42,8.71,9.59,.024,'巷墙旧灰','shed'),
 ('04 · 北侧铁皮顶',126.33,-90.68,7.79,10.47,7.61,-.02,'砖墙褪红','shed'),
 ('05 · 双坡瓦房',135.34,-96.94,8.22,11.56,8.39,-.09,'砖墙褪红','tile'),
 ('06 · 粉墙天台',145.34,-97.14,9.63,13.98,11.59,0,'砖墙褪红','tank'),
 ('07 · 南侧瓦房',146.12,-130.46,13.92,7.23,8.84,.5,'砖墙褪红','tile'),
 ('08 · 雨棚',149.49,-113.97,6.03,8.96,6.73,0,'灰砖','shed')]:house(*q)
g=G();B=g.box
B(121.27,-108.28,.042,4.15,48,.039,'旧城巷道')
B(135.8,-106.6,.044,26.5,1.82,.039,'旧城巷道')
for j in [-1,1]:B(121.24+j*.879,-108.28,.083,.193,47,.009,'砖墙褪红')
B(117.85,-107.4,.047,.272,59,2.46,'巷墙旧灰')
B(117.85,-107.4,2.499,.372,59,.112,'白灰剥落')
for i in range(13):B(117.85,-135.4+i*4.68,.058,.45,.46,2.627,'巷墙旧灰')
g.put('沿墙窄巷 · 砖带与墙垛',hc)
# terrace landing and two exterior flights
g=G();B=g.box
B(114.7,-111,.11,1.214,50.4,3.63,'巷墙旧灰')
for i in range(42):B(114.71,-86.4-i*1.2,3.74,1.212,1.19,.085,'斑驳台阶')
B(115.235,-111,3.81,.213,50.4,.17,'白灰剥落')
for i in range(51):B(115.23,-85.91-i,3.94,.044,.044,1.034,'铝窗')
for z in [4.076,4.27,4.831,4.946]:B(115.23,-111,z,.05,50.4,.042,'镜面钢')
for j in range(2):
 y=-85.83+j*5.13;h=3.826-j*1.825
 for i in range(12):
  v=y+i*.349+.174;z=h-(i+1)*1.825/12
  B(115.86,v,.083,3.39,.35,z-.083,'斑驳台阶')
  B(115.86,v,z-.049,3.39,.35,.051,'香槟釉')
  B(115.86,v+.15,z,3.39,.028,.007,'铁')
  B(117.462,v,.102,.19,.35,z+.43,'暖釉')
 for x in [114.34,117.409]:
  for i in range(7):B(x,y+.698*i,h-i*1.825/6-.18,.039,.044,1.22,'铝窗')
  for dz in [.45,.93,1.01]:rod(g,(x,y,h+dz),(x,y+4.188,h-1.825+dz),.032,'镜面钢')
B(115.86,-81.179,.071,3.396,.96,1.93,'香槟釉')
B(114.164,-81.074,3.813,.186,9.08,1.056,'暖釉')
B(114.164,-81.074,4.865,.263,9.08,.068,'米灰花岗岩')
g.put('东台地 · 分跑梯、压顶和不锈钢栏杆',gc)
# silver curtain wall glazing bars
g=G();B=g.box
for i in range(144):
 a=i*pi/72;b=(i+1)*pi/72
 def p(t,z):return (24.959*cos(t),23.721*sin(t),z)
 h=20.16+4.6*sin(a)**2
 g.cyl(*p(a,3.83),.031,h-3.83,'灰银边',6)
 for z in np.arange(5.13,h-.41,1.325):g.beam(p(a,z),p(b,z),.05,.039,'灰银边')
for s in [-1,1]:
 for j in range(-3,4):
  a=(pi if s==-1 else 0)+j*.101
  for u in [-1.177,0,1.177]:
   x,y,z=p(a,3.824);B(x+.148*cos(a)-u*sin(a),y+.148*sin(a)+u*cos(a),z,.087,.07,2.84,'灰银边',a)
  for z in [4.05,5.13,6.52]:
   x,y,_=p(a,3.824);B(x+.154*cos(a),y+.154*sin(a),z,.086,2.374,.077,'铝窗',a)
g.put('银灰幕墙明框 · 首层双开门',gc,(87.6,-110.24,0))
b=mat['湖绿幕窗'].node_tree.nodes.get('Principled BSDF');b.inputs[0].default_value=(.038,.144,.135,1);b.inputs['Roughness'].default_value=.115;b.inputs['Metallic'].default_value=.32

