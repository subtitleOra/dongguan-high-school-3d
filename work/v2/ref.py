from survey import *
for i,v in enumerate(sorted(root.glob('*.jpg'))):
 if i==4:continue
 a=Image.open(v);a.thumbnail((1200,840));a.save('photo%d.jpg'%i,quality=94)

