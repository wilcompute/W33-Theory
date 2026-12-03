import numpy as np,json
from toe_20261203a_baseline import aliases
from scipy.linalg import eigh

def root(a):
 e,u=eigh(a);return (u*np.sqrt(np.maximum(e,0)))@u.conj().T

def run(p):
 f,R,res=aliases(p);l=f[0];A=np.repeat(f[1:],2);B=np.vstack([root(r) for r in R[1:]]);D=1/A;W=B/np.sqrt(A[:,None])
 G=lambda s:R[0]/(s+l)+B.conj().T@(B/(A+s)[:,None]);rows=[]
 for n in [1,2,3,4]:
  V=np.hstack([D[:,None]**k*W for k in range(n)]);u,v,_=np.linalg.svd(V,full_matrices=False);Q=u[:,v>v[0]*1e-12];T=Q.conj().T@(D[:,None]*Q);e,U=eigh(T);F=U.conj().T@Q.conj().T@W;Fp=F/np.sqrt(e[:,None])
  H=lambda s:R[0]/(s+l)+Fp.conj().T@(Fp/(1/e+s)[:,None]);err=[];mine=1.;maxe=0.;bounderr=0.
  for s in np.r_[0,np.geomspace(max(l*1e-3,1e-10),100,60)]:
   g=G(s);h=H(s);eg=eigh(g-h,g,eigvals_only=True);mine=min(mine,float(eg[0]));maxe=max(maxe,float(eg[-1]));err.append(float(np.linalg.norm(g-h)/np.linalg.norm(g)))
   Z=Q@np.linalg.solve(np.eye(len(e))+s*T,Q.conj().T@W);r=W-(1+s*D[:,None])*Z;cert=r.conj().T@(r/(1+s*D)[:,None]);bounderr=max(bounderr,float(np.linalg.norm(g-h-cert)/max(np.linalg.norm(g),1e-30)))
  rows.append(dict(n=n,aux=len(e),max_relative_loewner=maxe,min_relative_loewner=mine,max_relative_fro=max(err),certificate_residual=bounderr,low_pole_exact=True,static_relative=float(np.linalg.norm(G(0)-H(0))/np.linalg.norm(G(0))),min_aux_sqfreq=float(min(1/e)),max_aux_sqfreq=float(max(1/e))))
 return rows
rng=np.random.default_rng(20261203);out=[]
for p in list(rng.uniform(-np.pi,np.pi,(100,3)))+[a*np.array([1,2,3])/np.sqrt(14) for a in [.025,.1,.4]]:out.append(run(p))
summary=[dict(n=n+1,aux_max=max(r[n]['aux'] for r in out),worst_relative=max(r[n]['max_relative_loewner'] for r in out),min_loewner=min(r[n]['min_relative_loewner'] for r in out),certificate=max(r[n]['certificate_residual'] for r in out),static=max(r[n]['static_relative'] for r in out)) for n in range(4)]
print(json.dumps(dict(samples=len(out),summary=summary,infrared=out[-3:]),indent=2))
