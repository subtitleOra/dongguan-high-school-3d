import bpy
D=bpy.data
print('00',len(D.scenes),len(D.images),len(D.objects),[m.name for m in D.texts if '精修03' in m.name])
s=D.scenes[6];bpy.context.window.scene=s
print(len(s.objects),len(s.timeline_markers),s.camera.name)
assert len(s.timeline_markers)==12 and s.frame_start==32
for f in range(32,44):
 s.frame_set(f);print(f,s.camera.name)
assert all(o.data for o in s.objects if o.type=='MESH')
assert len([o for o in s.objects if o.type=='MESH' and o.data.name=='浅木圆管课桌与推拉绿板 · 全细节'])==40
assert all(i.packed_file for i in D.images)
assert all(i.packed_file for i in D.fonts if not i.name.startswith('Bfont'))
for o in s.objects:
 if o.type=='MESH' and o.data.name.startswith(('新楼','银壳','明装','浅木圆管')):
  assert not o.data.validate()
print('VALID')

