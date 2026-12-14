import numpy as np,cv2,torch,torch.nn.functional as F
from coords import grid
torch.set_num_threads(2)
views={k:m for k,m in np.load('views.npz').items() if m[2,2]<-.997 and m[2,3]>45 and m[2,3]<110}
print(len(views),flush=True)
def tensor(x):return torch.as_tensor(x,device='cuda',dtype=torch.float32)
cache={}
def read(k):
 if k not in cache:
  a=cv2.imread('frames/'+k)
  a=cv2.resize(a,(800,450),interpolation=cv2.INTER_AREA)
  v=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype('float32')
  h=v-cv2.GaussianBlur(v,(15,15),3)
  cache[k]=tensor(np.dstack([a,h*1.8])).permute(2,0,1).half()
 return cache[k]
def tile(x,y):
 opts=sorted(views,key=lambda k:np.linalg.norm((views[k][:2,3]-[x,y])*[.9,1.15])/(views[k][2,3]-20))
 keys=[]
 for k in opts:
  if all(np.linalg.norm(views[q][:3,3]-views[k][:3,3])>7 for q in keys):keys.append(k)
  if len(keys)==7:break
 m=tensor(np.stack([views[k] for k in keys]))
 im=torch.stack([read(k) for k in keys]).float()
 n=88
 dy,dx=torch.meshgrid(torch.arange(n,device='cuda'),torch.arange(n,device='cuda'),indexing='ij')
 pt=torch.stack([x+(dx-n//2)/4,y-(dy-n//2)/4],-1)
 def proj(z):
  z=z.expand(-1,n,n)
  pts=torch.cat([pt.expand(len(z),-1,-1,-1),z.unsqueeze(-1)],-1).reshape(-1,3)
  uv=(pts[None]-m[:,None,:3,3])@m[:,:3,:3].transpose(1,2)
  uv=uv[:,:,:2]/uv[:,:,2:]
  uv=uv*(1+.01078*(uv**2).sum(-1,True))*tensor([1146.2/800,1146.2/450])
  valid=(uv.abs().amax(-1)<.994)
  uv=uv.reshape(len(keys),-1,n,2)
  res=F.grid_sample(im,uv,align_corners=False).reshape(len(keys),4,len(z),n,n)
  return res,valid.reshape(len(keys),len(z),n,n)
 z=torch.arange(-1.,45.,.5,device='cuda')[:,None,None]
 v,good=proj(z)
 dif=(v-v[:1]).abs().mean(1)[1:]
 err=F.avg_pool2d(dif.clamp_max(45),5,1,2)+60*(~good[1:]).float()
 loss=err.topk(3,dim=0,largest=False).values.mean(0)+z.abs()*.014
 loss=F.avg_pool2d(loss,5,1,2)
 h=z[:,0,0][loss.argmin(0)]
 h=cv2.medianBlur(h.cpu().numpy(),5)
 v,g=proj(tensor(h)[None])
 b=v[0,:3,0].permute(1,2,0).cpu().numpy().clip(0,255).astype('uint8')
 return h[4:-4,4:-4],b[4:-4,4:-4]
a=np.zeros((1440,1200,3),np.uint8);z=np.zeros(a.shape[:2],np.float32)
for j,y in enumerate(range(150,-200,-20)):
 for i,x in enumerate(range(-130,160,20)):
  s=np.s_[j*80:j*80+80,i*80:i*80+80]
  z[s],a[s]=tile(x,y)
 print(j,flush=True)
np.save('h.npy',z);cv2.imwrite('ortho.jpg',a)
for i,(lo,hi) in enumerate([(0,620),(600,1440)]):
 grid(a[lo:hi].copy(),'region'+str(i),140,160-lo/4,4)
grid(cv2.applyColorMap((np.clip(z,0,44)*5.7).astype(np.uint8),cv2.COLORMAP_TURBO),'height',140,160,4)
