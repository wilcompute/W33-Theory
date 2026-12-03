import numpy as np,json
from pathlib import Path
from itertools import product
src=Path(__file__).with_name('toe_20261203a_baseline.py').read_text().split('def component(')[0]
src=src.replace('def transform(p,spacing=(1,1,1)):','def transform(p,spacing=(1,1,1),f=0):').replace('N=np.eye(12,dtype=complex);','w=w+sy*x*det*f;beta=beta+(E@sy)*x*f\n N=np.eye(12,dtype=complex);')
exec(src)
def sample(p,f):
 F,C,Cc=transform(p,f=f);qc=2*np.sin(p/2);qc[0]/=2;tc=TT(qc);phasec=np.exp(1j*np.array([(p[i]+p[j])/2 for i,j in P]));cols=[]
 for alias in [0,1]:
  k=p.copy();k[0]=p[0]/2+alias*np.pi;q=2*np.sin(k/2);tf=TT(q);phase=np.exp(1j*np.array([(k[i]+k[j])/2 for i,j in P]));hf=np.zeros((12,2),complex);hf[::2]=phase[:,None]*tf/np.sqrt(2);hf[1::2]=np.exp(1j*k[0])*hf[::2];new=F@hf
  cols.append(np.vstack([np.sqrt(2)*tc.T@M@(new[:6]/phasec[:,None]),new[9:11]]))
 return np.hstack(cols)
def stack(points):
 J=np.stack([sample(p,0) for p in points]);D=np.stack([sample(p,1) for p in points])-J;return J,D
def feat(p,n):
 ex=[a for a in product(range(n+1),repeat=3) if sum(a)<=n];c=np.cos(p);return np.column_stack([np.prod(c**np.array(a),axis=1) for a in ex]),ex
def metrics(J):
 s=np.linalg.svd(J,compute_uv=False);c=s[:,0]/s[:,-1];return dict(max=float(max(c)),p95=float(np.quantile(c,.95)),median=float(np.median(c)))
rng=np.random.default_rng(20261203);p=rng.uniform(-np.pi,np.pi,(800,3));q=rng.uniform(-np.pi,np.pi,(1600,3));J,D=stack(p);K,H=stack(q);best=None
for n in range(5):
 A,ex=feat(p,n);B,_=feat(q,n);ww=np.sum(abs(D)**2,axis=(1,2));yy=-np.real(np.sum(D.conj()*J,axis=(1,2)));w=np.sqrt(ww+1e-18);c=np.rint(np.linalg.lstsq(w[:,None]*A,yy/w,rcond=1e-12)[0]*4096).astype(int)
 X=J+(A@c/4096)[:,None,None]*D;Y=K+(B@c/4096)[:,None,None]*H
 for s1 in [.125,.25,.5,1,2]:
  for s2 in [.5,1,2,4]:
   scale=np.array([1,1,s1,s2])[None,:,None];m=metrics(X*scale)
   if best is None or m['max']<best['train']['max']:best=dict(degree=n,exponents=ex,numerators=c.tolist(),denominator=4096,scales=[s1,s2],train=m,holdout=metrics(Y*scale))
print(json.dumps(dict(train=800,holdout=1600,baseline=metrics(K),best=best),indent=2))
