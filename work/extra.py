# derived textured surface, independent of manual geometry
ss=bpy.data.scenes.new('05 · 航拍表面重建');setup(ss)
ss.collection.objects.link(sun)
m=material('影像 · 多视角投影','ffffff')
nt=m.node_tree;ti=nt.nodes.new('ShaderNodeTexImage');ti.image=atlas;ti.location=(-560,0);bs=nt.nodes.get('Principled BSDF');nt.links.new(ti.outputs[0],bs.inputs['Base Color']);nt.links.new(ti.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.47
# trim outer strips and reduce outliers
yy,xx=np.mgrid[0:1680:2,0:1520:2];X=xx/4-180;Y=180-yy/4
keep=(X>=-141)&(X<161)&(Y<154)&(Y>=-186)
keep&=~((Y<-123)&(X<-94))&~((Y<-172)&(X<-45))&~((Y<-135)&(X>133))
H=data[::2,::2].copy();H[H<.48]=.15
for _ in range(3):
 S=np.stack([np.roll(H,(i,j),(0,1)) for i,j in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]])
 H=.27*H+.73*np.median(S,axis=0)
v=np.stack((X,Y,H),axis=-1)[keep].astype(np.float32)
idx=np.zeros_like(X,dtype=np.int32);idx[keep]=np.arange(len(v))
q=keep[1:,1:]&keep[:-1,1:]&keep[1:,:-1]&keep[:-1,:-1]
faces=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],axis=-1)[q]
me=bpy.data.meshes.new('多视角高程 · 0.5 m 采样网格')
me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(faces.size);me.loops.foreach_set('vertex_index',faces.ravel());me.polygons.add(len(faces));me.polygons.foreach_set('loop_start',np.arange(0,faces.size,4,dtype=np.int32));me.update();project(me);me.materials.append(m)
o=bpy.data.objects.new('摄影测量表面 · 局部规则化 · 建筑侧面拉伸',me);ss.collection.objects.link(o)
cd=bpy.data.cameras.new('航拍对照');cd.type='ORTHO';cd.ortho_scale=471;cd.clip_end=2000
oc=bpy.data.objects.new('航拍对照',cd);ss.collection.objects.link(oc);oc.location=(-31,-176,490);oc.rotation_euler=(Vector((6,-20,2))-oc.location).to_track_quat('-Z','Y').to_euler();ss.camera=oc;ss.render.resolution_x=1800;ss.render.resolution_y=2000
# add entrance model and realistic roof tube runs
g=G();B=g.box
for x in np.arange(-84,-36,2.2):
 B(x,65.86,20.51,.9,.43,.61,'瓷砖')
for x in np.arange(43,65,2.4):
 B(x,41.82,32.15,.2,.26,4.36,'白墙')
for x in [3.5,98.1]:
 for y in [39.2,39.51]:
  B(x,y,32.5,.18,6.6,.14,'校名')
for x in np.arange(16,97,4):
 B(x,33.3,32.53,.074,1.6,.099,'钛银')
for y in [45,47.5]:
 for x in [67.9,70.2,72.5,74.8]:
  B(x,y,37.54,2.25,2.3,1.74,'钛银')
for x in [29.3,77.2]:
 for k in range(4):
  B(x+1.2*k,41.5,32.2,.94,.5,1.24,'白墙')
for s in [-1,1]:
 for i in range(5):
  x=18.35+11.42*i
  B(x,100.72,.22,6.8,1.4,.32,'灰砖');B(x,100.72,.54,6.63,1.2,.58,'草深')
  for j in range(3):B(x-2.5+2.46*j,98.56,.53,1.9,.5,.09,'木')
  for j in range(3):
   for t in [-1,1]:B(x-2.5+2.46*j+.8*t,98.56,.18,.14,.38,.36,'灰砖')
 break
# models for gate mitred ornament and ribs
for y in [-10.2,10.2]:
 for x in [40.69,43.58,52.42,55.31]:
  for t in [-1,1]:
   B(x+t*.62,y,.21,.18,1.91,4.72,'石柱')
   B(x+t*.46,y,.21,.067,1.88,4.6,'米黄')
  B(x,y,.17,2.07,2.07,.39,'灰墙')
 for x in [42.24,53.76]:
  for t in np.arange(-.58,.62,.169):B(x+t,y,.18,.038,.04,3.55,'框')
  B(x,y,2,1.51,.046,.09,'框')
 for t in [-1,1]:
  for i in range(3):B(48,y+t*.84,6.79+i*.067,8.87,.09,.036,'石柱')
g.put('校门束柱 · 北院座凳与屋面附属',lc)
# additional roof detail, surface projections
g=G()
for x,w in [(26.5,55),(81,54)]:
 g.box(x,42,32.145,w,19,.012,'旧城屋面')
o=g.put('主楼实拍屋面',nc+'/屋面');project(o.data)
# credible canopy of hall and round windows
g=G()
for x in [-79,-74,-69,-64,-59,-54]:
 for k in range(36):
  a=k*pi/18;b=(k+1)*pi/18
  def point(a,r=1.06):return (x+r*cos(a),16.67,20.52+r*sin(a))
  g.add([(x,16.67,20.52),point(a),point(b)],[(0,1,2)],'玄');g.beam(point(a),point(b),.15,.14,'铁')
g.put('活动中心 · 圆窗',other)
# selected cameras
sco=cam('12 · 高三与进士故居',(-77,123,36),(-56,73,9),39)
dvo=cam('13 · 宿舍楼群',(21,-146,54),(-77,-64,16),40)
lib=cam('14 · 阅览室 · 陈设推定',(-10.9,79,5.90),(-2,87,5.57),24)
canteen=cam('15 · 饭堂 · 陈设推定',(-83.6,-67.5,1.91),(-96,-74,1.5),24)
# practical lighting in the reconstructed interior spaces
for x in [-65,-81]:
 for y in [-57,-78,-99]:
  l=bpy.data.lights.new('饭堂面光','AREA');l.shape='RECTANGLE';l.size=14;l.size_y=18;l.energy=1440
  put(l,'饭堂照明',dc+'/饭堂',(x,y,3.75))
l=bpy.data.lights.new('图书馆面光','AREA');l.size=12;l.energy=890
put(l,'阅览室照明',other,(-4,85,7.9))
# default views
for s in (scene,cut,ds,ps,ss):
 s.cycles.samples=24
 s.render.resolution_percentage=100
scene.render.resolution_x=2400;scene.render.resolution_y=1740
ps.render.resolution_y=1952;ds.render.resolution_y=2000
plan.data.ortho_scale=443
scene.camera=main
print('SURFACE',len(v),len(faces))


