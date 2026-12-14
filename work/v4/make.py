from pathlib import Path
exec(Path('../v3/refine.py').read_text('utf-8-sig').split("for i in '暖釉")[0])
import bmesh
def remove(n):
 o=D.objects.get(n)
 if o:D.objects.remove(o,do_unlink=True)
def cut(n,test):
 o=D.objects[n];bm=bmesh.new();bm.from_mesh(o.data)
 a=[v for v in bm.verts if test(*v.co)]
 print('cut',n,len(a))
 bmesh.ops.delete(bm,geom=a,context='VERTS');bm.to_mesh(o.data);bm.free()
def make(n):exec(compile(Path(n+'.py').read_text('utf-8-sig'),n+'.py','exec'),globals())
def chain(g,pts,r,m='铁',n=7):
 for p,q in zip(pts,pts[1:]):rod(g,p,q,r,m,n)
def cap(g,pts,h,m):
 g.add(pts+[tuple(np.array(p)-[0,0,h]) for p in pts],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m)
grain('灰麻石','a6a49f',.55,(51,51,51),.25)
grain('芝麻灰','827f7b',.58,(77,77,77),.26)
grain('桥面浅灰','bebdb6',.52,(32,39,37),.26)
material('钢蓝灰','606975',.31,.58);material('灰银边','9da6b0',.32,.47)
material('暗铜','976040',.44,.44);material('花格','434952',.44,.36)
make('bridge')
if Path('hall.py').exists():make('hall')
v=dict(np.load('../views.npz'))
seq=[('05_035','天桥 · 南阶'),('05_047','天桥 · 东面'),('04_016','北阶顶视'),('05_026','体育馆 · 西南'),('05_011','体育馆 · 东面'),('05_022','体育馆 · 南侧'),('05_013','体育馆 · 东南')]
s=D.scenes[5].copy();s.use_fake_user=True;s.name='08 · 天桥与体育馆 44–53';s.timeline_markers.clear()
s.frame_start=44;s.frame_end=53;s.render.resolution_x=2560;s.render.resolution_y=1440;s.render.resolution_percentage=100
for i,(k,n) in enumerate(seq,44):
 m=v[k+'.jpg'];p=m[:3,3].copy()
 if i<=46:p[1]-=2.08
 a=cam(str(i)+' '+n,p,(0,0,0),25.79)
 a.rotation_euler=Matrix(m[:3,:3].T@np.diag([1,-1,-1])).to_euler()
 a['航拍参考帧']=k
 s.timeline_markers.new(a.name,frame=i).camera=a
for i,n,p,t,l in [(51,'南侧扇形梯',(66.96,-29.36,6.6),(70,-8.2,2.68),27),(52,'东正路上方',(86,-5.1,9),(70.2,0,5.01),30)]:
 a=cam(str(i)+' '+n,p,t,l);s.timeline_markers.new(a.name,frame=i).camera=a
ref=np.load('front.npz')
a=cam('53 体育馆 · 跑道侧正门',ref['C'],(87.6,-110.24,14),25.79)
a.rotation_euler=Matrix(ref['T']).to_euler()
s.timeline_markers.new(a.name,frame=53).camera=a
s.camera=s.timeline_markers[0].camera;s.frame_set(44)
for p in Path('.').glob('*.md'):D.texts.new(p.stem).write(p.read_text('utf-8-sig'))
bpy.context.window.scene=scene;bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'东莞中学_精修04_流畅版.blend'),compress=True)

