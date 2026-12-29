"""Exact-control algebra and numerical composite bare-mediator phase reset."""
import numpy as np, math,json,pathlib
from scipy.optimize import least_squares
P=pathlib.Path(__file__).parent
lam=np.array([2,5,8]);a=np.sqrt(lam)
def mul(q,r):
 q0,qv=q[...,0],q[...,1:];r0,rv=r[...,0],r[...,1:]
 return np.concatenate([(q0*r0-(qv*rv).sum(axis=-1))[...,None],q0[...,None]*rv+r0[...,None]*qv+np.cross(qv,rv)],axis=-1)
target=np.zeros((3,4));phi=-2*np.pi*np.arange(3)/3
target[:,0]=np.cos(phi);target[:,3]=np.sin(phi)
def calc(t,eps=0,deriv=False):
 q=np.tile([1.,0,0,0],(3,1));d=np.zeros_like(q)
 for j,x in enumerate(t):
  u=(1+eps)*a*x;r=np.zeros_like(q);r[:,0]=np.cos(u);r[:,1+j%2]=np.sin(u)
  if deriv:
   rd=np.zeros_like(q);rd[:,0]=-a*x*np.sin(u);rd[:,1+j%2]=a*x*np.cos(u)
   d=mul(rd,q)+mul(r,d)
  q=mul(r,q)
 return q,d
def residual(t,robust):
 q,d=calc(t,deriv=robust)
 return np.concatenate([(q-target).ravel(),d.ravel()]) if robust else (q-target).ravel()
def solve(n,robust,seed):
 rng=np.random.default_rng(seed)
 for i in range(4):
  t=rng.uniform(-1,1,n)
  sol=least_squares(lambda t:residual(t,robust),t,max_nfev=650,ftol=1e-13,xtol=1e-13,gtol=1e-13)
  err=np.max(abs(residual(sol.x,robust)));print('solve',n,robust,i,err,sol.nfev,flush=True)
  if err<1e-9:return sol.x
 raise RuntimeError
if (P/'composite_sequences.json').exists():
 d=json.loads((P/'composite_sequences.json').read_text());t0=np.array(d['nominal']);t1=np.array(d['robust'])
else:
 t0=solve(16,False,444); t1=solve(32,True,789)
 (P/'composite_sequences.json').write_text(json.dumps({'nominal':t0.tolist(),'robust':t1.tolist()},indent=2)+'\n')
assert np.max(abs(residual(t0,False)))<1e-9 and np.max(abs(residual(t1,True)))<1e-9
out={}
for name,t in [('nominal',t0),('robust',t1)]:
 q,d=calc(t,deriv=True)
 vals=[]
 for eps in [0,1e-4,1e-3,.005,.01,.02,.05]:
  qq,_=calc(t,eps)
  # blank aux initial column output; gate phase target; ent fidelity w.r.t full 9 code after trace.
  # degeneracies H=-2 (4),1 (4),4 (1): coherent bright direction depends data;
  # upper amplitude a−i bz, lower amplitude by−i bx, use worst residual and leakage.
  err=np.max(np.linalg.norm(qq-target,axis=-1));leak=np.max(qq[:,1]**2+qq[:,2]**2)
  vals.append({'eps':eps,'operator_error':float(err),'worst_bare_leakage':float(leak)})
 out[name]={'pulses':len(t),'time_sum_abs':float(np.sum(abs(t))),'max_nominal_error':float(np.max(abs(q-target))),'derivative_norm':float(np.max(abs(d))),'sweep':vals}
(P/'composite.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
