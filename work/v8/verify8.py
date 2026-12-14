from pathlib import Path
exec(Path('../v7/verify.py').read_text('utf-8-sig'))
print('META',len(D.scenes),len(D.objects),D.scenes[0].unit_settings.system,D.scenes[0].unit_settings.scale_length)
print('IMAGES',[(i.name,i.size[:]) for i in D.images])
print('FONT',[i.name for i in D.fonts])
print('TEXT',[i.name for i in D.texts])
for n in ['25 ·','26 ·','27 ·','28 ·','29 ·']:
 c=next(c for c in D.collections if c.name.startswith(n))
 for o in c.all_objects:
  if o.type=='MESH':assert not o.data.validate(),o.name
 print('OK',c.name,len(c.all_objects))
print('VERIFIED V8')
