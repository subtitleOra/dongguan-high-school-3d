import bpy,gpu,time,sys,statistics,math
from mathutils import Matrix,Vector
from pathlib import Path
gpu.init()
print('gpu',gpu.platform.renderer_get(),gpu.platform.backend_type_get(),flush=True)
w,h=1920,1080
a=next(a for a in bpy.context.screen.areas if a.type=='VIEW_3D')
sp=a.spaces.active
reg=next(r for r in a.regions if r.type=='WINDOW')
s=bpy.context.scene;c=s.camera;vl=bpy.context.view_layer;vl.update()
p=c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=w,y=h)
off=gpu.types.GPUOffScreen(w,h)
print(sp.shading.type,sp.shading.show_shadows,sp.shading.show_cavity,c.name,flush=True)
dt=[]
with bpy.context.temp_override(area=a,region=reg):
 for i in range(36):
  pivot=Vector((14,-20,6))
  mv=Matrix.Translation(pivot)@Matrix.Rotation(math.radians(2*i),4,'Z')@Matrix.Translation(-pivot)@c.matrix_world
  t=time.perf_counter()
  off.draw_view3d(s,vl,sp,reg,mv.inverted(),p,do_color_management=True)
  with off.bind():
   f=gpu.state.active_framebuffer_get()
   pix=f.read_color(w//2,h//2,1,1,4,0,'UBYTE')
   if i==0:print('first',list(pix.to_list()),flush=True)
  dt.append((time.perf_counter()-t)*1000)
  if i==0:
   with off.bind():
    with open(Path.cwd()/('orb_'+sys.argv[-1]+'.rgba'),'wb') as fp:fp.write(bytes(gpu.state.active_framebuffer_get().read_color(0,0,w,h,4,0,'UBYTE')))
print('RESULT',sys.argv[-1], 'warmup6=',[round(v,1) for v in dt[:6]], 'median_ms=',round(statistics.median(dt[6:]),2),'mean_ms=',round(statistics.mean(dt[6:]),2),'range_ms=',round(min(dt[6:]),2),round(max(dt[6:]),2),flush=True)
off.free()
