"""Full effective Z3 gauge-Higgs square torus, all magnetic fluxes and dynamical electric links."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from scipy.sparse.linalg import LinearOperator,eigsh
from pathlib import Path
root=Path(__file__).resolve().parents[1]
# After unitary gauge fixing matter: link qutrits, A_v oriented star shift,
# B_p oriented plaquette phase, hopping Z_l, electric X_l.
rows=[]
for L,M in [(2,2),(2,3)]:
    V=L*M;E=2*V;N=3**E;pw=3**np.arange(E,dtype=np.int64);idx=np.arange(N,dtype=np.int64)
    st=(idx[:,None]//pw%3).astype(np.int8)
    def edge(x,y,k):return 2*((x%L)*M+y%M)+k
    def shift(v):
        nz=np.flatnonzero(v);p=idx.copy()
        for j in nz:p+=(((st[:,j]+v[j])%3).astype(np.int64)-st[:,j])*pw[j]
        return p.astype(np.int32)
    stars=[];plaq=[]
    for x in range(L):
        for y in range(M):
            a=np.zeros(E,dtype=np.int8)
            for k in range(2):
                a[edge(x,y,k)]+=1;a[edge(x-(k==0),y-(k==1),k)]-=1
            stars.append(a)
            b=np.zeros(E,dtype=np.int8);b[edge(x,y,0)]+=1;b[edge(x+1,y,1)]+=1;b[edge(x,y+1,0)]-=1;b[edge(x,y,1)]-=1
            plaq.append(b)
    stars=np.array(stars);plaq=np.array(plaq);assert np.all(stars@plaq.T%3==0)
    ps=np.array([shift(s*a) for a in stars for s in [1,-1]])
    pe=np.array([shift(s*a) for a in np.eye(E,dtype=np.int8) for s in [1,-1]])
    flux=st@plaq.T%3;flat=(flux==0).all(1);assert flat.sum()==3**(V+1)
    mag=(np.where(flux==0,2,-1)).sum(1);link=np.where(st==0,2,-1).sum(1)
    # Two oriented Wilson winding labels.
    wx=st[:,[edge(x,0,0) for x in range(L)]].sum(1)%3
    wy=st[:,[edge(0,y,1) for y in range(M)]].sum(1)%3
    # Parameters selected independently; units J=1. Full magnetic excitations present.
    for g in ([1.,6.] if V==4 else [6.]):
        for u in ([0.,.05,.2,.5] if V==4 else [.2]):
            K=6.;diag=-link-K*mag
            def op(v):
                z=diag*v
                for p in ps:z-=g*v[p]
                if u:
                    for p in pe:z-=u*v[p]
                return z
            H=LinearOperator((N,N),matvec=op,dtype=float)
            # 10 levels; nonzero electric term mixes winding sectors.
            ev,Q=eigsh(H,k=12,which='SA',tol=1e-10,ncv=64 if V==4 else 40,v0=np.random.default_rng(12780).normal(size=N))
            j=np.argsort(ev);ev=ev[j];Q=Q[:,j];assert np.linalg.norm(Q.T@Q-np.eye(12),2)<1e-7
            probs=Q[:,0]**2;winding=[float(probs[flat&(wx==a)&(wy==b)].sum()) for a in range(3) for b in range(3)]
            row=dict(L=L,M=M,dimension=N,g=g,K=K,u=u,spread9=float(ev[8]-ev[0]),gap9=float(ev[9]-ev[8]),ground_gap=float(ev[1]-ev[0]),ground_flat=float(probs[flat].sum()),winding=winding,energy=ev.tolist(),residual=float(max(np.linalg.norm(op(Q[:,i])-ev[i]*Q[:,i]) for i in range(10))))
            rows.append(row);print(json.dumps(row),flush=True)
    if L==2 and M==2:
        # continue larger only at selected parameters to bound runtime
        pass
out=dict(rows=rows,scope='Full unitary-gauge effective link Hilbert space, not full microscopic code; 2x2 and 2x3, K/J=6 supplied. Nine-level separation is diagnostic, not proof that first nine always represent windings. No thermodynamic phase proof.')
(root/'data/toe_20261201d_dynamic_flux.json').write_text(json.dumps(out,indent=2)+'\n')
