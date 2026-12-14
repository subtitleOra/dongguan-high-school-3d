from pathlib import Path
exec(Path('../v6/verify.py').read_text('utf-8-sig'))
s=D.scenes[7];bpy.context.window.scene=s
assert s.frame_end==56 and s.frame_current==54
for i in range(44,57):
 s.frame_set(i);assert s.camera.name.startswith(str(i)+' '),s.camera.name
for k in ('23 · 北院正门与宣传墙','24 · 南院校门与连棚'):
 for o in D.collections[k].all_objects:
  assert all(o.name in D.scenes[j].objects for j in [0,5,6,7])
  if o.type=='MESH':assert not o.data.validate(),o.name
  if o.type=='FONT':assert o.data.font.packed_file
assert '南北校门 · 题字与旗帜' not in D.objects
print('VERIFIED V7')
