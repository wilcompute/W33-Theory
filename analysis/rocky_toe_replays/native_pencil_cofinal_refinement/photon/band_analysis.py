#!/usr/bin/env python3
"""Covariance and explicit positive spectral countermodels from projected path logs."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.stats import t
p=Path(__file__).parent
S=(1.15,1.65)
def replay(paths,h,col=1):
    a,b=np.exp(-h*np.array(S[::-1])); z0=(a+b)/2; delta=(b-a)/2
    def read(f):
        x=np.array([list(map(float,l.split()[4:])) for l in f.read_text().splitlines() if l.startswith('B ') and l.split()[3]==str(col)])
        x=x.reshape(-1,4,3)
        return np.column_stack((x[:,:,:2].mean(axis=2), x[:,:,0]-x[:,:,1]))
    chain=np.array([read(f) for f in paths]); n,k,d=chain.shape
    if col==1:
        base=np.array([np.array([list(map(float,l.split()[4:])) for l in f.read_text().splitlines() if l.startswith('B ') and l.split()[3]=='0']).reshape(-1,4,3)[:,:,:2].mean(axis=2) for f in paths])
        raw=base.reshape(n*k//4,4,4).mean(axis=1) if k%4==0 else base.reshape(n*k,4)
        obs=chain[:,:,:4].reshape(n*k//4,4,4).mean(axis=1) if k%4==0 else chain[:,:,:4].reshape(n*k,4)
        cpu=[dict(zip((v:=f.read_text().splitlines()[0].split())[0::2],v[1::2])) for f in paths]
        rr=1+sum(float(v['time_half']) for v in cpu)/sum(float(v['time_outer']) for v in cpu)
        print("CPU paired/base",rr,"work*var paired/base",rr*obs.var(axis=0,ddof=1)/raw.var(axis=0,ddof=1))

    m=chain.mean(axis=(0,1)); M=chain.mean(axis=1)
    print(f"n={n} blocks={k} h={h} speed={S} z band [{a:.8f},{b:.8f}] zstar={z0:.8f} radius²={delta**2:.8f}")
    print("means G0,G1,G2,Dorig,y-z each:",m)
    A=np.eye(8);A[3,:4]=[z0*z0,-2*z0,1,0];A[7,4:]=A[3,:4]
    V=chain@A.T; mv=m@A.T
    direct=chain[:,:,3] + (z0*z0-.25)*chain[:,:,0] - (2*z0-1)*chain[:,:,1] if h==.5 else chain[:,:,3]
    # The cross lag in the direct product uses shifted centers. It agrees
    # only in expectation after ground-state projection, not pathwise.
    print("direct D",direct.mean(),"versus G-only D",mv[3],"G2 effective x from G1/G2", -np.log(m[2]/m[1])/h)
    print("mean speed from G0/G1", -np.log(m[1]/m[0])/h, "normalized D",mv[3]/m[0])
    for bsize in [1,2,4,8,k]:
        if k%bsize or n*k//bsize<2: continue
        J=np.concatenate((V,direct[:,:,None]),axis=2)
        W=J.reshape(n*k//bsize,bsize,d+1).mean(axis=1)
        N=len(W)
        SE=W.std(axis=0,ddof=1)/np.sqrt(N)
        # signed excess over the widest possible D at 100% band weight.
        print("block groups",N,"SE",np.round(SE[:4],8),"SEpol",np.round(SE[4:7],8),"SE direct D",SE[8],
              "SE of D-delta²*G0", np.std(W[:,3]-delta**2*W[:,0],ddof=1)/np.sqrt(N))
    d0=direct.mean()-delta**2*mv[0]; score=M@A.T
    err=(direct.mean(axis=1)-delta**2*score[:,0]).std(ddof=1)/np.sqrt(n)
    print("all-in-band maximum D/G0",delta**2,"D-delta²*G0",d0,"chain-t one-sided upper/lower",d0+t.ppf(.95,n-1)*np.array([1,-1])*err)
    print("optimistic iid relative budget multiplier for 95% 50% lower bound (assume true D=0; no projection error)",
          (1.645*np.std(J.reshape(n*k//4,4,d+1).mean(axis=1)[:,8],ddof=1)/np.sqrt(n*k//4)/(delta**2*mv[0]/2))**2 if k%4==0 else "NA")
    # Feasibility with explicit finitely supported positive spectra. This is a
    # constructor, not a continuum dual relaxation; success supplies witnesses.
    C=np.cov(score[:,:3],rowvar=False)/n
    IN=np.linspace(a+1e-9,b-1e-9,1801)
    OUT=np.r_[np.linspace(1e-6,a-1e-9,1801), np.linspace(b+1e-9,1,1801)]
    for name,z in [('ALL',IN),('NONE',OUT)]:
        V=np.vander(z,3,increasing=True).T
        # Tolerance relative to full covariance in whitened axes. Minimize the
        # infinity norm to make sparse witnesses under the actual covariance.
        # Report actual Mahalanobis distance (not a p value).
        L=np.linalg.cholesky(C); Q=np.linalg.solve(L,V)
        c=np.r_[np.zeros(len(z)),1.]
        q=np.linalg.solve(L,m[:3]); U=np.r_[np.c_[Q,-np.ones(3)],np.c_[-Q,-np.ones(3)]]
        r=linprog(c,A_ub=U,b_ub=np.r_[q,-q],bounds=(0,None),method='highs')
        w=r.x[:-1]; keep=w>1e-10; fitted=V@w
        print(name,"whitened residual norm",np.linalg.norm(np.linalg.solve(L,fitted-m[:3])), "model G",fitted,"speeds", [f"{v:.12f}" for v in -np.log(z[keep])/h],"weights",w[keep]/w.sum())
for ell in [6,8]:
    print(f"===== L={ell}")
    files=sorted(p.glob(f'L{ell}_s*.txt'))
    if len(sys.argv)>1 and sys.argv[1]=='--longer-tail':
        files=sorted((p / 'longer_tail').glob(f'L{ell}_s*.txt'))
        if files: replay(files,.7)
        continue
    if len(sys.argv)==1 and files and all(len(f.read_text().splitlines())==49 for f in files):
        replay(files,.7)
    elif len(sys.argv)>1:
        replay(sorted(Path(sys.argv[1]).glob(f'multi_L{ell}_*.txt')),.5)
