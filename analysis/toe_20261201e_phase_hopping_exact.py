"""Full hopping quotient with optimized phase characters, absolute energy and gap."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from pathlib import Path
from scipy.linalg import eigh
root=Path(__file__).resolve().parents[1]
D=[{"name":"balanced","SA":[[0,0,0,0,0,0,0,1,2,2,1,2,1,1,2],[0,0,0,1,2,2,1,0,0,0,0,2,1,1,2],[0,1,2,0,0,2,1,0,0,2,1,0,0,1,2],[1,0,2,0,2,0,1,0,2,0,1,0,1,0,2],[0,1,2,1,2,2,1,1,2,2,1,2,1,2,1]],"phase":[2,2,2,1,0,0,0,2,0,0,0,1,0,0,0],"vs":[[1,1,1,0,0,0,0,0,0,0,0,0,0,0,0],[1,0,0,1,1,0,0,0,0,0,0,0,0,0,0],[1,0,0,0,0,2,2,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,1,1,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0,2,2,0,0,0,0],[1,0,0,0,0,0,0,0,0,0,0,2,2,0,0],[1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],[0,1,0,0,0,0,0,0,0,0,0,2,0,2,0],[0,1,0,0,0,0,0,0,0,0,0,0,1,0,1],[0,0,2,0,0,0,0,0,0,0,0,2,0,0,1],[0,0,0,1,0,0,0,0,0,2,0,0,0,2,0],[0,0,0,1,0,0,0,0,0,0,1,0,0,0,1],[0,0,0,0,2,0,0,0,0,2,0,0,0,0,1],[0,0,0,0,0,2,0,1,0,0,0,0,0,2,0],[0,0,0,0,0,2,0,0,2,0,0,0,0,0,1],[0,0,0,0,0,0,1,1,0,0,0,0,0,0,1]],"C":[0.5,0.5,0.3333333333333333,0.5,0.3333333333333333,0.3333333333333333,0.25,0.1875,0.1375,0.1222222222222222,0.1875,0.1375,0.1222222222222222,0.1875,0.1222222222222222,0.1375]},{"name":"local8+6","SA":[[0,0,0,0,0,0,0,1,2,2,1,2,1,1,2,0],[0,0,0,1,2,2,1,0,0,0,0,2,1,1,2,0],[0,1,2,0,0,2,1,0,0,2,1,0,0,1,2,0],[1,0,2,0,2,0,1,0,2,0,1,0,1,0,2,0],[0,1,0,1,0,0,1,1,0,0,1,0,1,2,1,1],[0,0,2,0,2,2,0,0,2,2,0,2,0,0,0,2]],"phase":[1,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0],"vs":[[1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0],[0,1,0,0,0,0,0,0,0,0,0,0,1,0,1,0],[0,0,0,1,0,0,0,0,0,0,1,0,0,0,1,0],[0,0,0,0,0,0,1,1,0,0,0,0,0,0,1,0]],"C":[0.25,0.1375,0.1375,0.1375]}]
om=np.exp(2j*np.pi/3);rows=[]
for d in D:
    A=np.array(d['SA']);n=A.shape[1];r=A.shape[0];N=3**r;idx=np.arange(N);pw=3**np.arange(r);S=idx[:,None]//pw%3
    # Solve c dual to all minimal representatives, c= -w5 on physical coordinates.
    W=np.array([[1-2*((j>>(4-k))&1) for k in range(5)] for j in range(32) if j.bit_count()%2==0 and j])
    c=(-W[:,4])%3
    if n==16:c=np.r_[c,0]
    assert np.all(np.array(d['vs'])@c%3==1)
    diag=2*np.count_nonzero(S,axis=1);P=[((S+A[:,i])%3)@pw for i in range(n)]
    for kind,p in [('unphased',np.zeros(n,int)),('optimized',np.array(d['phase']))]:
        coeff=sum(a*om**(int(v@p)%3) for a,v in zip(d['C'],np.array(d['vs'])))
        for h in [.01,.025,.05,.1,.15,.2]:
            levels=[]
            for q in range(3):
                H=np.diag(diag.astype(complex))
                for i in range(n):
                    z=-h*om**int((p[i]+q*c[i])%3);H[P[i],idx]+=z;H[idx,P[i]]+=z.conjugate()
                e=eigh(H,subset_by_index=[0,1],eigvals_only=True,check_finite=False);levels.append(e)
            e=np.array(levels);J=-np.dot(e[:,0],om**(-np.arange(3)))/3
            row=dict(code=d['name'],kind=kind,h=h,dimension=N,J_abs=float(abs(J)),phase=float(np.angle(J)),leading_abs=float(abs(coeff)*h**3),relative_to_leading=float(abs(J)/(abs(coeff)*h**3)),band_spread=float(np.ptp(e[:,0])),gap=float(min(e[:,1])-max(e[:,0])),E=e.tolist())
            rows.append(row);print(json.dumps(row),flush=True)
out=dict(rows=rows,scope='Exact full single-hopping-process syndrome quotient with complex site drive phases. Matter not simultaneous; gauge electric omitted. Distinct phases are physical relative to fixed stabilizer sector; not an all-volume topological proof.')
(root/'data/toe_20261201e_phase_hopping_exact.json').write_text(json.dumps(out,indent=2)+'\n')
