import numpy as np
from itertools import product, combinations
from scipy.special import expn
from scipy.optimize import brentq
from collections import Counter
import json
w=np.exp(2j*np.pi/3); X=np.roll(np.eye(3),1,axis=0); Z=np.diag([1,w,w*w]); F=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/np.sqrt(3); S=np.diag([1,1,w])
def key(U):
    a=U.ravel();p=a[np.flatnonzero(abs(a)>1e-8)[0]];return tuple(np.round(a/(p/abs(p)),8))
seen={key(np.eye(3)):np.eye(3)}; queue=[np.eye(3)]
for U in queue:
    for G in (F,S,X,Z):
        V=G@U;k=key(V)
        if k not in seen:seen[k]=V;queue.append(V)
assert len(queue)==216
J=np.array([np.outer(U.ravel(),U.ravel().conj())/3 for U in queue]); R=(J-np.eye(9)/9).reshape(216,81)
ev=np.linalg.eigvalsh(R.conj().T@R); assert np.max(abs(ev-np.r_[np.zeros(17),np.full(64,3)]))<1e-10
phi=np.eye(3).ravel()/np.sqrt(3); P=np.outer(phi,phi); rows=[]
for t in [.01,.1,.2,.25,.5]:
    A=t*P+(1-t)*np.eye(9)/9; B=t*P+(1-t)*np.kron(np.diag([1.,0,0]),np.eye(3)/3)
    err=np.max(abs(np.einsum('aij,ji->a',J,A-B)))
    def neg(A):return float(-np.minimum(np.linalg.eigvalsh(A.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)),0).sum())
    assert err<1e-12 and abs(neg(B)-(t+np.hypot(1-t,2*t)-(1-t))/3)<1e-12
    rows.append([t,float(err),neg(A),neg(B)])
M=np.array([m for m in product(range(3),repeat=4) if (m[0]*m[3]-m[1]*m[2])%3==1]).reshape(-1,2,2)
A=np.zeros((24,24),int)
for i,j in combinations(range(24),2):
    d=M[i]-M[j];A[i,j]=A[j,i]=int((d[0,0]*d[1,1]-d[0,1]*d[1,0])%3==0)
ev2=np.linalg.eigvalsh(A);hist=Counter(np.round(ev2,8));assert np.all(A.sum(0)==8)
kin=[]
for k in [1,2,10,100,1000,10000]:
    a=3*(k+1)/(2*(k*k+k+1)); b=3*(k*k+1)/(2*(k*k+k+1));c=k*a
    K=F@np.diag([a,b,c])@F.conj().T;rho=np.max(abs(K-np.eye(3)));expect=(k-1)/(2*np.sqrt(k*k+k+1));assert abs(rho-expect)<1e-12 and abs(np.linalg.cond(K)/k-1)<1e-11
    kin.append([k,float(rho),float(np.linalg.cond(K))])
z=brentq(lambda z:243*expn(2,z)-234,1e-8,1); critical=24*expn(1,z)
print(json.dumps(dict(cliffords=len(queue),frame_residual=float(np.max(abs(ev-np.r_[np.zeros(17),np.full(64,3)]))),memory=rows,context_graph_spectrum={str(k):v for k,v in hist.items()},kinetic=kin,critical_z=z,critical_gauge_weight=critical),indent=2))
