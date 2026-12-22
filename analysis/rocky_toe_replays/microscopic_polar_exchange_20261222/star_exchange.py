"""Rank-uniform polar exchange from identical flag-auxiliary incidence couplings."""
from fractions import Fraction as F
from pathlib import Path
import json,numpy as np,math
src=json.loads(Path(__file__).with_name('all_rank_spectrum.json').read_text())
out=[]
for z in src['spectra']:
 if z['q']!=2 or not z['multiplicities'] or z['rank']<3:continue
 m=z['rank'];r=2**(m-1)-1;N=sum(z['multiplicities'])*r;C=N//9;M=N//r;tri=6*C
 active=[0]*3;vals=[];R=[4,-2,1]
 for (a,s),mult in zip(z['joint_eigenvalues'],z['multiplicities']):
  w0=F(s,9*r);wm=(1+3*w0-F(a,r))/3;w=[w0,wm,1-w0-wm]
  assert all(x>=0 for x in w)
  ids=[i for i,x in enumerate(w) if x]
  for i in ids:active[i]+=mult
  tri_ids=[i for i in ids if R[i]+2]
  n=len(ids);p=len(tri_ids);H=np.diag([3.]*n+[3.]*p+[float(r)])
  for i,j in enumerate(tri_ids):
   k=ids.index(j);H[k,n+i]=H[n+i,k]=-math.sqrt(R[j]+2)
  for i,j in enumerate(ids):H[i,n+p]=H[n+p,i]=-math.sqrt(r*float(w[j]))
  E=np.linalg.eigvalsh(H);vals.extend((float(e),mult,a,s) for e in E)
 dark=[d*C-u for d,u in zip([1,4,4],active)]
 assert min(dark)>=0
 for i,n in enumerate(dark):
  if R[i]+2:vals.extend([(3-math.sqrt(R[i]+2),n,'dark',R[i]),(3+math.sqrt(R[i]+2),n,'dark',R[i])])
  else:vals.append((3.,n,'dark',R[i]))
 # dark triangle center modes (one redundancy per rook cell)
 vals.append((3.,C,'aux_dark',None))
 vals=[v for v in vals if v[1]]
 assert sum(n for e,n,a,s in vals)==N+M+tri
 assert sum(n for e,n,a,s in vals if abs(e)<1e-8)==1
 gap=min(e for e,n,a,s in vals if e>1e-8)
 g=1-math.sqrt(2*(r-1)/(3*r))
 assert gap>=g/3-1e-8
 # gap polynomial from image-H first nonuniform mode
 assert abs(gap**4-(r+9)*gap**3+(8*r+21)*gap**2-(15*r+9)*gap+2*r+4)<1e-8*max(1,r)
 cand=[v for v in vals if abs(v[0]-gap)<1e-8]
 out.append({'rank':m,'flag_count':N,'centers':M+tri,'full_states':N+M+tri,'dark_ranks':dark,'gap':gap,'lower_bound':g/3,'gap_sectors':cand})
print(json.dumps({'ranks':out,'uniform_lower_bound':(1-math.sqrt(2/3))/3},indent=2))
