"""Full flag block weights and exact all-q crossover, checked against all joint spectra."""
from fractions import Fraction as F
from pathlib import Path
import math,json,numpy as np
data=json.loads(Path(__file__).with_name('all_rank_spectrum.json').read_text())
rows=[]
for row in data['spectra']:
 q,m=row['q'],row['rank'];r=(q**(m-1)-1)//(q-1);N=m-2
 W=[];ranks=[0,0,0]
 for ix,(a,s) in enumerate(row['joint_eigenvalues']):
  w0=F(s,r*(q+1)**2);wminus=(1+(q*q-1)*w0-F(a,r))/(q+1);w1=1-w0-wminus
  assert min(w0,wminus,w1)>=0
  if ix<m:assert w1==0
  if ix==m:assert wminus==0
  W.append([w0,wminus,w1])
  if row['multiplicities']:
   for j,w in enumerate(W[-1]):
    if w:ranks[j]+=row['multiplicities'][ix]
 # image H most weight at uniform mode for nonvacuum; kernel top both CDFs dominate.
 assert all(W[1][0]>=z[0] for z in W[1:m])
 assert all(W[m][0]>=z[0] and W[m][0]+W[m][2]>=z[0]+z[2] for z in W[m:])
 if m==2:continue
 cross=q*(q-1)*r;v=F(r-1,r*(q+1));assert W[1]==[2*v,1-2*v,0] and W[m]==[v,0,1-v]
 D1=q*q+q;D2=q*q-1
 def E(D,t,w):return 2*D*t*(1-float(w))/(D+t+math.sqrt((D+t)**2-4*D*t*(1-float(w))))
 for t in [q*q/10,q*q,cross/2,cross,cross*2,cross*10]:
  e=min(E(D1,t,2*v),E(D2,t,v))
  assert abs(e-(E(D1,t,2*v) if t<=cross else E(D2,t,v)))<1e-7
  # independent numeric all blocks including dark
  vals=[t]
  for w in W[1:]:
   ids=[i for i,u in enumerate(w) if u];u=np.sqrt(np.array(w,float))
   H=np.diag([0,D1,D2])+t*(np.eye(3)-np.outer(u,u));vals.append(np.linalg.eigvalsh(H[np.ix_(ids,ids)])[0])
  assert abs(min(vals)-e)<1e-7*max(1,e)+1e-14*t,(q,m,t,e,min(vals),vals,W)
 dark=None
 if row['multiplicities']:
  frames=sum(row['multiplicities']);cells=frames*r//((q+1)**2);dark=[n*cells-u for n,u in zip([1,2*q,q*q],ranks)];assert min(dark)>=0 and sum(dark)+sum(ranks)==frames*r
 rows.append({'q':q,'rank':m,'crossover_eta_over_kappa':cross,'crossing_energy_over_kappa':q*(q-1),'balanced_gap':E(D1,q*q,2*v)/q**2,'dark_ranks':dark})
print(json.dumps({'all_rank_gap_checks':len(rows),'rows':rows},separators=(',',':')))
