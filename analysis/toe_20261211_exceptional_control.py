"""Exact two-site controllability on exceptional four-carrier multiplicity spaces."""
import sys
import numpy as np
import sympy as sp
from itertools import combinations,permutations,product
from scipy.sparse import coo_matrix,csr_matrix
from scipy.linalg import eigh
import toe_20261211_e8_full_intertwiner_optimal as e8
from fractions import Fraction as F

def mod(A,p):
    return np.array([[int(sp.numer(v))*pow(int(sp.denom(v)),-1,p)%p for v in row] for row in A.tolist()],dtype=np.int64)
def closure(gens,p=1009):
    n=gens[0].rows;G=[mod(x,p) for x in gens];basis={};todo=[]
    def add(A):
        v=A.ravel().copy()%p
        for i,b in basis.items():
            if v[i]:v=(v-v[i]*b)%p
        ix=np.flatnonzero(v)
        if not len(ix):return
        i=int(ix[0]);v=v*pow(int(v[i]),-1,p)%p;basis[i]=v;todo.append(v.reshape(n,n))
    for a in G:add(a)
    for a in todo:
        if len(basis)==n*n:break
        for g in G:
            add((a@g-g@a)%p)
            if len(basis)==n*n:break
    return len(basis)


def synth(G,ops,seed,target):
    from scipy.optimize import least_squares
    g=np.array(G,float);ev,U=eigh(g);S=(U*np.sqrt(ev))@U.T;Si=(U/np.sqrt(ev))@U.T
    P=[S@np.array(a,float)@Si for a in ops];n=len(g)
    assert max(np.linalg.norm(a-a.T) for a in P)<1e-10
    P=[(a+a.T)/2 for a in P];s=S@np.array(seed,complex);s/=np.linalg.norm(s)
    t=S@np.array(target,complex);t/=np.linalg.norm(t)
    rng=np.random.default_rng(20261211+n);steps=8*n
    seq=rng.integers(len(P),size=steps);A=[P[i] for i in seq];I=np.eye(n)
    def calc(x,jac=False):
        e=np.exp(1j*x);v=[s]
        for a,z in zip(A,e):v.append(v[-1]+(z-1)*(a@v[-1]))
        if not jac:
            y=v[-1]-t;return np.r_[y.real,y.imag]
        D=np.zeros((n,steps),complex);Suf=I.astype(complex)
        for j in reversed(range(steps)):
            a=A[j];D[:,j]=Suf@(1j*e[j]*(a@v[j]));Suf=Suf+(e[j]-1)*(Suf@a)
        return np.r_[D.real,D.imag]
    fit=least_squares(calc,rng.normal(size=steps),jac=lambda x:calc(x,True),max_nfev=300,gtol=1e-12,ftol=1e-12,xtol=1e-12)
    err=float(np.linalg.norm(calc(fit.x)));assert err<1e-7
    return dict(abstract_projector_pulses=steps,projector_indices=seq.tolist(),angles=fit.x.tolist(),state_error=err,overlap_fidelity=1-err**2,optim_evaluations=fit.nfev)

def E8():
    G,S,Q,QS,P=e8.matrices();G=e8.exactmat(G)
    S,Q,QS,P=map(e8.exactmat,(S,Q,QS,P))
    Pa=(G-S)/2;Ps=(G+S)/2-P;P248=Q-QS
    P3875=((Q+QS)/2-P+Ps/30)*sp.Rational(30,7)
    mats=[P,P248,P3875,Ps-P3875,Pa-P248]
    assert sum(mats,sp.zeros(16))==G
    ops=[G.inv()*m for m in mats]
    assert all(x*x==x for x in ops)
    allops=[];pairs=[]
    for a,b in combinations(range(1,5),2):
        perm=[a,b]+[i for i in range(5) if i not in (a,b)]
        # H columns are tensors with permuted slots; maps canonical pair to physical pair.
        T=G.inv()*e8.exactmat(e8.matrices(tuple(perm))[0])
        assert T.T*G*T==G
        arr=[T*x*T.inv() for x in ops];allops.extend(arr)
        pairs.append([int(sp.trace(x)) for x in arr])
    assert len({tuple(x) for x in allops})>5
    ranks=[closure(allops,p) for p in (1009,1013)]
    # Casimir and swap alone, and nearest-neighbour projectors.
    basic=[];nearest=[]
    for k,(a,b) in enumerate(combinations(range(1,5),2)):
        arr=allops[5*k:5*k+5]
        basic.extend([sum((sp.Rational(c)*x for c,x in zip(e8.CS,arr)),sp.zeros(16)),sum((s*x for s,x in zip(e8.SIGNS,arr)),sp.zeros(16))])
        if b-a==1:nearest.extend(arr)
    import json
    from pathlib import Path
    dat=json.loads((Path(e8.__file__).resolve().parents[1]/'data/toe_20261211_full_exceptional_tensor_results.json').read_text())['e8_full']
    tgt=np.array(dat['coefficient_real'])+1j*np.array(dat['coefficient_imag'])
    circuit=synth(G,nearest,np.eye(16)[0],tgt)
    return dict(circuit=circuit,dimension=16,pair_sector_ranks=pairs,full_pair_lie_ranks=ranks,casimir_swap_rank=closure(basic),nearest_pair_rank=closure(nearest))

