import pycolmap as p
from pathlib import Path
import cv2
o=p.ImageReaderOptions(camera_model='SIMPLE_RADIAL',camera_params='1105,800,450,0')
f=p.FeatureExtractionOptions(num_threads=10)
f.sift.max_num_features=3600
f.sift.first_octave=0
for j in ['last','v18_3','v9_0']:
 cv2.imwrite(f'frames/{j}.jpg',cv2.resize(cv2.imread(j+'.jpg'),(1600,900)))
files=sorted(x.name for x in Path('frames').glob('*.jpg') if x.name[:2] not in ['10','11','16','17','19','20','21'])
print(len(files),flush=True)
p.extract_features('school.db','frames',files,p.CameraMode.SINGLE,o,f,p.Device.cpu)
