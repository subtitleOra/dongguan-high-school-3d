from PIL import Image,ImageDraw
out=Image.new('RGB',(980,760));g=ImageDraw.Draw(out)
for i,n in enumerate('lingwall oldtile ridge woodscreen whitepost tilewall greyband wooddoor slate lintel topband teaching upper skyview pale corrA flower airdeck bayD salmon jade eaves yard patina'.split()):
 im=Image.open('tex/'+n+'.jpg');im.thumbnail((244,104));x=(i%4)*245;y=(i//4)*126;out.paste(im,(x,y));g.text((x,y+104),n)
out.save('sw.jpg',quality=94)
