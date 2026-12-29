"""Independent shift-invert sparse eigensolver repairs rejected spin-2 diamond."""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh, expm_multiply
import json
S=2; t=.02; M=1.; edges=[(0,1),(1,2),(0,2),(2,3),(0,3)]
n=len(edges); b=2*S+1; N=b**n; C=S*(S+1); steps=b**np.arange(n)
E=(np.arange(N)[:,None]//steps)%b-S
D=np.zeros((N,4),dtype=int)
for i,(a,c) in enumerate(edges): D[:,a]-=E[:,i];D[:,c]+=E[:,i]
pen=np.sum(D**2,axis=1); rows=[];cols=[];ws=[]
for i in range(n):
    k=np.flatnonzero(E[:,i]<S); j=k+steps[i]; w=-t*np.sqrt(1-E[k,i]*(E[k,i]+1)/C)
    rows.extend(k);cols.extend(j);ws.extend(w);rows.extend(j);cols.extend(k);ws.extend(w)
H=diags(M*pen)+coo_matrix((ws,(rows,cols)),shape=(N,N)).tocsc()
# Weyl: charged Q block >= 2M-v. Neutral PVP=0. For E0<=0,
# Schur lower bound E0>=-v^2/(2M-v), v=2nt. Shift below this is rigorous.
v=2*n*t; lower=-v*v/(2*M-v); sigma=lower-.005
val,vec=eigsh(H,k=30,sigma=sigma,which='LM',tol=1e-12)
order=np.argsort(val);val=val[order];vec=vec[:,order]; psi=vec[:,0];res=np.linalg.norm(H@psi-val[0]*psi)
assert res<1e-10
def flux(l):
    out=np.zeros(N)
    for s in [-1,1]:
        mask=np.all(np.abs(E+s*np.array(l))<=S,axis=1);k=np.flatnonzero(mask)
        j=k+int(np.dot(s*np.array(l),steps))
        w=np.prod(np.sqrt(1-E[k]*(E[k]+s*np.array(l))/C)[:,np.array(l)!=0],axis=1)
        out[j]+=s*w*psi[k]/2
    return out
b1=flux([1,1,-1,0,0]);b2=flux([0,0,1,1,-1]);bs=flux([1,1,0,1,-1])
modes=[]
for name,x in [('sum',b1+b2),('difference',b1-b2),('square',bs)]:
    total=x@x; w=abs(vec.T@x)**2/total
    modes.append(dict(name=name,total=total,lowCaptured=float(w.sum()),peaks=[[float(val[i]-val[0]),float(w[i]),float(np.linalg.norm(H@vec[:,i]-val[i]*vec[:,i]))] for i in range(1,len(w)) if w[i]>1e-6]))
out=dict(S=S,t=t,N=N,shift=sigma,rigorousLower=lower,ground=float(val[0]),residual=res,modes=modes)
# Energy-weighted Chebyshev certificate for probe at microscopic frequency 2M.
def band(x):
    x=x/np.linalg.norm(x); a=H@x-val[0]*x
    return dict(centroid=float(x@a),weightLower=float(1-np.linalg.norm(a-2*M*x)**2/M**2))
charge=psi*(D[:,0]-D[:,2]); pair_idx=np.flatnonzero((E[:,0]==1)&np.all(E[:,1:]==0,axis=1))[0]; pair=np.eye(1,N,pair_idx).ravel()
out['chargeBand']=band(charge);out['pairBand']=band(pair)
mov=(pen==2)&np.any(D!=D[pair_idx],axis=1)
out['pairMotion']=[]
for tau in [1,4,10,25]:
    x=expm_multiply((-1j*tau)*H,pair)
    out['pairMotion'].append(dict(time=tau,moved=float(np.sum(abs(x[mov])**2)),onePair=float(np.sum(abs(x[pen==2])**2)),norm=float(np.sum(abs(x)**2))))
print(json.dumps(out,indent=2))
