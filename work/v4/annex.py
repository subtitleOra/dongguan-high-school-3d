# Rectified photo coordinates, raised white stone mural
m=material('航拍投影 · 体育浮雕及雨棚','c4bfb8',.64)
nt=m.node_tree;img=D.images.load(str(Path.cwd()/'entrySource.jpg'));img.pack();img.name='体育馆侧面环绕 · 西门原片约3秒'
node=nt.nodes.new('ShaderNodeTexImage');node.image=img;node.location=(-490,60)
bs=nt.nodes.get('Principled BSDF');nt.links.new(node.outputs[0],bs.inputs['Base Color'])
nt.links.new(node.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.295
for key,uv in np.load('relief.npz').items():
 g=G()
 def loc(x,y):
  t=x/325;v=y/49;l=uv[y,x,2]
  if key=='wall':return (-34.596-.091*l,13.181-26.362*t,3.727-3.156*v)
  if key=='top':return (-24.53-10.04*v,7.96-15.92*t,13.843)
  return (-35.023-l*.059,(13.96 if key=='left' else -13.96)+.749-1.498*t,4.525-4.359*v)
 g.add([loc(x,y) for y in range(50) for x in range(326)],[(a,a+326,a+327,a+1) for y in range(49)for x in range(325) for a in [y*326+x]],m.name)
 me=g.mesh('航拍浮雕 · '+key);layer=me.uv_layers.new()
 ix=np.empty(len(me.loops),dtype=np.int32);me.loops.foreach_get('vertex_index',ix)
 layer.data.foreach_set('uv',uv[:,:,:2].reshape(-1,2)[ix].astype('f').ravel())
 put(me,{'wall':'体育浮雕 · 影像辅助浅浮雕','top':'西门雨棚 · 实拍风化面','left':'照壁北柱','right':'照壁南柱'}[key],gx,org)
# pool annex: preserve pool and replace side walls
cut('泳池附馆 · 泳道推定',lambda x,y,z:z>.53 or abs(x-97)>17.24 or abs(y+151)>12.37)
g=G();B=g.box
B(97,-154.4,.11,32.848,19.77,.215,'瓷砖')
for s in [-1,1]:
 B(97,-154.4+9.877*s,.09,32.718,.239,12.52,'瓷砖')
 B(97+16.369*s,-154.4,.096,.231,19.91,12.55,'瓷砖')
 for i in range(5):
  B(97+16.49*s,-146.47-i*3.92,5.13,.048,2.62,.957,'玻璃')
 for j in range(27):
  B(97+(j-13)*1.096,-154.4+10.041*s,4.17,1.029,.082,6.49,'湖绿中空玻璃')
B(97,-154.4,12.614,32.996,20.06,.246,'檐口灰板')
for i in range(64):
 x=80.698+i*.518;B(x,-154.4,12.859,.044,20.12,.096,'灰银边')
for s in [-1,1]:
 B(97+16.396*s,-154.4,12.73,.197,20.21,.416,'瓷砖')
 B(97,-154.4+s*9.983,12.758,32.79,.258,.316,'瓷砖')
# round annex west wall
g.cyl(81.91,-150.191,.067,6.118,11.881,'瓷砖',48,ry=7.891)
g.cyl(81.91,-150.191,11.952,5.995,.077,'沥青',48,ry=7.777)
for j in range(17):
 a=-1.49+j*.184;x=81.91-6.13*cos(a);y=-150.191+7.904*sin(a)
 B(x,y,11.16,.18,1.136,.673,'框',-a)
 if j%2:B(x,y,4.123,.186,.678,5.32,'湖绿中空玻璃',-a)
 B(x,y,11.955,.218,1.465,.188,'石柱',-a)
for j in range(3):
 x=78.149+.63*j;y=-149.033-j*1.714
 g.cyl(x,y,12.03,.456,1.152,'镜面钢')
 for h in [12.13,12.77,13.11]:g.cyl(x,y,h,.468,.038,'铁')
 unit(g,x+.922,y,12.031)
B(79.134,-159.2,.083,3.5,7.266,11.677,'瓷砖')
for j in range(6):B(77.327,-156.27-j*1.134,7.53,.069,.596,.77,'玻璃')
B(79.213,-165.954,.096,4.792,6.58,14.787,'瓷砖')
B(79.213,-165.954,14.902,4.58,6.44,.067,'露台风化石')
B(76.785,-165.8,2.39,.095,4.923,11.027,'湖绿中空玻璃')
for j in range(14):B(76.727,-165.8,2.44+j*.832,.072,4.966,.032,'铁')
for j in range(7):B(76.707,-167.91+j*.703,2.414,.068,.039,11.03,'铁')
B(87.89,-167.57,.123,13.436,6.516,12.239,'暖釉')
for x in [84.36,89.99]:
 g.cyl(x,-167.361,12.31,2.113,1.74,'灰墙',27)
 g.arc(x,-167.36,14.055,1.867,.221,.094,'钛银')
for i in range(3):
 x=83.042+i*4.482
 for y in [-164.23,-170.72]:
  close_edges(g,lambda a:(x+2.242*cos(a),y,14.003+1.011*sin(a)),np.linspace(0,pi,17),'瓷砖',.283,.276)
  B(x-2.237,y,12.311,.168,.224,1.94,'白铝')
 for j in range(3):B(x-2.225+1.489*j,-167.482,14.079+(.861 if j else 0),.203,6.547,.212,'白铝')
g.put('南侧附馆 · 弧形窄窗、设备台、格栅塔楼和三联拱架',gx)
# entry lanterns and central guide rails
g=G();B=g.box
for k in [-1,1]:
 for h in [13.91,13.98]:B(-34.34,5.47*k,h,.28,.562,.12,'框')
 for j in range(3):B(-32.54,7.46*k,13.78+j*.13,.304,.159,.12,'钛银')
 for j in range(4):
  y=(24.4+j*3.016)*k
  B(-28.04,y,4.74,.049,.106,.215,'铁')
 for j in range(4):
  x=-21.16+j*3.44
  B(x,32.64*k,3.82,.181,.181,.93,'白铝')
g.put('雨棚投光灯及平台附属',gx,org)

