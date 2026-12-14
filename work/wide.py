from pathlib import Path
src=Path('dense.py').read_text('utf-8-sig').split('a=np.zeros((1440')[0];exec(src)
a=np.zeros((1680,1520,3),np.uint8);z=np.zeros(a.shape[:2],np.float32)
for j,y in enumerate(range(170,-240,-20)):
 for i,x in enumerate(range(-170,200,20)):
  s=np.s_[j*80:j*80+80,i*80:i*80+80]
  z[s],a[s]=tile(x,y)
 print(j,flush=True)
np.save('hz.npy',z);cv2.imwrite('orthoz.jpg',a, [1,98])
grid(a,'wide',180,180,4)
