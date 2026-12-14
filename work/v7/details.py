# recessed, stained inner faces of the south parapets
g=G();B=g.box
for j in [-1,0,1]:
 x=52.02+4.476*j
 w=4.955 if j==0 else 1.872
 z=4.811 if j==0 else 3.961
 B(x,-10.305,z,w,.235,.445,'旧屋檐')
 B(x,-10.436,z-.017,w,.047,.042,'灰银边')
 B(x,-10.424,z+.429,w,.097,.065,'白墙')
 B(x,-10.296,z+.498,w,.089,.04,'旧屋檐')
 for i in [-1,1]:
  B(x+i*(w/2-.03),-10.402,z,.057,.114,.533,'白灰剥落')
 B(x,-10.274,z+.573,w,.079,.068,'铝窗')
 for i in range(3):
  B(x+(i-1)*w*.333,-10.272,z+.43,.038,.071,.18,'灰银边')
B(41.154,-12.698,.091,4.819,6.206,.042,'梳灰砖')
B(44.202,-13.027,.099,1.491,5.566,.038,'梳灰砖')
for j in range(7):
 B(41.44,-9.645-j*.777,3.345,4.186,.042,.072,'铝窗')
g.put('南院门楣背板、横管和西棚铺装',sg)
# close cameras and named timeline bookmarks
v=D.scenes[7]
v.frame_end=56
a=D.objects[next(o.name for o in v.objects if o.name.startswith('44 ') and o.type=='CAMERA')]
p=cam('54 东正路 · 双门局部',a.location,(0,0,0),a.data.lens*2.066)
p.rotation_euler=a.rotation_euler;p.data.shift_x=(538-960)*2.066/1920;p.data.shift_y=(540-313)*2.066/1920
q=cam('55 南院 · 雨棚与展板',(50.46,-30.35,9.46),(52,-10.94,3.28),24.69)
r=cam('56 北院 · 展窗与门柱',(48.84,-8.47,5.79),(52.3,10.16,3.45),21.53)
for i,o in enumerate([p,q,r],54):v.timeline_markers.new(o.name,frame=i).camera=o
v.name='08 · 天桥、体育馆与校门 44–56'
v.frame_set(54)
notes=D.texts.new('精修07 · 双门与路灯')
notes.write('场景 08 的 54、55、56 帧分别为双门、南院和北院。主场景保留流畅视口。\n参考 DJI 0355 约 69 秒、93 秒以及 0350 俯拍。北院门柱和墙裙另参照南方+照片 https://media.nfnews.com/nfplus/ossfs/pic/xy/202504/20/683a9cdf-f23d-42e1-b025-34764cc55fae.jpg\n北院校名照片留在隐藏参考面，近景用华文行楷近似。南院街侧沿用北院题字。门高、门后设施、墙裙和树种均为估算。宣传栏图案取自航拍，无法辨认的小字未重写。')

