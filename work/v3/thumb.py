from PIL import Image,ImageDraw
import sys
a=int(sys.argv[1]);n=int(sys.argv[2]);args=sys.argv[3:]
b=int(a*.57)
out=Image.new('RGB',(n*a,((len(args)+n-1)//n)*(b+16)))
for i,p in enumerate(args):
 im=Image.open('../'+p+'.jpg'); im.thumbnail((a,b));x,y=i%n*a,i//n*(b+16);out.paste(im,(x,y));ImageDraw.Draw(out).text((x,y+b),p)
out.save('t.jpg',quality=91)
