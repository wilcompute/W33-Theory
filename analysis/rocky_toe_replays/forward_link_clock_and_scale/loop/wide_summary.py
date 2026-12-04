#!/usr/bin/env python3
"""Blocked matrix estimates and conditional spectral-envelope diagnostics."""
import glob,sys
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
qtime=np.array([.9,1.35,1.8,2.25])
inds=np.triu_indices(5)
mats=[]
for i,j in zip(*inds):
    M=np.zeros((5,5)); M[i,j]=M[j,i]=1
    mats.append(M)
mats=np.array(mats)
# Selected from pilot before opening the production logs.
R=np.eye(5)
R[2:,1]=[-.44,-.46,-.39]
paths=sorted(glob.glob('L6_s*.txt'))
paths=[x for x in paths if open(x).readline().startswith('L')]
assert len(paths)>1
z=np.array([np.loadtxt(p,skiprows=1,usecols=range(2,62)).reshape(-1,4,15) for p in paths])
z=np.einsum('cbtk,kij->cbtij',z,mats)
y=R@z@R.T
n,nb,*_=z.shape
def se(a):
    chain=a.mean(1).std(axis=0,ddof=1)/np.sqrt(n)
    group=4 if nb%4==0 else 5
    assert nb%group==0
    pooled=a.reshape(n,nb//group,group,*a.shape[2:]).mean(2)
    pooled=pooled.reshape(-1,*a.shape[2:]).std(axis=0,ddof=1)/np.sqrt(n*nb//group)
    return np.maximum(chain,pooled)
A=y.mean((0,1)); s=se(y)
print('files',paths,'centering',R[2:,1])
fmt=lambda a:' '.join('%.9g'%x for x in a)
for k,t in enumerate(qtime):
    print('qtime',t,'spectrum of Gram',fmt(np.linalg.eigvalsh(A[k])))
    print('contrast diag and SE',fmt(A[k].diagonal()[2:]),fmt(s[k].diagonal()[2:]))
    print('E–contrast and SE',fmt(A[k,0,2:]),fmt(s[k,0,2:]))
for k in range(3):
    print('local E effective speed',k,-np.log(A[k+1,0,0]/A[k,0,0])/.45)
    for N in (2,3,5):
      try: l=eigh(A[k+1,:N,:N],A[k,:N,:N],eigvals_only=True)[-1];print(' dimension',N,'speed',-np.log(l)/.45)
      except np.linalg.LinAlgError: print(' dimension',N,'undefined (indefinite denominator)')
# Positive spectrum fit accepted in separate 2-SE corridors on a finite
# speed grid; not a confidence statement or a bound on arbitrary measures.
x=np.unique(np.r_[np.arange(.025,32.001,.025),1.15,1.65])
weights=np.exp(-np.outer(qtime-qtime[0],x))
ins=((x>=1.15)&(x<=1.65)).astype(float)
for j,name in enumerate(['near','far','normal-gradient'],2):
    a=A[:,j,j];sig=s[:,j,j]
    l,u=a-2*sig,a+2*sig
    print('band audit',name,'first-lag lower',l[0])
    if l[0]>0:print(' scalar positivity bound from next lag (conditional 2-SE)',min(1,np.exp(1.65*.45)*max(0,u[1])/l[0]))
    else:print(' scalar positivity bound unavailable (no positive first-lag floor)')
    # p normalized at first lag; invamp=1/G(t0). Multiply means by 1000
    # inside LP to keep coefficients well-scaled.
    ineq=np.r_[np.c_[weights,-1000*u],np.c_[-weights,1000*l]]
    bounds=(0,None)
    results=[]
    for sign in [1,-1]:
        r=linprog(sign*np.r_[ins,0.],A_ub=ineq,b_ub=np.zeros(8),
          A_eq=np.r_[np.ones(len(x)),0.][None,:],b_eq=[1],bounds=bounds,method='highs')
        assert not r.success or (np.max(ineq@r.x)<1e-6 and abs(np.sum(r.x[:-1])-1)<1e-7)
        if not r.success:results.append(None)
        else:
            w=np.flatnonzero(r.x[:-1]>1e-8)
            results.append((float(sign*r.fun),1/(1000*r.x[-1]),[(float(x[k]),float(r.x[k])) for k in w]))
    print(' grid min/max with witness (fraction, G0, speed probabilities)',results)

# Additional E subtraction trained exclusively on the shallow main run.
# Only on fresh longer-T runs, test the trained source without refitting.
if '--heldout' in sys.argv:
    beta_e=np.array([.0014,-.0090,-.0028])
    H=np.eye(5)
    H[2:,0]=-beta_e
    yh=H@y@H.T
    Ah=yh.mean((0,1)); sh=se(yh)
    print('heldout E subtraction coefficients',fmt(beta_e))
    for k,t in enumerate(qtime):
        print('qtime',t,'heldout G_E residuals',fmt(Ah[k,0,2:]),'SE',fmt(sh[k,0,2:]))
        print('qtime',t,'heldout autocorr residuals',fmt(Ah[k].diagonal()[2:]),'SE',fmt(sh[k].diagonal()[2:]))
D=(y[:,:,:-1,0,0]-y[:,:,1:,0,0])/.45
print('E-B endpoint sequence',fmt(A[:,0,1]))
print('EE secant sequence and SE',fmt(D.mean((0,1))),fmt(se(D)))
