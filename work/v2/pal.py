def shade(n,color,src=None,w=2,h=2,intensity=.73,bump=.25,rough=.63,metal=0,noise=0,ofs=(0,0,0)):
 m=material(n,color,rough,metal,noise)
 if src:texture(n,src,w,h,intensity,bump,.019,off=ofs)
 return m
shade('马赛克白砖','efece6','tilewall',4.84,2.82,.57,.35,.39)
shade('灰条','a6a6a2','greyband',5.5,.473,.86,.15)
shade('外墙瓷片','eaece8','tilewall',4.5,2.63,.37,.28,.47)
shade('主楼石面','dad6cd','lintel',73,1.83,.94,.19)
shade('主楼顶窗','324352','topband',84,3.27,.88,.013,.21,.26,ofs=(.033,0,-.49))
shade('透光幕窗','375060','upper',94,3.18,.87,.014,.15,.23,ofs=(0,0,-.46))
shade('粉釉面砖','c3a39b','pale',18,5.97,.94,.23,.58)
shade('红陶条砖','b18173','salmon',34,2.5,.87,.18)
shade('窗洞内侧','584948','corrA',37.35,1.45,.87,0,.74)
shade('承重墙','847371','lingwall',14,3.6,.82,.45,.9,ofs=(.2,0,.02))
shade('小青瓦','347269','jade',4.19,7.3,.91,.5,.47)
shade('水磨石','b4ada3','flat',5,5,.24,.06,.29,0,6.3)
shade('柚木门','845338','wooddoor',1.94,4.53,.43,.26,.51)
shade('铝合金','b6b5af',rough=.245,metal=.81)
shade('不锈钢','dad8d3',rough=.196,metal=.92)
shade('褐铝','9c795f',rough=.44,metal=.39)
shade('灰铝','54606a',rough=.29,metal=.52)
shade('百叶','c79a74','woodscreen',.84,3.84,.76,.25)
shade('深红','73352e',rough=.64)
shade('白铁','e6e1d9',rough=.39,metal=.32)
shade('青石砖','797476','slate',3.66,4.44,.63,.36)
shade('老水泥','ada9a0','patina',20.4,14,.54,.28)
shade('六角砖','c1bcb3','yard',3.1,3,.8,.35)
shade('云石','f2efed','white',8,2.4,.27,.24,.52)
for n,s in [('铁',.73),('框',.41),('钛银',.71),('木面',.08),('白地',.04)]:
 b=mat[n].node_tree.nodes.get('Principled BSDF');b.inputs['Metallic'].default_value=s;b.inputs['Roughness'].default_value=.36
def facepic(name,key,col,blend,rough=.68):
 m=material(name,col,rough)
 texture(name,key,1,1,blend,.1,.013,'UV')
 return m
facepic('灰瓦滴水','ridge','545455',.91)
facepic('老瓦面','oldtile','985947',.96)
facepic('旧绿瓦檐','eaves','456347',.94)
facepic('D 外立面','bayD','796f6d',.98,.43)
facepic('生活阳台','corrA','817778',.83)
facepic('廊墙岁月','flower','d6dedf',.72)
facepic('设备层','airdeck','82786e',.82)
facepic('石铺广场','court','b9b0a5',.94)
facepic('青瓦投影','historic','346760',.84)
class Panels(G):
 def __init__(self):
  super().__init__();self.coords=[]
 def skin(self,p,m,u0=0,v0=0,u1=1,v1=1):
  self.add(p,[(0,1,2,3)],m);self.coords.extend([(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
 def mesh(self,n):
  me=super().mesh(n);uv=me.uv_layers.new();uv.data.foreach_set('uv',np.array(self.coords,dtype=np.float32).ravel());return me
def rod(g,p,q,r,m,n=8):
 p,q=Vector(p),Vector(q);v=q-p
 if v.length<.0001:return
 rot=v.to_track_quat('Z','Y').to_matrix()
 g.add([tuple(t+rot@Vector((r*cos(2*pi*i/n),r*sin(2*pi*i/n),0))) for t in (p,q) for i in range(n)],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(reversed(range(n))),tuple(range(n,2*n))],m)
def edgeRounded(o,w=.007):
 b=o.modifiers.new('细部圆角','BEVEL');b.width=w;b.segments=2;b.limit_method='ANGLE';b.harden_normals=True
 return o


