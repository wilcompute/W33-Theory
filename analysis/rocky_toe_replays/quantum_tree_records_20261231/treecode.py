"""K4 dual Slater / quantum-erased particle loss. Run with numpy only."""
from itertools import combinations
import numpy as np
import json
from pathlib import Path

a=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
edges=list(combinations(range(4),2))
D=np.stack([a[i]-a[j] for i,j in edges],1)
o=np.array([edges.index(tuple(x for x in range(4) if x not in pair)) for pair in edges])
S=np.diag([1,-1,1,1,-1,1])@np.eye(6)[o]
three=list(combinations(range(6),3)); two=list(combinations(range(6),2))
C=[]
for e in range(6):
    op=np.zeros((15,20))
    for i,t in enumerate(three):
        if e in t:op[two.index(tuple(j for j in t if j!=e)),i]=(-1)**t.index(e)
    C.append(op)
C=np.array(C)
def detstate(V):
    return np.array([np.linalg.det(V[list(t),:]) for t in three])
def subspaces(z):
    B=np.sqrt(z)[:,None]*D.T
    U,_,_=np.linalg.svd(B,full_matrices=True)
    return U[:,:3],U[:,3:]
def fidelity(p):
    return .5+np.sqrt(p*(1-p)).sum()/6
def test():
    cov=np.eye(6)/4
    for i,j in combinations(range(6),2):
        if set(edges[i])&set(edges[j]):cov[i,j]=cov[j,i]=-1/16
    assert np.array_equal(D@D.T,16*np.eye(3))
    assert np.array_equal(S@S,np.eye(6))
    assert np.array_equal(S@(D.T@D)@S.T,16*np.eye(6)-D.T@D)
    rows=[]; residual=0.; checks=0
    rng=np.random.default_rng(42)
    zs=[np.ones(6),np.array([1,2,3,4,5,6.]),np.array([1,1,1,1,1,16.])]
    zs.extend(np.exp(rng.uniform(-2,2,6)) for _ in range(30))
    for z in zs:
        U,V=subspaces(z);P=U@U.T;Q=V@V.T;A=np.stack([detstate(U),detstate(V)],1)
        W=np.concatenate([U+V,U-V],1)/np.sqrt(2)
        B=np.einsum('ij,jkl->ikl',W.T,C)
        _,Vdual=subspaces(1/z[o]);duality=S@P@S.T-Vdual@Vdual.T
        residual=max(residual,np.max(abs(duality)));checks+=36
        for ops in [C,B]:
            outputs=np.einsum('eij,ja->eia',ops,A)
            gram=np.einsum('eia,fib->efab',outputs.conj(),outputs)
            one=ops is C
            M=P if one else W.T@P@W
            N=Q if one else W.T@Q@W
            expected=np.zeros_like(gram)
            expected[:,:,0,0]=M;expected[:,:,1,1]=N
            residual=max(residual,np.max(abs(gram-expected)));checks+=144
            eff=[]
            for e in range(6):
                L=outputs[e]/np.sqrt(3)
                # Measurement-dependent logical recovery by adjoint of isometry
                R=L@np.diag(1/np.sqrt(np.diag(L.T@L)))
                residual=max(residual,np.max(abs(R.T@R-np.eye(2))));checks+=4
                eff.append(abs(np.trace(R.T@L))**2/4)
            target=fidelity(np.diag(M))
            residual=max(residual,abs(target-sum(eff)));checks+=1
            if not one:assert abs(target-1)<1e-12
        t=np.array([np.prod(z[list(x)]) if abs(np.linalg.det(D[:,list(x)]))>1e-5 else 0 for x in three])
        occupation=np.array([[int(e in T) for e in range(6)] for T in three])
        p=occupation.T@t/t.sum()
        residual=max(residual,np.max(abs(p-P.diagonal())));checks+=6
        rows.append({'z':z.tolist(),'fixed_fidelity':fidelity(P.diagonal()),'matched_fidelity':fidelity((W.T@P@W).diagonal())})
    u=np.array([1,-1,2,-2,3,-3.]);limit=np.linalg.norm(cov@u)**2/6
    scaling=[]
    for eps in [.1,.05,.01,.005,.001,.0001]:
        U,_=subspaces(np.exp(eps*u));f=fidelity(np.diag(U@U.T))
        scaling.append([eps,(1-f)/eps**2])
    assert abs(scaling[-1][1]-limit)<1e-3
    # Exact rank of unknown-loss channels: 3 each, orthogonal environments, 
    # two-electron natural cut and cycle survivor spaces disjoint.
    U,V=subspaces(np.ones(6)); A=np.stack([detstate(U),detstate(V)],1)
    L=np.einsum('eij,ja->eia',C,A)/np.sqrt(3)
    env0=L[:,:,0]@L[:,:,0].T;env1=L[:,:,1]@L[:,:,1].T
    assert abs(np.trace(env0@env1))<1e-15
    assert np.linalg.matrix_rank(env0,tol=1e-10)==np.linalg.matrix_rank(env1,tol=1e-10)==3
    # Full loss from a superposition dephases upon tracing unobserved loss mode:
    cross=L[:,:,0].T@L[:,:,1]
    assert np.max(abs(cross))<1e-13
    # 2-body logical parent n_cut*(3-n_cut) in N=3 sector; h_u=sum_e,f P_ef c_e^dag c_f.
    NC=np.einsum('ef,eai,faj->ij',U@U.T,C,C)
    H=NC@(3*np.eye(20)-NC)
    spec=np.linalg.eigvalsh(H)
    assert np.max(abs(spec-np.array([0]*2+[2]*18)))<1e-12
    assert np.max(abs(H@A))<1e-12
    # Uniform coherent cut-cycle switch; each intermediate code retains edge-flag KL.
    pulse=[]
    for t in np.linspace(0,np.pi/2,33):
        Wt=np.cos(t)*np.eye(6)-1j*np.sin(t)*S
        At=np.stack([detstate(Wt@U),detstate(Wt@V)],1)
        Lt=np.einsum('eij,ja->eia',C,At)
        Gt=np.einsum('eia,eib->eab',Lt.conj(),Lt)
        residual=max(residual,np.max(abs(Gt-np.eye(2)[None]/2)));checks+=24
        pulse.append(abs((A.conj().T@At)[1,0])**2)
    assert abs(pulse[-1]-1)<1e-12
    assert residual<1e-12
    return dict(weight_cases=len(zs),checks=checks,residual=residual,opposite_edge_involution=S.astype(int).tolist(),weighted_rows=rows[:3],lowest_fixed_fidelity=min(r['fixed_fidelity'] for r in rows),fidelity_scaling=scaling,quadratic_limit=limit,unflagged_entanglement_fidelity=.5,pulse_cases=len(pulse),pulse_final_logical_flip=pulse[-1],logical_parent_spectrum={'0':2,'2':18})
if __name__=='__main__':
    result=test()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