def E6():
    d=27;D=np.zeros((d,d,d),dtype=np.int64)
    for b in range(3):
        for p in permutations(range(3)):
            t=tuple(b*9+3*i+p[i] for i in range(3));s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            for v in permutations(t):D[v]=s
    for i,j,k in product(range(3),repeat=3):
        for v in permutations((3*i+j,9+3*j+k,18+3*k+i)):D[v]=-1
    support=np.argwhere(D);arr=[]
    for r in range(4):
        coords=[];vals=[]
        for t in support:
            for a in range(d):
                x=list(t);x.insert(r,a);coords.append(x+[a]);vals.append(D[tuple(t)])
        arr.append((np.array(coords),np.array(vals)))
    for pairing in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        coords=[];vals=[]
        for a,x,y in support:
            for i,j in np.argwhere(D[:,:,x]):
                for k,l in np.argwhere(D[:,:,y]):
                    u=np.zeros(5,int);u[list(pairing)]=[i,j,k,l];u[4]=a;coords.append(u);vals.append(D[a,x,y]*D[i,j,x]*D[k,l,y])
        arr.append((np.array(coords),np.array(vals)))
    def mat(a,ij,swap=False):
        coords,vals=a;u,v=ij if not swap else ij[::-1]
        row=coords[:,u]*d+coords[:,v];col=np.ravel_multi_index(coords[:,[i for i in range(5) if i not in ij]].T,(d,)*3)
        return coo_matrix((vals,(row,col)),shape=(d*d,d**3)).tocsr()
    D=csr_matrix(D.reshape(d*d,d));ops=[];nearest=[];ranks=[];target=None
    for ij in combinations(range(4),2):
        W=[mat(a,ij) for a in arr];WS=[mat(a,ij,True) for a in arr]
        gram=lambda X,Y:sp.Matrix([[int(x.multiply(y).sum()) for y in Y] for x in X])
        G=gram(W,W);piv=G.rref()[1];assert len(piv)==6
        if target is None:
            import json
            from pathlib import Path
            dat=json.loads((Path(e8.__file__).resolve().parents[1]/'data/toe_20261211_full_exceptional_tensor_results.json').read_text())['e6_projective']['E6_optimal']
            w=dat['weight'];g0=np.array(G,float);a=np.array([1,1,1,1,0,0,0]);b=np.array([0,0,0,0,1,-2,1]);raw=np.sqrt(w/(a@g0@a))*a+np.sqrt((1-w)/(b@g0@b))*b
            target=np.linalg.solve(g0[np.ix_(piv,piv)],g0[list(piv)]@raw)
        W=[W[i] for i in piv];WS=[WS[i] for i in piv];G=gram(W,W);S=gram(W,WS);P=gram([D.T@x for x in W],[D.T@x for x in W])/10
        A=[G.inv()*x for x in [P,(G+S)/2-P,(G-S)/2]]
        assert all(x*x==x for x in A) and sum(A,sp.zeros(6))==sp.eye(6)
        ops.extend(A);ranks.append([int(sp.trace(x)) for x in A])
        if ij[1]-ij[0]==1:nearest.extend(A)
    circuit=synth(G,nearest,np.eye(6)[0],target)
    return dict(circuit=circuit,dimension=6,pair_sector_ranks=ranks,full_pair_lie_ranks=[closure(ops,p) for p in (1009,1013)],nearest_pair_rank=closure(nearest))
if __name__=='__main__':
    import json
    print(json.dumps(dict(E6=E6(),E8=E8()),indent=2))
