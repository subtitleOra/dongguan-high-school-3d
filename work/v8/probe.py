from pathlib import Path
exec(Path('../v4/make.py').read_text('utf-8-sig').split("grain('灰麻石'")[0])
s=D.scenes[5]
for o in sorted(s.objects,key=lambda x:x.name):
 if o.type=='CAMERA':print(o.name,tuple(round(t,1)for t in o.location),round(o.data.lens,2));continue
 if o.type!='MESH' or o.hide_render:continue
 if o.dimensions.length<10 and not('阅览' in o.name or '书架' in o.name):continue
 if any(t in o.name for t in ['预览','乔木','层外廊','树','连排']):continue
 if any(t in o.name for t in ['绿瓦','故居','阅览','书','看台','宿舍','ABC','A 栋','主楼','高三','D 栋','饭堂','图书馆','教学楼','外廊','历史','灰砖','天文台','集热','廊顶','院落','屋脊','瓦面','檐口']):
  print(o.name,tuple(round(t,1) for t in o.location),tuple(round(t,1)for t in o.dimensions),o.hide_viewport, len(o.data.vertices))
print('14 tables')
for o in scene.objects:
 if o.type=='MESH' and not o.hide_render and -12<o.location.x<4 and 77<o.location.y<93 and 3.8<o.location.z<7.6:print(o.name,tuple(round(t,1)for t in o.location),[round(t,1) for t in o.dimensions])

