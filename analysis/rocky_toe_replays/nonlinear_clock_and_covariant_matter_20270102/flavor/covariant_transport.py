"""Transport all polynomial relation matrices and their kinetic rulers under the
diagonal coordinate action. Frozen input from parallel-size source, eight seeds.
Only up Yukawa is checked; arbitrary raw-coordinate coefficient changes not implied."""
from pathlib import Path
import numpy as np, math, json
X=json.loads(Path(__file__).with_name('covariant_input.json').read_text())
def w(m):return math.sqrt(math.prod(math.factorial(x)for x in m)/math.factorial(sum(m)))
def null(A):
 _,s,V=np.linalg.svd(A,full_matrices=True);return V[sum(s>1e-9*s[0]):]
def ratio(row,scale,pullback):
 B=[];A=[];F={tuple(m):x for m,x in row['F']}
 for c in ('2','1'):
  q=row['A'][c];M=q['mons'];D=np.array([math.prod(a**v for a,v in zip(scale,m))for m in M])
  weights=np.array([w(m)for m in M])*(D if pullback else 1)
  A.append(null(np.array(q['R'])/D*weights)/weights)
  B.append((M,D))
 Y=np.array([[F.get(tuple(a+b for a,b in zip(m,n)),0) for n in B[1][0]]for m in B[0][0]])*np.outer(B[0][1],B[1][1])
 s=np.linalg.svd(A[0]@Y@A[1].T,compute_uv=False);return s[1]/s[0],s[2]/s[0]
rows=[]
for x in X:
 base=ratio(x,[1]*6,False)
 for k in (3,10,100,1000):
  for mode,scale in [('B',[1,1,1,k,1,1]),('C',[1,k**(1/3),1,k**(-1/3),k**(1/3),1])]:
   native=ratio(x,scale,True);fixed=ratio(x,scale,False)
   rows.append(dict(seed=x['seed'],mode=mode,k=k,original=base[0],pullback=native[0],fixed_ruler=fixed[0],pullback_error=abs(native[0]-base[0]),fixed_ratio=fixed[0]/base[0],rankzero=native[1]))
err=max(r['pullback_error']for r in rows)
assert err<1e-10
print(json.dumps(dict(checks=len(rows),max_pullback_error=err,fixed_ratio_range=[min(r['fixed_ratio']for r in rows),max(r['fixed_ratio']for r in rows)],by_mode={m:[min(r['fixed_ratio']for r in rows if r['mode']==m),max(r['fixed_ratio']for r in rows if r['mode']==m)]for m in ('B','C')},rows=rows),indent=2))
