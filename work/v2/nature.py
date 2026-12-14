# foliage with detailed multi-scale rough crowns
random.seed(212)
for i,hue in enumerate(['374527','4f632a','304427','63762e','7f8937','33432c','465a2f','85973c']):
 m=shade('香樟叶'+str(i),hue,None,rough=.51,noise=4)
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Specular IOR Level'].default_value=.19
 bs.inputs['Sheen Weight'].default_value=.092
for i in range(4):
 shade('樟冠'+str(i),['40532d','42542b','526822','335038'][i],'canopy'+str(i%2),4.7,4.7,.82,.64,.76,0,3.11)
def canopy(i):
 g=G();g.cyl(0,0,0,.235,3.72,'树干',12);g.cyl(0,0,0,.244,1.17,'石柱',12)
 for k in range(9):
  a=k*2.399;dr=rnd(1.74,3.275)
  tip=(dr*cos(a),dr*sin(a),rnd(4.1,6.8));trunk=(.45*tip[0],.45*tip[1],rnd(3.56,4.53))
  rod(g,(0,0,rnd(2.1,3.1)),trunk,.136,'树干');rod(g,trunk,tip,.093,'树干')
  for t in range(4):
   x,y,z=tip[0]+rnd(-1.16,1.16),tip[1]+rnd(-1.16,1.16),tip[2]+rnd(.41,1.61)
   rod(g,tip,(x,y,z),.043,'树干',6)
   r=rnd(1.06,1.85);h=r*rnd(.86,1.24)
   v=[];f=[]
   for j in range(10):
    b=(j+.03)/9.06*pi-pi/2
    for l in range(16):
     th=2*pi*(l+.5*(j%2))/16;d=rnd(.72,1.001)
     v.append((x+r*cos(th)*cos(b)*d,y+r*sin(th)*cos(b)*d,z+h*sin(b)*d))
     if j:
      n=j*16+l;u=j*16+(l+1)%16
      f.extend([(n-16,u-16,u),(u,n,n-16)])
   g.add(v,f,'樟冠'+str(i%4))
   for j in range(192):
    u=rnd(-1,1);t0=rnd(0,2*pi);r0=(1-u*u)**.5;d=rnd(.85,1.17)
    X=x+r*cos(t0)*r0*d;Y=y+r*sin(t0)*r0*d;Z=z+h*u*d
    hue=random.choice([[0,1,2,5],[0,3,4,1],[1,4,7,3],[0,2,6,5]][i%4])
    for l in range(5):
     a=t0+l*2.4;w=rnd(.13,.253);u1=w*cos(a);v1=w*sin(a);dz=rnd(-.167,.155)
     g.quad((X,Y,Z),(X+.48*u1-.233*v1,Y+.48*v1+.233*u1,Z+.5*dz+.011),(X+u1,Y+v1,Z+dz),(X+.51*u1+.238*v1,Y+.51*v1-.238*u1,Z+.5*dz-.008),'香樟叶'+str(hue))
 return g.mesh('香樟枝叶 · '+str(i))
tms=[canopy(i) for i in range(4)]
for o in list(coll(trees).objects):
 if o.name.startswith('乔木'):
  x,y,z=o.location
  if (-78<x<-53 and 96<y<112) or (59<x<61 and -68<y<-16):
   bpy.data.objects.remove(o,do_unlink=True);continue
  o.data=random.choice(tms)
  if 56<x<59 and 10<y<21:o.scale*=.69
  if -46<x<-25 and 69<y<94:o.scale*=.92
for x,y,h in [(-76.9,94.3,6.2),(-40,87,11),(-48.7,104,4.5),(-77,-115,8),(-98,-110,11),(11,11,13),(79,-14,12.2),(55.4,13,11),(38,14,11.2),(89,77.2,10),(90,90,10),(86,96,9),(-93,-12,10),(-103,-38,9),(-93,-49,9)]:
 o=put(random.choice(tms),'乔木 · 照片补植',trees,(x,y,.13),rnd(0,6.28));o.scale=(h/10,h/10,h/9.3)
for me in tm:
 if not me.users:bpy.data.meshes.remove(me)

