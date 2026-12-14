import sys
sys.path.append('../v2')
from survey import *
cap=cv2.VideoCapture(str(vs[2]))
cap.set(1,round(cap.get(5)*118));ok,f=cap.read();ref=cv2.imread('../frames/02_030.jpg')
print(f.shape,cv2.absdiff(cv2.resize(f,(1600,900),interpolation=3),ref).mean())
cv2.imwrite('0348.jpg',f,[1,97])

