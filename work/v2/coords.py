import cv2,numpy as np
a=cv2.imread('v18_3.jpg')
# baseline 4.02 px/m 
def grid(a,name,x,y,p):
 for i in range(0,a.shape[1],int(10*p)):
  for j in range(0,a.shape[0],int(10*p)):
   cv2.drawMarker(a,(i,j),(35,255,230),0,6,1)
   if i%(20*p)==0 and j%(20*p)==0:
    cv2.putText(a,'%d,%d'%(i/p-x,y-j/p),(i+2,j+4),0,.34,(0,0,0),2)
    cv2.putText(a,'%d,%d'%(i/p-x,y-j/p),(i+2,j+4),0,.34,(35,255,230),1)
 cv2.imwrite(name+'.jpg',a)
M=cv2.getRotationMatrix2D((929,749),187.55,5/4.02);M[:,2]+=[700-929,450-749]
if __name__=='__main__':
 b=cv2.warpAffine(a,M,(1600,1450));grid(b,'map',140,90,5)
