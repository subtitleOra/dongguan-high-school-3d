import bpy,time,collections,sys
from pathlib import Path
D=bpy.data
fo=sys.argv[-1]
for n in [0,1,2,5]:
 s=D.scenes[n];bpy.context.window.scene=s
 dg=bpy.context.evaluated_depsgraph_get()
 visible=list(bpy.context.visible_objects)
 def tris(o):
  if o.type!='MESH':return 0
  me=o.evaluated_get(dg).data
  return len(me.loops)-len(me.polygons)*2
 total=sum(map(tris,visible))
 print('VISIBLE',s.name,len(visible),total,'proxies',len([o for o in visible if o.name.startswith('预览')]),'render',s.cycles.samples,s.cycles.device,'preview',s.cycles.preview_samples)
 print('dominant',collections.Counter({c.name:sum(tris(o) for o in c.all_objects if o in set(visible)) for c in []}))
 if n==0:
  vis=set(visible)
  for c in s.collection.children:print(c.name,sum(tris(o) for o in c.all_objects if o in vis))
  print('EXAMPLE', [(o.name,tuple(round(x,1) for x in o.matrix_world.translation)) for o in visible if o.name.startswith('预览 · 乔木')][:2])
  print('light',len([o for o in visible if o.type=='LIGHT']))
  if fo=='after':
   assert all(o.hide_render for o in visible if o.name.startswith('预览'))
   assert all(i.packed_file for i in D.images)
   assert total<5000000
print('FIN')

