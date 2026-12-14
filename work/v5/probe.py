from pathlib import Path
exec(Path('../v4/make.py').read_text('utf-8-sig').split("grain('灰麻石'")[0])
print([s.name for s in D.scenes], bpy.context.scene.name)
o=D.objects['体育馆东侧 · 老城民居']
v=np.array([v.co[:] for v in o.data.vertices])
for i in np.flatnonzero((v[:-4,2]==0)&(v[4:,2]>2)):
 if v[i:i+4,2].max()==0 and v[i,1]<-75:print(i,v[i].round(1),v[i+2].round(1),v[i+4,2])
print([(o.name,tuple(round(t,1) for t in o.location),[round(t,1) for t in o.dimensions]) for o in scene.objects if (44<o.location[0]<68 and -28<o.location[1]<15) or any(n in o.name for n in ['树冠','街区','远景','乔木.009','校门','围栏','天际','门卫'])][:46])
print([m for m in mat if '线' in m or '黄' in m or '草' in m])
