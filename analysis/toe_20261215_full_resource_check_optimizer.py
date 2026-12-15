"""Optimize complete rank-100 verification using all 80 quotient vectors,
independent inner block minimization, and minimum-weight linear matroid basis."""
import itertools as it,numpy as np,json
from collections import Counter
from pathlib import Path
from toe_20261215_concat_distance9_recovery import code,sym,rank3,wt
from toe_20261215_double_round_recovery import input_data
from toe_20261215_encoded_stream_doublecat import cat
P=Path(__file__).parent
def main():
 A,C=input_data();S,reps,Q,L,weights=code()
 H=np.array(list(it.product(range(3),repeat=5)),dtype=int);groups=[H[H.sum(1)%3==i] for i in range(3)]
 rows=[]
 for q in it.product(range(3),repeat=4):
  if not any(q):continue
  h=[];cost=0
  for i in range(4):
   g=groups[q[i]];Z=g@A[5*i:5*i+5,5*i:5*i+5]%3
   for j in range(4):
    if j==i:continue
    B=A[5*i:5*i+5,5*j:5*j+5];assert np.all(B==B[0,0]);Z=(Z+B[0,0]*q[j])%3
   w=np.count_nonzero(g|Z,axis=1);k=np.argmin(w);h.extend(g[k]);cost+=int(w[k])
  h=np.array(h);assert wt(np.r_[h,h@A%3])==cost
  rows.append((cost,q,h))
 chosen=[];basis=[]
 for cost,q,h in sorted(rows,key=lambda r:r[0]):
  if rank3(np.array(basis+[q]))>len(basis):
   chosen.append((cost,q,h));basis.append(q)
   if len(basis)==4:break
 assert len(basis)==4
 Cfull=np.vstack([C[:16],*(h for _,q,h in chosen)])
 assert rank3(Cfull)==20
 def enc(a):
  n=len(a)//2;R=np.array([reps[int(x),int(z)] for x,z in zip(a[:n],a[n:])]);return np.r_[R[:,:5].ravel(),R[:,5:].ravel()]
 outer=[enc(np.r_[h,h@A%3]) for h in Cfull]
 inner=[]
 for b in range(20):
  for s in S:
   t=np.zeros((2,100),int);t[:,5*b:5*b+5]=s.reshape(2,5);inner.append(t.ravel())
 full=np.array(inner+outer);assert rank3(full)==100 and not np.any(sym(full,full))
 w=[wt(v) for v in full];hist=Counter(w);extra=[wt(v) for v in outer[-4:]]
 return {'all_80_quotient_vectors_tested':True,'quotient_min_weight_histogram':dict(Counter(r[0] for r in rows)),'optimal_basis':[{'weight':c,'quotient':q,'x':h.tolist()} for c,q,h in chosen],'complete_stabilizer_rank':100,'encoded_check_weights':dict(hist),'full_weight':sum(w),'max_check_weight':max(w),'cat_ancilla_peak':2*max(w)-1,'new_cat_audits':[cat(v,1) for v in sorted(set(extra)-{4,12,27})],'scope':'min weight basis among supplied encoded graph-generator cosets; local inner stabilizers already fixed; full independent 100-generator resource verifier, no complete noisy preparation theorem'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
