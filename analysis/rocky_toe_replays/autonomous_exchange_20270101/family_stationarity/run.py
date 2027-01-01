"""Independent stationarity audit of Pass13189 fixed family turns. NumPy, SciPy."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
P=Path(__file__).parent
f=np.eye(3)-1/3; z=np.zeros(3)
W=np.array([np.r_[f[i],-f[j],z] for i in range(3) for j in range(3)]+[np.r_[z,f[i],-f[j]] for i in range(3) for j in range(3)]+[np.r_[-f[j],z,f[i]] for i in range(3) for j in range(3)])
B=np.linalg.svd(W)[2][:6]; W=W@B.T
R=np.array([np.r_[tuple((f[i]-f[j]) if c==k else z for c in range(3))] for k in range(3) for i in range(3) for j in range(3) if i!=j]+[s*np.r_[f[i],f[j],f[k]] for i in range(3) for j in range(3) for k in range(3) for s in (1,-1)])@B.T
W2=W*np.sqrt(2/(R[0]@R[0])); f3=np.array([[1,1],[-1,1],[0,-2]])/np.sqrt([2,6])
M=np.array([np.r_[w,g] for w in W2 for g in f3])
I=0; J=next(k for k in range(27) if abs(W[k]@W[0]-(W[0]@W[0])/4)<1e-9)
A1,A2=M[3*I],M[3*J+1]
CO=((7/9*abs(M@A1)+2/9*abs(M@A2))/2).reshape(27,3)
HH=(abs(R@W[I])<1e-9)&(abs(R@W[J])<1e-9)
K=1.32934/np.pi**2.5/(2*np.pi)**4
F=np.linspace(0,1,401); Q=np.linspace(1e-4,6,3001)
c=np.exp(-2*np.pi*Q)[:,None]; S=(1-c*c)/(2*(1+c*c-2*c*np.cos(2*np.pi*F)))
def splines(cost):
  C=(cost*CO).round(12); ret=[]
  for m in np.unique(C):
    if m<=0:continue
    y=np.trapezoid(Q[:,None]**3*(np.log(1+m*S/Q[:,None])-np.log(1+m/2/Q[:,None])),Q,axis=0)/8/np.pi**2
    y[-1]=y[0]; ret.append((*np.where(C==m),CubicSpline(F,y,bc_type='periodic')))
  return ret
# Family phase basis coordinates (x,y,-x-y), optional family-root coefficient b.
def evaluator(cost,ns=1,b=0,N=12):
  sp=splines(cost); k=np.arange(1,N+1)[:,None]
  D=np.array([[1.,0.],[0.,1.],[-1.,-1.]])
  E=np.array([D[i]-D[j] for i in range(3) for j in range(3) if i!=j])
  def v(t):
    x=D@t[6:]; a=R@t[:6]; w=W@t[:6]; p=w[:,None]+2*np.pi*x
    sa=k*a; sm=k*p.reshape(1,-1)
    v=K*(5*(np.cos(sa)/k**5.).sum()+(16-2*ns)*(np.cos(sm)/k**5.).sum())
    gg=-(np.sin(sm)/k**4.).sum(0).reshape(27,3)*K*(16-2*ns)
    g=np.r_[-K*5*(np.sin(sa)/k**4.).sum(0)@R+gg.sum(1)@W,2*np.pi*gg.sum(0)@D]
    for i,j,s in sp:
      u=(p[i,j]/2/np.pi)%1; v+=ns*s(u).sum(); h=ns*s(u,1); g[:6]+=h@W[i]/(2*np.pi);g[6:]+=h@D[j]
    if b:
      aa=2*np.pi*E@t[6:]; v+=K*b*(np.cos(k*aa)/k**5.).sum();g[6:]+=-K*b*2*np.pi*(np.sin(k*aa)/k**4.).sum(0)@E
    return float(v),g
  return v
def count(t):
  un=abs(np.exp(1j*R@t[:6])-1)<.05; ph=(W@t[:6]/2/np.pi)[None,:]+np.array([t[6],t[7],-t[6]-t[7]])[:,None] # shape3x27
  return int(4+(un&HH).sum()),(abs(ph-np.round(ph))<.012).sum(1).tolist()
def main():
 rows=json.loads((P/'input.json').read_text()); out=[]; stationary=[];cache={}
 for r in rows:
  if not .39<=r['x']<=.42:continue
  # Replay Weyl orbit selection in this runtime's SVD frame.
  family=np.array([r['x'],-r['x']]); vf=evaluator(r['cost'],r['ns'],0)
  if r['x'] not in cache:
    v0=evaluator(0,r['ns'],0)
    rng=np.random.default_rng(11)
    starts=rng.uniform(-9,9,(40,6))
    sols=[minimize(lambda x:(v0(np.r_[x,family])[0]/K,v0(np.r_[x,family])[1][:6]/K),x0,jac=True,method='BFGS',options={'gtol':1e-8}) for x0 in starts]
    base=min(sols,key=lambda o:o.fun).x
    h=np.random.default_rng(0).normal(size=6); pos=R[R@h>0]
    simple=[p for p in pos if not any(abs(p-a-b).max()<1e-9 for i,a in enumerate(pos) for b in pos[:i])]
    seen={tuple(np.round(base,6)):base}; new=[base]
    while new:
      arr=np.array(new);new=[]
      for root in simple:
        for y in arr-2*(arr@root)[:,None]/(root@root)*root:
          key=tuple(np.round(y,6))
          if key not in seen:seen[key]=y;new.append(y)
    cache[r['x']]=np.array(list(seen.values()))
  T=cache[r['x']]; ph=T@W.T/(2*np.pi); E=np.zeros(len(T)); X=np.r_[family,0.]
  for i,j,spl in splines(r['cost']):
    for a,b in zip(i,j): E+=r['ns']*spl((ph[:,a]+X[b])%1)
  starts=[];last=-np.inf
  for i in np.argsort(E):
    if E[i]>last+1e-11: starts.append(T[i]);last=E[i]
    if len(starts)==10:break
  sols=[minimize(lambda x:(vf(np.r_[x,family])[0]/K,vf(np.r_[x,family])[1][:6]/K),x0,jac=True,method='BFGS',options={'gtol':1e-8}) for x0 in starts]
  base=min(sols,key=lambda o:o.fun)
  t=np.r_[base.x,family]
  for b in [0,5]:
   v=evaluator(r['cost'],r['ns'],b); val,g=v(t)
   d=(g[6]-g[7]); eval_err=abs(val-r['best'][0]['energy']) if b==0 else None
   
   eps=1e-5; D=np.r_[np.zeros(6),1,-1]; fd=(v(t+eps*D)[0]-v(t-eps*D)[0])/(2*eps)
   assert abs(fd-d)<1e-9
   # full eight free coordinates, with actual supplied point costs, starting on reported branch
   o=minimize(lambda x:(v(x)[0]/K,v(x)[1]/K),t,jac=True,method='BFGS',options={'gtol':1e-8,'maxiter':500})
   forces,light=count(o.x); f0,l0=count(t)
   out.append(dict(x=r['x'],cost=r['cost'],family_root_coefficient=b,reported_forces=r['best'][0]['forces'],reported_light=r['best'][0]['light'],replayed_forces=f0,replayed_light=l0,energy_reconstruction_error=eval_err,family_gradient=g[6:].tolist(),line_derivative=d,fd=fd,relaxed_family=(np.array([o.x[6],o.x[7],-o.x[6]-o.x[7]])%1).tolist(),forces=forces,light=light,energy_drop=val-v(o.x)[0],gradient_after=float(np.linalg.norm(v(o.x)[1]))))
 # Trinification 27 phases 0, +/-1/3 equally: exact analytic reduced harmonic selection.
 # all nonmultiples-of-three harmonics cancel, sum of cos kx only survives k divisible by 3.
 for x in [.39,.4,.41,.42]:
  k=np.arange(1,100001,dtype=float); direct=sum(np.sum(np.cos(2*np.pi*k*(x+r/3))/k**5) for r in range(3))*9
  reduced=np.sum(np.cos(6*np.pi*k*x)/k**5)/9
  assert abs(direct-reduced)<1e-12
  derivative=-2*np.pi/3*np.sum(np.sin(6*np.pi*k*x)/k**4)
  stationary.append(dict(x=x,free_family_single_label=direct,derivative=derivative))
 outj=dict(scan=out,ideal_trinification=stationary)
 (P/'results.json').write_text(json.dumps(outj,indent=2)+'\n')
 print("cases",len(out),"reconstructed max",max(r['energy_reconstruction_error'] or 0 for r in out))
 for b in (0,5):
  a=[r for r in out if r['family_root_coefficient']==b]; print("b",b,"line derivative range",min(r['line_derivative'] for r in a),max(r['line_derivative'] for r in a),"relaxed counts",[(r['x'],r['cost'],r['forces'],r['light']) for r in a])
if __name__=='__main__':main()
