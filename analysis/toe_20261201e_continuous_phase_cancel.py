"""Continuous control phases: cancel third-order class sum and fifth-order mixed coefficient."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from pathlib import Path
from scipy.optimize import least_squares
from scipy.linalg import eigh
root=Path(__file__).resolve().parents[1]
D=[{"name":"balanced","SA":[[0,0,0,0,0,0,0,1,2,2,1,2,1,1,2],[0,0,0,1,2,2,1,0,0,0,0,2,1,1,2],[0,1,2,0,0,2,1,0,0,2,1,0,0,1,2],[1,0,2,0,2,0,1,0,2,0,1,0,1,0,2],[0,1,2,1,2,2,1,1,2,2,1,2,1,2,1]],"phase":[2,2,2,1,0,0,0,2,0,0,0,1,0,0,0],"vs":[[1,1,1,0,0,0,0,0,0,0,0,0,0,0,0],[1,0,0,1,1,0,0,0,0,0,0,0,0,0,0],[1,0,0,0,0,2,2,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,1,1,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0,2,2,0,0,0,0],[1,0,0,0,0,0,0,0,0,0,0,2,2,0,0],[1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],[0,1,0,0,0,0,0,0,0,0,0,2,0,2,0],[0,1,0,0,0,0,0,0,0,0,0,0,1,0,1],[0,0,2,0,0,0,0,0,0,0,0,2,0,0,1],[0,0,0,1,0,0,0,0,0,2,0,0,0,2,0],[0,0,0,1,0,0,0,0,0,0,1,0,0,0,1],[0,0,0,0,2,0,0,0,0,2,0,0,0,0,1],[0,0,0,0,0,2,0,1,0,0,0,0,0,2,0],[0,0,0,0,0,2,0,0,2,0,0,0,0,0,1],[0,0,0,0,0,0,1,1,0,0,0,0,0,0,1]],"C":[0.5,0.5,0.3333333333333333,0.5,0.3333333333333333,0.3333333333333333,0.25,0.1875,0.1375,0.1222222222222222,0.1875,0.1375,0.1222222222222222,0.1875,0.1222222222222222,0.1375],"mixed":[-0.8580994897956273,-4.083333333333133,-2.540816326530557,-3.811224489795716,-4.499999999999918,-4.499999999999918,-3.3749999999999574,-2.2675781249999627,-1.6628906250000188,-1.4816326530612223,-2.374999999999962,-1.7416666666666876,-2.200000000000013,-1.1709183673468928,-1.481632653061224,-1.6668367346938968]},{"name":"local8+6","SA":[[0,0,0,0,0,0,0,1,2,2,1,2,1,1,2,0],[0,0,0,1,2,2,1,0,0,0,0,2,1,1,2,0],[0,1,2,0,0,2,1,0,0,2,1,0,0,1,2,0],[1,0,2,0,2,0,1,0,2,0,1,0,1,0,2,0],[0,1,0,1,0,0,1,1,0,0,1,0,1,2,1,1],[0,0,2,0,2,2,0,0,2,2,0,2,0,0,0,2]],"phase":[1,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0],"vs":[[1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0],[0,1,0,0,0,0,0,0,0,0,0,0,1,0,1,0],[0,0,0,1,0,0,0,0,0,0,1,0,0,0,1,0],[0,0,0,0,0,0,1,1,0,0,0,0,0,0,1,0]],"C":[0.25,0.1375,0.1375,0.1375],"mixed":[-3.3749999999999947,-1.6729166666666817,-1.7416666666666831,-0.8933992346938924]}]
rng=np.random.default_rng(12781);om=np.exp(2j*np.pi/3);rows=[]
for d in D:
    A=np.array(d['SA']);n=A.shape[1];r=A.shape[0];N=3**r;idx=np.arange(N);pw=3**np.arange(r);S=idx[:,None]//pw%3
    W=np.array([[1-2*((j>>(4-k))&1) for k in range(5)] for j in range(32) if j.bit_count()%2==0 and j]);c=(-W[:,4])%3
    if n==16:c=np.r_[c,0]
    v=np.array(d['vs']);v=np.where(v==2,-1,v);C=np.array(d['C']);M=np.array(d['mixed']);phi0=np.array(d['phase'])*2*np.pi/3
    def amps(phi):
        z=np.exp(1j*v@phi);return np.array([C@z,M@z])
    def fun(phi):
        z=amps(phi);z=z/np.array([sum(C),sum(abs(M))]);return np.r_[z.real,z.imag]
    best=None
    for j in range(20):
        p=phi0 if j==0 else rng.uniform(-np.pi,np.pi,n)
        sol=least_squares(fun,p,max_nfev=350,ftol=1e-13,xtol=1e-13,gtol=1e-13)
        if best is None or np.linalg.norm(sol.fun)<np.linalg.norm(best.fun):best=sol
        if np.linalg.norm(best.fun)<1e-10:break
    phi=best.x;z=amps(phi)
    diag=2*np.count_nonzero(S,axis=1);P=[((S+A[:,i])%3)@pw for i in range(n)]
    def exact(p,h):
        E=[]
        for q in range(3):
            H=np.diag(diag.astype(complex))
            for i in range(n):
                a=-h*np.exp(1j*(p[i]+2*np.pi*q*c[i]/3));H[P[i],idx]+=a;H[idx,P[i]]+=a.conjugate()
            E.append(eigh(H,subset_by_index=[0,1],eigvals_only=True,check_finite=False))
        E=np.array(E);J=-np.dot(E[:,0],om**(-np.arange(3)))/3
        return J,float(min(E[:,1])-max(E[:,0]))
    rr=[]
    for h in [.025,.05,.1,.2]:
        J,gap=exact(phi,h);J0,gap0=exact(phi0,h)
        rr.append(dict(h=h,J_abs=float(abs(J)),J_discrete_abs=float(abs(J0)),gap=gap))
    row=dict(name=d['name'],phases=(phi%(2*np.pi)).tolist(),objective=float(np.linalg.norm(best.fun)),leading_abs=float(abs(z[0])),mixed_abs=float(abs(z[1])),baseline_mixed_abs=float(abs(amps(phi0)[1])),rows=rr)
    rows.append(row);print(json.dumps(row),flush=True)
out=dict(rows=rows,scope='Numerically optimized continuous hopping phases for third-order and g²h³ fifth-order mixed coefficient using prior path sums. Exact separate hopping quotient retains pure higher-order effects. No simultaneous full Hamiltonian or robustness theorem.')
(root/'data/toe_20261201e_continuous_phase_cancel.json').write_text(json.dumps(out,indent=2)+'\n')
