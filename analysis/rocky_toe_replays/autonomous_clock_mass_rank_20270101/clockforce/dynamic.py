"""Conserved density f-sum obstruction to simultaneous scalar Newton pole and linear speed."""
import numpy as np
from pathlib import Path
from itertools import product
from clockforce import sector,graph,ccoef,cube
import json
def test(n,k,edges):
    H,Z=sector(n,k,edges);H=H.toarray();N=len(Z)
    D=np.ones(N)/np.sqrt(N);L=graph(n,edges);lam,U=np.linalg.eigh(L)
    cs=ccoef(n,k); rows=[]
    for i in range(1,n):
        f=U[:,i];v=Z@f;m1=float((v*D)@H@(v*D))
        # direct double commutator: <[V,[H,V]]>/2, with V diagonal
        double=2*np.diag(v)@H@np.diag(v)-np.diag(v*v)@H-H@np.diag(v*v)
        # expression is [V,[H,V]] with middle +2; verify sign
        ms=float(D@double@D/2)
        assert abs(ms-m1)<1e-10 and abs(m1-cs*lam[i])<1e-10
        w=(v*D);assert abs(w@w-cs)<1e-10
        chi=2*w@np.linalg.pinv(H,hermitian=True)@w
        assert abs(chi-2*cs/lam[i])<1e-10
        rows.append(dict(eigenvalue=float(lam[i]),oscillator_strength=m1,static_susceptibility=float(chi),spectral_weight=float(w@w)))
    return dict(n=n,k=k,states=N,rows=rows)
def main():
    checks=[test(6,k,[(i,(i+1)%6,1.)for i in range(6)])for k in (1,2,3,5)]
    pts,E=cube(2);checks.append(test(8,4,E))
    rows=[]
    for L in (8,16,32,64,128,256,512):
        k=2*np.pi/L;lam=4*np.sin(k/2)**2;c=ccoef(L**3,L**3//2)
        m1=c*lam;chi=2*c/lam
        # If all spectral weight lay above omega >= v |k|, susceptibility at most 2*m1/(v^2 k^2). v=1 in unit exchange.
        relativistic_upper=2*m1/k**2
        rows.append(dict(L=L,k=k,omega=float(lam),static_chi=chi,f_sum=m1,linear_cone_upper=relativistic_upper,ratio=chi/relativistic_upper))
        assert chi>relativistic_upper
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(spectral_checks=checks,scaling=rows,scope='General finite-range conserved density f-sum theorem given in report; numerical controls use exact swap susceptibility, not transverse gravitons.'),indent=2)+'\n')
    print('PASS dynamical sum rule and linear-cone obstruction')
if __name__=='__main__':main()
