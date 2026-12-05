import json,sys,collections
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import minimize

def fit(rows):
 a=rows[0]
 assert all((x['strengths'],x['anchorUnits'],x['N'],x['lam'])==(a['strengths'],a['anchorUnits'],a['N'],a['lam']) for x in rows)
 c=np.sum([x['T'] for x in rows],axis=0); C=c.sum(axis=1); t=c.sum(axis=0)
 if np.min(t)==0:return None
 B=np.asarray(a['strengths'])[:,None]*np.asarray(a['anchorUnits'])
 # Stationary measure reconstruction, conditioning each label on visits to the analysis set.
 def f(x):
  z=np.r_[0,x]; Z=B+z
  r=logsumexp(Z,axis=1)
  return sum(C*r)-t@z,(C@np.exp(Z-r[:,None])-t)[1:]
 init=np.log(t)-np.log(t[0])-np.mean(B-B[:,0,None],axis=0)
 opt=minimize(f,init[1:],jac=True,method='BFGS',tol=1e-5)
 if np.max(np.abs(opt.jac))>max(0.003,1e-7*sum(C)):raise RuntimeError(opt.message)
 z=np.r_[0,opt.x].reshape(5,3)
 n=np.array([i*a['N']//4 for i in range(5)])
 v=np.asarray(a['lam'])*np.exp(np.diff(z,axis=0)/np.diff(n)[:,None])
 return (3*a['L']**3*(v[:,:1]-v[:,1:])).flatten()
def calc(xs):
 z=fit(xs); m=len(xs)
 if m<2 or z is None:return None
 loo=[fit(xs[:j]+xs[j+1:]) for j in range(m)]
 if any(t is None for t in loo):return None
 return z,np.cov(np.array(loo),rowvar=False,ddof=0)*(m-1)
def fmt(z,c):
 return ' '.join(f'{a:+.5f}±{b:.5f}' for a,b in zip(z,np.sqrt(np.maximum(0,np.diag(c)))))
if __name__=='__main__':
 rows=collections.defaultdict(list)
 for fname in sys.argv[1:]:
  for line in open(fname):
   x=json.loads(line);rows[x['L'],x['source'],x['mode']].append(x)
 by={}
 for key,x in sorted(rows.items()):
  L,s,m=key
  o=calc(x)
  cpu=sum(r['cpu'] for r in x)
  t=np.sum([r['T'] for r in x],axis=(0,1)).reshape(5,3)
  print(key,'jobs',len(x),'cpu',round(cpu,2),'entries by window', t.sum(axis=1).tolist())
  print('  final-depth entries',sum(sum(r['ends']) for r in x),'swap accepted/tried/depth-change≥N/2',*[np.sum([v[k] for v in x],axis=0).tolist() for k in ('wins','trials','deepWins')])
  if o is None: print('  insufficient complete seed estimates'); continue
  by[key]=(*o,cpu)
  z,c=o
  for j in range(4):print(j,fmt(z[j*2:j*2+2],c[j*2:j*2+2,j*2:j*2+2]))
  print('  last minus preceding',fmt(z[-2:]-z[-4:-2],c[-2:,-2:]+c[-4:-2,-4:-2]-c[-2:,-4:-2]-c[-4:-2,-2:]))
 for s in ['straight','bend']:
  a,b=(by.get((5,s,m)) for m in ('swap','fixed'))
  if a is None or b is None:continue
  za,ca,ta=a;zb,cb,tb=b
  print(s,'swap minus fixed last window',fmt(za[-2:]-zb[-2:],ca[-2:,-2:]+cb[-2:,-2:]),'precision/cpu ratios',np.diag(cb)[-2:]*tb/(np.diag(ca)[-2:]*ta))
 for m in ('swap','fixed'):
  a,b=(rows.get((5,s,m)) for s in ('straight','bend'))
  if not a or not b:continue
  A={x['seed']:x for x in a};B={x['seed']:x for x in b};ids=sorted(A.keys()&B.keys())
  if len(ids)<3:continue
  def diff(ids):
   a,b=fit([A[i] for i in ids]),fit([B[i] for i in ids]);return None if a is None or b is None else b[-2:]-a[-2:]
  z=diff(ids);v=[diff(ids[:j]+ids[j+1:]) for j in range(len(ids))]
  if z is not None and all(x is not None for x in v): print(m,'paired bent minus straight last window',fmt(z,np.cov(v,rowvar=False,ddof=0)*(len(ids)-1)))
