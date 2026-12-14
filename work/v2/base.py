import bpy,math,os,random,sys,numpy as np
from math import sin,cos,pi,atan2,hypot
from mathutils import Vector,Matrix
from pathlib import Path
random.seed(124)
rnd=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.name='01 · 莞中全景'
scene.unit_settings.system='METRIC'
root=Path.cwd()
out=root.parent.parent/'outputs'
mat={}
def material(n,col,rough=.62,metal=0,noise=0):
 m=bpy.data.materials.new(n);m.use_nodes=True
 rgb=tuple((int(col[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 m.diffuse_color=rgb;mat[n]=m
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=rgb;bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 if noise:
  tc=nt.nodes.new('ShaderNodeTexCoord');tc.location=(-820,140)
  no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=noise;no.location=(-610,140)
  nt.links.new(tc.outputs['Object'],no.inputs[0])
  cr=nt.nodes.new('ShaderNodeValToRGB');cr.location=(-360,180)
  for i,s in enumerate([.64,1.23]):
   e=cr.color_ramp.elements[i];e.position=(.25,.76)[i];e.color=tuple(v*s for v in rgb[:3])+(1,)
  nt.links.new(no.outputs['Fac'],cr.inputs[0]);nt.links.new(cr.outputs[0],bs.inputs['Base Color'])
 return m
for i in '白墙:f3eee2 瓷砖:deddd7 灰墙:b8b8b0 石柱:d5cdc0 灰砖:88847b 框:40515b 玄:242f3a 铁:687780 旧红:ac5443 跑道:b8494d 红土:ad3c4c 翠:337761 场绿:429667 草:779957 草深:326c49 木:bc7954 木面:e9af70 书脊:286689 海蓝:538489 青:1d645f 黑板:17443e 墨:192d35 校名:aa2023 赤:e82923 黄:f4be38 线:fffaf0 沙:ddb88b 粉墙:dea99a 砖红:985345 屋脊:23796b 雨棚:89a9ac 浅蓝:c4dbdf 米黄:eddbb7 椅:437c9b 水:169cac'.split():
 n,c=i.split(':');material(n,c)
for n,c,s in [('瓦','428477',4),('屋面','938f8b',1),('铺石','c4bdb0',1.9),('沥青','50545b',5),('木地板','d5a574',2),('白地','d8d2c2',5),('绿茵','378642',2),('树干','584436',4)]:material(n,c,noise=s)
for i,c in enumerate(['25593c','36714a','679849','508349','789f4b','346947','4b8859','96ac51']):material('叶'+str(i),c,noise=2)
material('玻璃','365769',.22,.38);material('蓝玻','4d7888',.22,.34);material('钛银','e1e6e5',.4,.22)
def trans(n,col,t):
 m=material(n,col,.2,.15);nt=m.node_tree;b=nt.nodes.get('Principled BSDF');o=nt.nodes.get('Material Output')
 mix=nt.nodes.new('ShaderNodeMixShader');tr=nt.nodes.new('ShaderNodeBsdfTransparent');mix.inputs[0].default_value=t
 nt.links.new(b.outputs[0],mix.inputs[1]);nt.links.new(tr.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],o.inputs[0])
trans('透窗','6293a6',.68);trans('幕墙','205363',.15)
def glow(n,col,p):
 m=material(n,col);b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Emission Color'].default_value=m.diffuse_color;b.inputs['Emission Strength'].default_value=p
glow('灯','fff5df',8);glow('屏幕','599dab',.25)
cols={}
def coll(n):
 if n not in cols:
  c=bpy.data.collections.new(n.split('/')[-1]);cols[n]=c
  (coll(n.rsplit('/',1)[0]) if '/' in n else scene.collection).children.link(c)
 return cols[n]
class G:
 def __init__(self):
  self.v=[];self.f=[];self.i=[];self.m={}
 def add(self,v,f,m):
  k=len(self.v);self.v.extend(v);mi=self.m.setdefault(m,len(self.m))
  self.f.extend([tuple(k+t for t in face) for face in f]);self.i.extend([mi]*len(f))
 def quad(self,a,b,c,d,m):self.add([a,b,c,d],[(0,1,2,3)],m)
 def box(self,x,y,z,w,d,h,m,a=0):
  if min(w,d,h)<=.0001:return
  c,s=cos(a),sin(a);p=w*c/2;q=w*s/2;r=-d*s/2;t=d*c/2
  self.add([(x+i*p+j*r,y+i*q+j*t,z+l) for l in (0,h) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 def beam(self,a,b,w,h,m):
  x,y,z=a;u,v,t=b;d=hypot(u-x,v-y)
  if abs(t-z)<.001:self.box((x+u)/2,(y+v)/2,z,d,w,h,m,atan2(v-y,u-x));return
  if d<.001:self.box(x,y,min(t,z),w,w,abs(t-z),m);return
  l=(y-v)*w/(2*d);r=(u-x)*w/(2*d)
  self.add([(i+j*l,k+j*r,o+q) for q in (0,h) for i,k,o,j in ((x,y,z,-1),(u,v,t,-1),(u,v,t,1),(x,y,z,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 def cyl(self,x,y,z,r,h,m,n=16,ry=0):
  self.add([(x+r*cos(2*pi*i/n),y+(ry or r)*sin(2*pi*i/n),zz) for zz in (z,z+h) for i in range(n)],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(reversed(range(n))),tuple(range(n,2*n))],m)
 def line(self,p,z,w,h,m):
  for a,b in zip(p,p[1:]):self.beam((*a,z),(*b,z),w,h,m)
 def arc(self,x,y,z,r,w,h,m,a=0,b=2*pi,ry=0,n=64):
  self.line([(x+r*cos(t),y+(ry or r)*sin(t)) for t in np.linspace(a,b,n+1)],z,w,h,m)
 def mesh(self,n):
  me=bpy.data.meshes.new(n);me.from_pydata(self.v,[],self.f)
  for a in self.m:me.materials.append(mat[a])
  me.polygons.foreach_set('material_index',np.array(self.i,dtype=np.int32));me.update()
  return me
 def put(self,n,c,pos=(0,0,0),a=0):return put(self.mesh(n),n,c,pos,a)
def put(me,n,c,pos=(0,0,0),a=0):
 o=bpy.data.objects.new(n,me);coll(c).objects.link(o);o.location=pos;o.rotation_euler.z=a;return o
font=bpy.data.fonts.load(r'C:\Windows\Fonts\msyhbd.ttc')
def label(n,pos,size,c,m='玄',az=0):
 d=bpy.data.curves.new(n,'FONT');d.body=n;d.font=font;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.012;d.materials.append(mat[m]);o=put(d,n,c,pos,az);o.rotation_euler.x=pi/2;return o
def rail(g,x,y,z,w,metal='框',h=1.12,step=.17):
 for j in (0,h-.08):g.box(x,y,z+j,w,.065,.065,metal)
 for u in np.linspace(x-w/2,x+w/2,max(2,int(w/step)+1)):g.box(u,y,z,.032,.044,h,metal)
def pane(g,x,y,z,w,h,m='透窗',n=5):
 g.box(x,y,z,w,.028,h,m)
 for u in np.linspace(x-w/2,x+w/2,n+1):g.box(u,y,z,.052,.10,h,'框')
 for t in [0,h*.71,h]:g.box(x,y,z+t,w,.10,.052,'框')
def stairs(g,x,y,z,h,w,d,axis=0,sign=1,n=13):
 for i in range(n):
  f=sign*d*((i+.5)/n-.5)
  g.box(x+(f if axis else 0),y+(0 if axis else f),z+i*h/n-.15,d/n+.006 if axis else w,w if axis else d/n+.006,h/n+.15,'石柱')
 for s in [-1,1]:
  def a(t):return (x+(t*sign*d if axis else s*w*.47),y+(s*w*.47 if axis else t*sign*d),z+(t+.5)*h)
  for t in np.linspace(-.5,.5,max(3,n//2)):g.box(*a(t),.047,.047,.98,'铁')
  g.beam(tuple(np.add(a(-.5),(0,0,.96))),tuple(np.add(a(.5),(0,0,.96))),.075,.07,'框')
def hip(g,x,y,z,w,d,h,m='瓦'):
 r=min(w*.37,d*.5);a=(x-w/2+r,y,z+h);b=(x+w/2-r,y,z+h)
 for s in [-1,1]:
  p=(x-w/2,y+s*d/2,z);q=(x+w/2,y+s*d/2,z)
  g.quad(p,q,b,a,m);g.beam(p,a,.17,.16,'屋脊' if m=='瓦' else '灰砖');g.beam(q,b,.17,.16,'屋脊' if m=='瓦' else '灰砖')
  g.beam(p,q,.22,.15,'屋脊' if m=='瓦' else '灰砖')
  for t in np.arange(.22,w-.08,.28):
   l=min(1,t/r,(w-t)/r)
   g.beam((p[0]+t,p[1],z),(p[0]+t,p[1]-s*d/2*l,z+h*l),.046,.045,m)
 for u,v in [(x-w/2,a),(x+w/2,b)]:g.add([(u,y-d/2,z),(u,y+d/2,z),v],[(0,1,2)],m)
 g.beam(a,b,.24,.19,'屋脊' if m=='瓦' else '灰砖')
def parapet(g,x,y,z,w,d,h=1,m='瓷砖'):
 for s in [-1,1]:
  g.box(x+s*w/2,y,z,.22,d,h,m);g.box(x,y+s*d/2,z,w,.22,h,m)
def unit(g,x,y,z):
 g.box(x,y,z,.97,.46,.69,'瓷砖')
 for j in range(6):g.box(x-.1,y-.236,z+.1+j*.09,.60,.028,.027,'铁')



