from pathlib import Path
exec(Path('../v4/verify.py').read_text('utf-8-sig'))
for k in ('19 · 体育馆台地与外窗','20 · 体育馆东巷','21 · 场线与球网','22 · 两院门前街景'):
 seen=set()
 for o in D.collections[k].all_objects:
  assert all(o.name in D.scenes[j].objects for j in [0,5,6,7])
  if o.type=='MESH' and o.data not in seen:
   seen.add(o.data)
   assert not o.data.validate(),o.name
 print(k,len(seen))
for k in ['南北校门 · 题字与旗帜','体育馆东侧 · 老城民居','场前棕榈 · 羽状复叶','六道环形跑道 · 八道直道与足球场']:
 me=D.objects[k].data
 assert not me.validate()
 widths=sorted([(me.vertices[e.vertices[0]].co-me.vertices[e.vertices[1]].co).length for e in me.edges],reverse=True)
 print(k,widths[:4])
assert any(im.name.startswith('DJI 0348') for im in D.images)
print('VALID V5')
