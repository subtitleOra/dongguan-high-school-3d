from pathlib import Path
p=Path('refine.py')
s=p.read_text('utf-8-sig').replace("for p in Path('.').glob", """show=D.scenes[5].copy()
show.name='07 · 精修机位 32–43'
show.frame_start=32;show.frame_end=43
show.render.resolution_x=2560;show.render.resolution_y=1440;show.render.resolution_percentage=100
show.view_settings.exposure=.0
show.timeline_markers.clear()
for i in range(32,44):
 c=next(o for o in show.objects if o.name.startswith(str(i)+' ') and o.type=='CAMERA')
 show.timeline_markers.new(c.name,frame=i).camera=c
show.camera=show.timeline_markers[0].camera;show.frame_set(32)
bpy.context.window.scene=scene
for p in Path('.').glob""")
p.write_text(s,'utf-8-sig')

