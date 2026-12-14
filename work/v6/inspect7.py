from pathlib import Path
exec(Path('../v4/make.py').read_text('utf-8-sig').split("grain('灰麻石'")[0])
for o in scene.objects:
 if o.type=='MESH' and not o.hide_render and o.location.length<.02:
  a=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',a);x,y,z=a.reshape(-1,3).T
  k=(x>33)&(x<67)&(abs(y)>5.9)&(abs(y)<18)&(z>.16)&(z<12)
  if k.any():print(o.name,k.sum(),[round(float(v[k].min()),2) for v in [x,y,z]],[round(float(v[k].max()),2)for v in [x,y,z]])
 if 33<o.location.x<68 and 5.7<abs(o.location.y)<21 and o.type!='CAMERA':print(o.name,tuple(round(t,1)for t in o.location))
print([o.name for o in D.collections['16 · 东正路双门'].all_objects])

