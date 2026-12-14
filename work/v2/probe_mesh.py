import bpy,collections
D=bpy.data
for c in D.collections:
 if c.name in ['A 栋','B 栋','12 远景 · 航拍纹理天际线（示意）','09 古樟群 · 棕榈与庭院'] or c.name.startswith('01 · 室内') or c.name=='2F 教室':
  print(c.name,[(o.name,str(o.data.name),list(round(f,1) for f in o.location)) for o in list(c.objects)[:5]],len(c.objects),len(c.children))
for o in D.objects:
 if o.name.startswith('寝具') and abs(o.location.x+78)<1 and abs(o.location.z-7.96)<1:print(o.name,o.location,list(o.users_collection))
for me in D.meshes:
 if me.name.startswith(('八人寝','推定 · 教室陈设','香樟枝叶','床褥','图书馆 · 主阅览室')):
  import numpy as np
  f=collections.Counter(me.materials[p.material_index].name for p in me.polygons)
  print(me.name,len(me.vertices),len(me.polygons),f)
  if '床褥' in me.name:
   print([tuple(round(float(j),3) for j in me.vertices[n].co) for n in [0,535,540,1116,1656,3300,3816,5400,30911] if n<len(me.vertices)])
print([(s.name,s.cycles.device,s.cycles.samples,s.cycles.preview_samples) for s in D.scenes])
print([x for x in dir(D.scenes[0].cycles) if 'preview' in x or 'texture' in x])
print('motor',[(c.name,len(c.objects),len(c.children)) for c in D.collections if '室内' in c.name][:15])

