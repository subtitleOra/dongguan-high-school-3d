photos={}
def photo(key):
 if key not in photos:
  im=bpy.data.images.load(str(root/('tex/'+key+'.jpg')));im.pack();photos[key]=im
 return photos[key]
def texture(n,key,w,h,part=.76,bump=.13,dist=.035,mode='BOX',off=(0,0,0)):
 m=mat[n];nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 def node(t,x,y):
  a=nt.nodes.new('ShaderNode'+t);a.location=(x,y);return a
 link=nt.links.new
 tc=node('TexCoord',-1320,-300)
 tex=node('TexImage',-760,-300);tex.image=photo(key)
 if mode=='UV':link(tc.outputs['UV'],tex.inputs[0])
 else:
  mp=node('Mapping',-1030,-300);mp.inputs['Scale'].default_value=(1/w,1/h,1/h);mp.inputs['Location'].default_value=off
  link(tc.outputs['Object'],mp.inputs[0]);link(mp.outputs[0],tex.inputs[0])
  tex.projection='BOX';tex.projection_blend=.07
 mix=node('MixRGB',-335,-234);mix.inputs[0].default_value=part
 inp=bs.inputs['Base Color']
 if inp.is_linked:link(inp.links[0].from_socket,mix.inputs[1])
 else:mix.inputs[1].default_value=m.diffuse_color
 link(tex.outputs[0],mix.inputs[2]);link(mix.outputs[0],inp)
 if bump:
  bu=node('Bump',-285,-523);bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=dist;link(tex.outputs[0],bu.inputs['Height']);link(bu.outputs[0],bs.inputs['Normal'])
def tiled(n,w,h,strength=.44):
 m=mat[n];nt=m.node_tree;bs=nt.nodes.get('Principled BSDF');l=nt.links.new;nodes=nt.nodes
 t=nodes.new('ShaderNodeTexCoord');t.location=(-1350,640);br=nodes.new('ShaderNodeTexBrick');br.location=(-672,692)
 br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=min(.004,w*.017)
 br.inputs['Mortar Smooth'].default_value=.02;br.inputs['Brick Width'].default_value=w;br.inputs['Row Height'].default_value=h;br.offset=0
 br.inputs['Color1'].default_value=m.diffuse_color;br.inputs['Color2'].default_value=tuple(i*.92 for i in m.diffuse_color)
 br.inputs['Mortar'].default_value=(.21,.212,.21,1)
 if n in ['瓷砖','白墙']:
  k=nodes.new('ShaderNodeVectorRotate');k.location=(-890,689);k.inputs['Axis'].default_value=(1,0,0);k.inputs['Angle'].default_value=-pi/2;l(t.outputs['Object'],k.inputs[0]);l(k.outputs[0],br.inputs[0])
 else:l(t.outputs['Object'],br.inputs[0])
 mix=nodes.new('ShaderNodeMixRGB');mix.location=(-286,655);mix.inputs[0].default_value=strength
 inp=bs.inputs['Base Color']
 if inp.is_linked:l(inp.links[0].from_socket,mix.inputs[1])
 else:mix.inputs[1].default_value=m.diffuse_color
 l(br.outputs[0],mix.inputs[2]);l(mix.outputs[0],inp)
 bu=nodes.new('ShaderNodeBump');bu.location=(-300,390);bu.inputs['Strength'].default_value=.22;bu.inputs['Distance'].default_value=.004;l(br.outputs[1],bu.inputs['Height']);l(bu.outputs[0],bs.inputs['Normal'])
for k,col in [('球场','33824f'),('操场草色','267737'),('旧广场','958f85'),('粉砖','cb9587'),('宿舍外窗','7e7775'),('飘带','d5d3cb'),('窗墙','294154'),('天台白砖','e1e0d8'),('银板','a1a7ad'),('宿舍集热器','424854'),('教学楼面','e9e9e5'),('马赛克','c3c5bf'),('木纹','ce9859')]:material(k,col)
texture('铺石','plaza',9.5,8.7,.8,.23,.045)
texture('屋面','flat',22,5.7,.84,.34,.052)
texture('瓦','historic',4,8,.78,.42,.086)
texture('飘带','cement',15,1.8,.83,.19)
texture('白墙','cement',12,1.4,.41)
texture('粉墙','red',9,.8,.82)
texture('玻璃','win',71,2.43,.69,.03)
texture('窗墙','win',109,3.39,.97,.055,mode='BOX',off=(.01,0,-.22))
texture('宿舍外窗','outer',12.45,16.6,.97,.11,.082,off=(.02,0,-4.3/16.6))
texture('旧广场','oldcourt',52,41,.88,.27,.028,off=(-16/52,-61/41,0))
texture('操场草色','grass',16,10,.91,.28)
texture('绿茵','grass',14,9,.86,.23)
texture('翠','paint',6,6,.095,.09)
texture('跑道','run',3,7,.65,.24)
texture('银板','aluminium',13,4,.56,.17,.023)
texture('天台白砖','white',37,4.2,.93,.18)
texture('钛银','aluminium',15,5,.48,.18,.026)
texture('瓷砖','white',22,1.85,.49,.1)
texture('宿舍集热器','collector',36,7,.92,.12)
tiled('白地',.6,.6,.69);tiled('瓷砖',.099,.099,.38);tiled('石柱',.51,.32,.29)
tiled('木地板',1.86,.133,.55)
# wood fibres
for n in ['木','木面','木地板']:
 m=mat[n];nt=m.node_tree;bs=nt.nodes.get('Principled BSDF');t=nt.nodes.new('ShaderNodeTexCoord');t.location=(-1470,-690);v=nt.nodes.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(25,2,7);v.location=(-1180,-670)
 l=nt.links.new;l(t.outputs['Object'],v.inputs[0]);a=nt.nodes.new('ShaderNodeTexNoise');a.location=(-881,-675);a.inputs['Scale'].default_value=3.1;a.inputs['Detail'].default_value=3.4;l(v.outputs[0],a.inputs[0])
 r=nt.nodes.new('ShaderNodeValToRGB');r.location=(-570,-686)
 for i,u in enumerate([.32,.68]):
  e=r.color_ramp.elements[i];e.position=u;e.color=tuple(q*(.52 if i==0 else 1.08) for q in m.diffuse_color[:3])+(1,)
 l(a.outputs[0],r.inputs[0])
 if n!='木地板':l(r.outputs[0],bs.inputs['Base Color'])
 else:
  u=nt.nodes.new('ShaderNodeMixRGB');u.location=(-210,-599);u.inputs[0].default_value=.37;l(bs.inputs[0].links[0].from_socket,u.inputs[1]);l(r.outputs[0],u.inputs[2]);l(u.outputs[0],bs.inputs[0])


