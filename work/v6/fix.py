from pathlib import Path
exec(Path('../v4/make.py').read_text('utf-8-sig').split("grain('灰麻石'")[0])
o=D.objects['东正路 · 路面与围栏']
bm=bmesh.new();bm.from_mesh(o.data)
verts=[v for v in bm.verts if abs(v.co.x-71)<.23 and -6.76<v.co.y<-4.18 and v.co.z>.13]
print('found',len(verts),[(round(v.co.x,2),round(v.co.y,2),round(v.co.z,2)) for v in verts[-16:]])
assert len(verts)==48
assert all(e.other_vert(v) in verts for v in verts for e in v.link_edges)
bmesh.ops.delete(bm,geom=verts,context='VERTS')
bm.to_mesh(o.data);bm.free()
assert not o.data.validate()
c=D.collections['22 · 两院门前街景']
g=G();B=g.box
M='奶白钢'
B(0,0,0,.383,.383,.048,'芝麻灰')
B(0,0,.048,.309,.309,.028,'灰银边')
for x in [-.119,.119]:
 for y in [-.119,.119]:g.cyl(x,y,.076,.017,.024,'铁',6)
for z,r,h,m in [(.076,.134,.097,'灰银边'),(.173,.113,.573,M),(.746,.116,.043,'铝窗'),(.789,.086,5.47,M),(6.24,.094,.057,'灰银边')]:g.cyl(0,0,z,r,h,m,24)
# Curved swan-neck bracket with an oval luminaire above the roadway
def pt(t):return (0,1.341*(1-cos(t)),6.294+1.341*sin(t))
pts=[pt(a) for a in np.linspace(0,pi/2,23)]
for i in range(22):
 a,b=np.linspace(0,pi/2,23)[i:i+2]
 for j in range(16):
  def ring(t,k):
   h=tau*k/16;r=.071-.019*t/(pi/2)
   _,y,z=pt(t)
   return (r*cos(h),y+r*sin(h)*cos(t),z-r*sin(h)*sin(t))
  g.quad(ring(a,j),ring(a,j+1),ring(b,j+1),ring(b,j),M)
rod(g,pts[-1],(0,1.996,7.635),.052,M,16)
rod(g,(0,1.89,7.635),(0,2.05,7.635),.067,'灰银边',16)
for z,r,d,h,m in [(7.579,.184,.446,.089,M),(7.668,.157,.404,.028,'灰银边'),(7.548,.155,.36,.031,'磨砂石英')]:
 g.cyl(0,2.339,z,r,h,m,32,ry=d)
ob=g.put('南门路缘 · 弧臂路灯',c,(57.47,-6.24,.15))
ob['说明']='参照 DJI 0350、0355 航拍，将穿过南梯的道路灯具改到南门旁路缘。灯高和灯臂曲率按照片估计。'
assert not ob.data.validate()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'东莞中学_精修06_流畅版.blend'),compress=True)
