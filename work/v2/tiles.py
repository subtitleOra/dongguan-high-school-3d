from PIL import Image,ImageDraw
a=Image.new('RGB',(1200,6*252))
for i in range(1,18):
 im=Image.open('r%d.jpg'%i);im.thumbnail((398,248))
 x=((i-1)%3)*400;y=((i-1)//3)*252;a.paste(im,(x+(400-im.width)//2,y))
 ImageDraw.Draw(a).text((x+3,y+1),str(i),fill='white',stroke_width=2,stroke_fill='black')
a.save('review.jpg',quality=91)
