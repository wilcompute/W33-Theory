"""Verified cat syndrome recovery: exhaustive one-fault and exact cross-check
two-fault sample on two rounds, including graph-equivalent error accounting.
"""
import numpy as np,json,itertools as it
from pathlib import Path
from collections import Counter
P=Path(__file__).parent
def input_data():
 A=np.array(json.loads((P/'toe_20261215_coherent_stream_gauge_results.json').read_text())['emitter']['adjacency'],dtype=int)%3
 C=np.array(json.loads((P/'toe_20261215_w33_hankel_verifier_results.json').read_text())['verifier']['check_x'],dtype=int)
 return A,C
def faults(A,h):
 z=A@h%3;ids=np.flatnonzero((h!=0)|(z!=0));w=len(ids);N=20+2*w-1
 cat=list(range(20,20+w));ver=list(range(20+w,N));ops=[]
 for j in cat+ver:ops.append(('prep',(j,),None))
 ops.append(('F',(cat[0],),None))
 for j in cat[1:]:ops.append(('SUM',(cat[0],j),1))
 for j,v in zip(cat[1:],ver):ops.append(('SUM',(cat[0],v),1));ops.append(('SUM',(j,v),2))
 for j,i in zip(cat,ids):ops.append(('CP',(j,int(i)),(int(h[i]),int(z[i]))))
 for j in cat:ops.append(('measureX',(j,),None))
 for j in ver:ops.append(('measureZ',(j,),None))
 def prop(x,z,g):
  typ,us,p=g;a=us[0]
  if typ=='F':x[a],z[a]=-z[a]%3,x[a]
  if typ=='SUM':
   b=us[1];x[b]=(x[b]+p*x[a])%3;z[a]=(z[a]-p*z[b])%3
  if typ=='CP':
   b=us[1];u,v=p;z[a]=(z[a]+v*x[b]-u*z[b])%3;x[b]=(x[b]+u*x[a])%3;z[b]=(z[b]+v*x[a])%3
 out=Counter();cat_reject=0
 for l,g in enumerate(ops):
  typ,us,p=g
  if typ.startswith('measure'):fs=[(0,1),(0,2)] if typ=='measureX' else [(1,0),(2,0)]
  else:fs=[q for q in it.product(range(3),repeat=2*len(us)) if any(q)]
  for f in fs:
   x=np.zeros(N,int);z=np.zeros(N,int)
   for j,a in enumerate(us):x[a],z[a]=f[2*j:2*j+2]
   for op in ops[l+1:]:prop(x,z,op)
   if np.any(x[ver]):cat_reject+=1;continue
   e=(z[:20]-A@x[:20])%3;m=int(-z[cat].sum()%3)
   out[tuple(e),m]+=1
 return out,cat_reject
def main():
 A,C=input_data();local=C[:16];records=[faults(A,h) for h in C]
 zero=(0,)*20
 # Ideal local decoder applied independently block by block.
 dec=[]
 for b in range(4):
  d={(0,)*4:np.zeros(20,int)}
  for i in range(5*b,5*b+5):
   for x,z in it.product(range(3),repeat=2):
    if not(x or z):continue
    e=-x*A[:,i].copy();e[i]+=z;e%=3
    s=tuple(local[4*b:4*b+4]@e%3);assert s not in d;d[s]=e
  assert len(d)==41;dec.append(d)
 def correct(s):
  es=[]
  for b,d in enumerate(dec):
   e=d.get(tuple(s[4*b:4*b+4]))
   if e is None:return None
   es.append(e)
  return sum(es)%3
 def classify(e):
  if not np.any(e):return 'accepted_exact'
  c=correct(local@e%3)
  return 'accepted_correctable' if c is not None and not np.any((e-c)%3) else 'accepted_bad'
 # Verification stage: a single fault earlier than recovery; ideal recovery
 # must remove every accepted nontrivial error, including previous 744.
 prior=Counter()
 for k,(r,rej) in enumerate(records):
  for (e,m),n in r.items():
   e=np.array(e)
   if m or np.any(C[k+1:]@e%3):continue
   c=correct(local@e%3)
   assert c is not None and not np.any((e-c)%3)
   prior['exact_after_recovery']+=n
   if np.any(e):prior['nontrivial_corrected']+=n
 assert prior['nontrivial_corrected']==744
 # Two local syndrome rounds, fault at one check. Measurement signs
 # calibrated to local @ graph-equivalent e. Abort if rounds disagree.
 H=np.tile(local,(2,1));R=records[:16]*2;counts=Counter();patterns=[]
 for k,(r,rej) in enumerate(R):
  counts['cat_reject']+=rej
  row=[]
  for (e,m),n in r.items():
   e=np.array(e);sy=np.zeros(32,int);sy[k]=m;sy[k+1:]=H[k+1:]@e%3
   if not np.array_equal(sy[:16],sy[16:]):counts['round_disagree']+=n
   else:
    c=correct(sy[:16])
    if c is None:counts['decoder_reject']+=n
    else:
     tag=classify((e-c)%3);counts[tag]+=n;assert tag!='accepted_bad'
   row.append((e,sy,n))
  patterns.append(row)
 # Exact two faults at distinct checks, cat-accepted subpatterns only.
 # Since all Clifford responses linear, sum impulse responses; measurement
 # errors due earlier residual data are already included in each response.
 # Compressed vectorized census on every pair of different checks.
 pair=Counter()
 for i,j in it.combinations(range(32),2):
  row1,row2=patterns[i],patterns[j]
  Ei=np.array([x[0] for x in row1]);Ej=np.array([x[0] for x in row2])
  Si=np.array([x[1] for x in row1]);Sj=np.array([x[1] for x in row2])
  Wi=np.array([x[2] for x in row1],dtype=np.int64);Wj=np.array([x[2] for x in row2],dtype=np.int64)
  weights=Wi[:,None]*Wj[None,:];S=(Si[:,None,:]+Sj[None,:,:])%3
  ok=np.all(S[:,:,:16]==S[:,:,16:],axis=2)
  pair['round_disagree']+=int(weights[~ok].sum())
  a,b=np.nonzero(ok)
  for ai,bi in zip(a,b):
   n=int(weights[ai,bi]);c=correct(S[ai,bi,:16])
   if c is None:pair['decoder_reject']+=n;continue
   tag=classify((Ei[ai]+Ej[bi]-c)%3);pair[tag]+=n
  # Include all pairs with at least one cat-rejected individual fault.
  # Cat X outcomes unaffected by a preexisting data Pauli; different
  # cat preparations are fresh, so these pairs always reject.
  ti=int(Wi.sum());tj=int(Wj.sum())
  pair['cat_reject']+=(ti+R[i][1])*(tj+R[j][1])-ti*tj
 out={'prior_verifier_faults':dict(prior),'one_recovery_fault':dict(counts),'one_total':sum(counts.values()),'two_distinct_check_faults':dict(pair),'two_total':sum(pair.values()),'unique_cat_accepted_patterns_per_check':[len(r) for r,rej in records[:16]],'scope':'verified local cat measurements, two rounds, abort disagreement, blockwise virtual Pauli frame. Every nonidentity Pauli at single prep/gate and classical outcome flip; pairs in distinct recovery check circuits only, not pairs within a circuit, preparation+recovery mixed pairs, idles, loss or hardware thresholds'}
 return out
if __name__=='__main__':print(json.dumps(main(),indent=2))
