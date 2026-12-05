"""Complete-cycle delta-method covariance for consecutive-depth transfer gaps."""
import json,sys,collections
import numpy as np
def summary(rows):
 L,N=rows[0]['L'],rows[0]['N']
 n=sum(r['cycles'] for r in rows); c=np.sum([r['mean'] for r in rows],axis=0)
 g=np.sum([r['gram'] for r in rows],axis=0)
 print(f'L={L} N={N} cycles={n} endpoint={sum(r["productive"] for r in rows)} cpu={sum(r["cpu"] for r in rows):.1f}s min_counts={min(c)}')
 if min(c)<=0 or n<2:
  print(" no estimate: at least one empty anchor, or fewer than two cycles"); return None
 cov=(g-np.outer(c,c)/n)*n/(n-1)/np.outer(c,c)
 la=np.array(rows[0]['lam'])
 assert all(np.array_equal(r['lam'],la) for r in rows)
 M=3*L**3
 d=[k*N//4 for k in range(5)]
 linear=[]
 for j in range(4):
  z0,z1=c.reshape(5,3)[j:j+2]
  h=d[j+1]-d[j]
  ell=la*np.exp(np.log(z1/z0)/h)
  gap=M*(ell[0]-ell[1:])
  qmat=np.zeros((3,15))
  inds=np.arange(3)
  qmat[inds,3*j+inds]=-M*ell/h
  qmat[inds,3*(j+1)+inds]=M*ell/h
  R1,R2=qmat[0]-qmat[1],qmat[0]-qmat[2]
  R=np.stack((R1,R2,R2-4*R1))
  t=np.r_[gap,gap[1]-4*gap[0]]
  s=np.sqrt(np.maximum(0,np.diag(R@cov@R.T)))
  linear.append((t,R))
  print(f' n={d[j]}:{d[j+1]} tau={d[j]/(M*la[0]):.4f}:{d[j+1]/(M*la[0]):.4f}', ' '.join(f'{v:+.6f} +/- {sd:.6f}' for v,sd in zip(t,s)))
 for j in range(2,4):
  t=linear[j][0]-linear[j-1][0];R=linear[j][1]-linear[j-1][1]
  s=np.sqrt(np.maximum(0,np.diag(R@cov@R.T)))
  print(f' late-lag difference {j}-{j-1}', ' '.join(f'{v:+.6f} +/- {sd:.6f}' for v,sd in zip(t,s)))
 return linear[-1][0],linear[-1][1]@cov@linear[-1][1].T
tests={}
for fn in sys.argv[1:]:
 print(fn)
 r=collections.defaultdict(list)
 for x in open(fn):
  v=json.loads(x);r[v['L'],v['N']].append(v)
 for (L,N),x in sorted(r.items()):
  assert len(set(k['seed'] for k in x))==len(x)
  tests[L,fn]=summary(x)
for L in sorted(set(k[0] for k in tests)):
 main=tests.get((L,'main.jsonl'))
 if main is None: continue
 for fn in ['guide.jsonl','bend_init.jsonl']:
  if tests.get((L,fn)) is None: continue
  oth=tests[L,fn]
  print(f'L={L} latest interval {fn} minus main:', ' '.join(f'{v:+.6f} +/- {s:.6f}' for v,s in zip(oth[0]-main[0],np.sqrt(np.diag(oth[1]+main[1])))))
