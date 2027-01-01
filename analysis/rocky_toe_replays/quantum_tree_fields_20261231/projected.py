"""Exact overlap obstruction and disjoint-cell dressed dynamics."""
import numpy as np
from itertools import combinations
from pathlib import Path
import json, sympy as s
from scipy.linalg import eigvalsh

def code():
    a=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    D=np.array([a[i]-a[j] for i,j in combinations(range(4),2)]).T
    S=np.diag([1,-1,1,1,-1,1])[:,::-1]
    assert np.array_equal(D@D.T,16*np.eye(3))
    occ=list(combinations(range(6),3))
    C=np.array([[int(s.Matrix(M[:,x]).det())//16 for M in (D,D@S)] for x in occ],dtype=int)
    assert np.array_equal(C.T@C,16*np.eye(2))
    return occ,C

def lift(modes,n,N,occ,C):
    out=[i for i in range(n) if i not in modes]
    states=list(combinations(range(n),N)); lookup={x:i for i,x in enumerate(states)}
    cols=[]
    if 0<=N-3<=len(out):
        for ext in combinations(out,N-3):
            for l in range(2):
                v=np.zeros(len(states),dtype=int)
                for x,c in zip(occ,C[:,l]):
                    seq=[modes[i] for i in x]+list(ext)
                    sig=(-1)**sum(a>b for i,a in enumerate(seq) for b in seq[i+1:])
                    v[lookup[tuple(sorted(seq))]]=sig*c
                cols.append(v)
    A=np.array(cols).T if cols else np.zeros((len(states),0),dtype=int)
    assert np.array_equal(A.T@A,16*np.eye(A.shape[1]))
    return A

def overlaps(occ,C):
    rows=[]
    for kind,A,B in [
      ('disjoint',list(range(6)),list(range(6,12))),
      ('edge',list(range(6)),[0,6,7,8,9,10]),
      ('face',list(range(6)),[0,1,6,3,7,8]),
      ('opposite_pair',list(range(6)),[0,6,7,8,9,5]),
      ('same',list(range(6)),list(range(6)))]:
        n=max(A+B)+1
        for N in range(3,n-2):
            U,V=lift(A,n,N,occ,C),lift(B,n,N,occ,C)
            G=U.T@V
            # `singular^2` eigenvalues exact via smaller rational matrix.
            M=s.Matrix(G.T@G)/256
            eig=M.eigenvals()
            mx=max(float(x) for x in eig) if eig else 0.
            # s^2=1 iff common codewords. exact rational kernel rank.
            k=M.shape[0]-(M-s.eye(M.shape[0])).rank()
            if kind not in ('disjoint','same'):assert k==0 and mx<1
            rows.append(dict(kind=kind,particles=N,total_modes=n,rank_A=U.shape[1],rank_B=V.shape[1],max_cos2=mx,intersection=k,exact_spectrum={str(x):int(m) for x,m in eig.items()}))
    return rows

def occupations(occ,C):
    vals=[]
    for mask in range(1,63):
        k=np.array([sum((mask>>e)&1 for e in x) for x in occ])
        K=C.T@(k[:,None]*C)
        K2=C.T@((k*k)[:,None]*C)
        assert np.array_equal(K,np.eye(2)*8*mask.bit_count())
        assert np.array_equal(K2,np.eye(2)*K2[0,0])
        v=s.Rational(int(K2[0,0]),16)-s.Rational(mask.bit_count(),2)**2
        assert v>0
        # Take signed exact orthogonal-complement leakage matrix with integer scale.
        L=16*k[:,None]*C-C@K
        assert np.array_equal(L.T@L,np.eye(2)*int(4096*v))
        vals.append(dict(mask=mask,size=mask.bit_count(),variance=str(v)))
    return vals

def virtual():
    # For opposite payloads, six matched mode pairs each have exactly one particle.
    # One-particle-per-rail Fock sign is set by fixed rail ordering.
    W=np.zeros((64,64))
    for i in range(64):
       for b in range(6): W[i,i^(1<<b)]=-1
    P0=np.zeros(64);P0[1:63]=2
    rows=[]
    # six-hop amplitude independently from exact symmetric hypercube reduction.
    for t in (.3,.2,.1,.05,.025):
        # In the 7-shell symmetric subspace, ground/split measured even at tiny t.
        H=np.diag([0.,2,2,2,2,2,0.])
        for k in range(6):H[k,k+1]=H[k+1,k]=-t*np.sqrt((k+1)*(6-k))
        E,V=np.linalg.eigh(H)
        Efull=eigvalsh(np.diag(P0)+t*W)
        assert np.max(np.abs(E[:2]-Efull[:2]))<1e-12
        split=E[1]-E[0]; effective=split/2
        # 6! shortest paths, five denominators -2.
        rows.append(dict(t=t,mean_energy=float((E[0]+E[1])/2),mean_energy_scaled=float((E[0]+E[1])/2/t**2),amplitude=float(effective),amplitude_scaled=float(effective/t**6),endpoint_weight=float(np.sum(V[[0,6],0]**2))))
    return rows
def main():
    occ,C=code()
    r=dict(subsets=occupations(occ,C),overlaps=overlaps(occ,C),dressed=virtual(),analytic_second_order=-3,analytic_sixth_order=22.5)
    assert next(x for x in r['overlaps'] if x['kind']=='disjoint' and x['particles']==6)['intersection']==4
    assert all(abs(x['amplitude_scaled']-22.5)<1 for x in r['dressed'][-2:])
    return r
if __name__=='__main__':
    r=main(); print(json.dumps(r,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
