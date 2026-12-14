import bpy
D=bpy.data
assert len(D.scenes)==8
s=D.scenes[7];bpy.context.window.scene=s
assert s.frame_start==44 and s.frame_end==53 and len(s.timeline_markers)==10
for i in range(44,54):
 s.frame_set(i);print('camera',s.camera.name);assert s.camera.name.startswith(str(i)+' ')
assert '人行天桥与两侧踏步' not in D.objects
assert '体育馆 · 双层银色屋盖与中脊' not in D.objects
assert all(i.packed_file for i in D.images)
assert all(i.packed_file for i in D.fonts if not i.name.startswith('Bfont'))
print('images',len(D.images))
for k in ('17 · 东正路天桥','18 · 银顶体育馆外壳'):
 for o in D.collections[k].all_objects:
  assert all(o.name in D.scenes[j].objects for j in [0,5,6,7])
  assert not o.data.validate(),o.name
  print(o.name,len(o.data.vertices))
print('VALID')

