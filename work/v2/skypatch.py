from survey import *
for idx,j,crops in [(25,3,[('clouds',(1,1,1078,135)),('towers',(138,139,326,230))]),(24,1,[('horizon',(361,1,848,83))])]:
 cap=cv2.VideoCapture(str(vs[idx]));cap.set(1,round(cap.get(5)*(2*j-1)));ok,frame=cap.read();cap.release()
 for name,q in crops:
  x,y,b,r=np.round(np.array(q)*frame.shape[1]/1080).astype(int)
  cv2.imwrite('tex/'+name+'.jpg',frame[y:r,x:b],[1,98])

