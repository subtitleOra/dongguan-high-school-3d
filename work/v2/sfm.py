import torch,numpy as np,pycolmap as p,os
from pathlib import Path
torch.set_num_threads(3)
db=p.Database.open('school.db')
imgs=sorted(db.read_all_images(),key=lambda im:im.name)
n=len(imgs)
D=[];idx=[]
for im in imgs:
 k=db.read_keypoints(im.image_id)
 s=np.argsort(-np.linalg.norm(k[:,2:],axis=-1))[:3200].copy()
 idx.append(s)
 D.append(torch.nn.functional.normalize(torch.tensor(db.read_descriptors(im.image_id).data[s],device='cuda',dtype=torch.float32)).half())
print('data',n,flush=True)
R=torch.stack([torch.nn.functional.pad(x[:384],(0,0,0,max(0,384-len(x)))) for x in D])
S=[]
for i in range(n):
 v=(R[i]@R.transpose(1,2)).amax(2)
 S.append((v-.82).clamp_min(0).float().square().sum(dim=1))
S=torch.stack(S);S=S+S.T
pairs=set()
for i,L in enumerate(S.topk(19).indices.cpu().tolist()):
 for j in L+list(range(max(0,i-3),i)):
  if i!=j:pairs.add(tuple(sorted((i,j))))
print('pairs',len(pairs),flush=True)
with open('pairs.txt','w') as f:
 for e,(i,j) in enumerate(sorted(pairs)):
  if e%500==0: print(e,flush=True)
  if min(len(D[i]),len(D[j]))<16:continue
  a=D[i]@D[j].T
  val,best=a.max(1)
  back=a.argmax(0)
  a.scatter_(1,best[:,None],0)
  b=torch.where((back[best]==torch.arange(len(best),device='cuda')) & ((1-val)<.69*(1-a.amax(1))))[0]
  if len(b)<18:continue
  matches=np.stack((idx[i][b.cpu().numpy()],idx[j][best[b].cpu().numpy()]),1).astype(np.uint32)
  I,J=imgs[i],imgs[j]
  if not db.exists_matches(I.image_id,J.image_id):db.write_matches(I.image_id,J.image_id,matches)
  print(I.name,J.name,file=f)
db.close()
print('verify',flush=True)
p.verify_matches('school.db','pairs.txt')
print('map',flush=True)
os.makedirs('model',exist_ok=True)
o=p.GlobalPipelineOptions(num_threads=12,min_num_matches=30,min_model_size=8)
o.mapper.global_positioning.use_gpu=False
o.mapper.bundle_adjustment.ceres.use_gpu=False
o.mapper.ba_num_iterations=2
res=p.global_mapping('school.db','frames','model',o)
for a,b in res.items():print(a,b.summary())
