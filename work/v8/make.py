from pathlib import Path
exec(Path('../v4/make.py').read_text('utf-8-sig').split("grain('灰麻石'")[0])
exec('def excise('+Path('../v7/make.py').read_text('utf-8-sig').split('def excise(')[1].split("excise('校门")[0])
random.seed(824)
dc=D.collections['05 南区 · 宿舍及饭堂']
lc=group(dc,'25 · 生活区外立面和看台')
hc=group(D.collections['04 北区 · 历史建筑与庭院'],'26 · 故居与绿瓦楼修缮')
nc=group(D.collections['01 北区 · 主教学楼'],'27 · 教学区细部')
ac=group(D.collections['03 北区 · 教学辅助与活动'],'28 · 阅览室和科学馆')
fc=group(dc,'29 · 餐厅与宿舍陈设')
def tinted(n,co,avg=1):
 b=mat[n].node_tree.nodes.get('Principled BSDF');b.inputs[0].default_value=tuple([(int(co[i:i+2],16)/255)**2.2*avg for i in [0,2,4]]+[1])
def assign(n,g):
 o=D.objects[n];o.data=g.mesh(n);return o
def trim(c,n,p,q,r,m):
 g=G();rod(g,p,q,r,m);return g.put(n,c)
def texture(name,filename,em=.06):
 m=material(name,'9a9a9a',.58)
 t=m.node_tree.nodes.new('ShaderNodeTexImage');t.location=(-380,80);t.image=D.images.load(str(Path(filename).resolve()));t.image.pack();t.image.name=name
 b=m.node_tree.nodes.get('Principled BSDF')
 for k in ['Base Color','Emission Color']:m.node_tree.links.new(t.outputs[0],b.inputs[k])
 b.inputs['Emission Strength'].default_value=em
def uvquad(o,uv):
 u=o.data.uv_layers.new()
 for k,v in zip(u.data,uv):k.uv=v
def hollow(g,x,y,z,w,d,h,m,t=.061):
 for s in [-1,1]:
  g.box(x+s*w/2,y,z,t,d,h,m);g.box(x,y+s*d/2,z,w,t,h,m)
for name,hex in [('粉白小砖','ceaba1'),('釉面红砖','ab7163'),('铝合金白','ebebe5'),('银灰窗框','989c9c'),('水刷石青','94a595'),('白色水磨石','d7d7cb'),('旧石灰','b8b6ac'),('石灰泛黑','716e65'),('玄瓦','524e4d'),('旧墙青砖','878684'),('老树皮','5c4c3e'),('天井石板','726e65'),('瓦口白灰','c9c4b9')]:
 grain(name,hex,.62,(11,11,19),.31)
material('集热器背板','262933',.25,.41)
material('深棕筒瓦','655447',.61)
material('窗角黑','2d3033',.37,.19)
material('鱼肚灰','9faca6',.32,.31)
material('雨棚烟灰','827e70',.41,.29)
S='银灰窗框';W='铝合金白';P='粉白小砖';H='白色水磨石';K='窗角黑';M='镜面钢'
for script in ['dorm','old','north','rooms','show']:
 if Path(script+'.py').exists():make(script)
bpy.context.preferences.filepaths.save_version=0
import os
target=os.environ.get('DGZX_OUT')
if not target or Path(target).exists(): raise RuntimeError('Run python relay.py rebuild for a fresh output')
bpy.ops.wm.save_as_mainfile(filepath=target,compress=True)
