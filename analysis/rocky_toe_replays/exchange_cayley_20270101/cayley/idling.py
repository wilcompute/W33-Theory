"""Clock-readout amplification versus reciprocal parent gap."""
from pathlib import Path
import json,numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import eigsh
from exchange import group
def calc():
 _,seqs=group();L=len(seqs[0][1]);v0=1+len(seqs)*(L-1)
 base=json.loads(Path(__file__).with_name('exchange.json').read_text())['clock']
 co=np.array(base['chart_readout_coefficients']);n=np.ones(8)/np.sqrt(8);I=np.eye(8)
 results=[]
 # On each parity spinor sector the lift is unitarily the native signed-chart
 # permutation rep: gamma_i applied to the opposite fixed spinor is an ON basis.
 for K in [0,10,50,200]:
  for topology in ['chain','star']:
   v=v0+K;H=lil_matrix((8*v,8*v),dtype=float)
   def put(a,b,M):H[8*a:8*(a+1),8*b:8*(b+1)]+=M
   def edge(a,b,U):
    put(a,a,I);put(b,b,I);put(a,b,-U.T);put(b,a,-U)
   j=1
   for g,seq in seqs:
    a=0
    for k in range(L):
     b=0 if k==L-1 else j
     if b:j+=1
     U=np.eye(8)[:,list(g)] if b==0 else I
     edge(a,b,U);a=b
   for k in range(K):
    edge(0 if topology=='star'or k==0 else j-1,j,I);j+=1
   assert j==v
   vals=np.sort(eigsh(H.tocsr(),k=4,sigma=-1e-5,which='LM',return_eigenvectors=False))
   assert abs(vals[0])<1e-9 and vals[1]>0
   # Trial anchor state orthogonal to invariant uniform chart direction:
   # harmonic interpolate loop interiors and extend constantly over idle branch.
   upper=16/L/(K+1);assert vals[1]<upper
   a=(v0*co+K*n)/v
   if K==0:assert abs(vals[1]-base['full_gap'])<1e-9
   results.append(dict(idle=K,topology=topology,clock_positions=v,gap=float(vals[1]),gap_upper_trial=upper,
      idle_or_anchor_probability=(K+1)/v,bare_matched_transfer=float(a@a),bare_uniform=float(a@n)))
 return results
if __name__=='__main__':
 a=calc();Path(__file__).with_suffix('.json').write_text(json.dumps(a,indent=2)+'\n',encoding='utf-8');print(a)
