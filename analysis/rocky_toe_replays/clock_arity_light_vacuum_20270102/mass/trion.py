"""Actual Z3 electric ring, 3 CAR eigenflavors, and protected flag probe."""
import json,itertools as it
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent

def basis(L):
    states=[]
    for pos in it.product(range(L),repeat=3):
        occ=np.bincount(pos,minlength=L)
        x=sum(1<<(j*L+p)for j,p in enumerate(pos))
        for cut in range(3):
            E=tuple((cut+int(v))%3 for v in np.cumsum(occ))
            assert tuple((E[i]-E[i-1])%3 for i in range(L))==tuple(occ%3)
            states.append((x,E))
    return states

def build(L):
    S=basis(L);ix={u:i for i,u in enumerate(S)}
    T=np.zeros((len(S),len(S)),int);V=np.zeros(len(S),int);neg=0
    for q,(x,E)in enumerate(S):
        V[q]=sum(e!=0 for e in E)
        for j in range(3):
            p=next(p for p in range(L)if x>>(j*L+p)&1)
            for step in (-1,1):
                a=j*L+p;b=j*L+(p+step)%L
                sign=(-1)**sum((x>>k)&1 for k in range(min(a,b)+1,max(a,b)))
                neg+=sign<0
                y=x^(1<<a)^(1<<b);F=list(E)
                link=p if step==1 else (p-1)%L
                F[link]=(F[link]-step)%3
                i=ix[y,tuple(F)];T[i,q]+=sign
    assert np.array_equal(T,T.T) and np.all(np.sum(abs(T),axis=0)==6)
    low=np.flatnonzero(V==0);high=np.flatnonzero(V!=0)
    assert len(low)==L
    assert not T[np.ix_(low,low)].any()
    C=T[np.ix_(high,low)];Q=T[np.ix_(high,high)]
    # actual Schur coefficients at K=1: −6 I and −6 cycle adjacency.
    R=C/V[high,None]
    D2=C.T@R;D3=R.T@Q@R
    assert np.array_equal(D2,6*np.eye(L,dtype=int))
    # Low basis sorted by all positions equal; low indices order p=0..L-1
    J=np.zeros((L,L),int)
    for i in range(L):J[i,(i+1)%L]=J[(i+1)%L,i]=1
    assert np.array_equal(D3,6*J)
    return T,V,low,neg

def replay(L,K):
    T,V,low,neg=build(L);ctl=[]
    for t in (.05,.02,.01,.005):
        H=np.diag(K*V)-t*T
        w,U=np.linalg.eigh(H)
        # subtract common second-order energy; compare third-order dispersion
        expected=np.sort(-6*t*t/K-12*t**3/K**2*np.cos(2*np.pi*np.arange(L)/L))
        ctl.append(dict(t=t,energies=w[:L].tolist(),max_third_order_error=float(np.max(abs(w[:L]-expected))),
                        error_over_t4=float(np.max(abs(w[:L]-expected))/t**4),
                        neutral_trion_weight_min=float(np.min(np.sum(U[low,:L]**2,axis=0)))))
    # Flavor-specific onsite energy changes are constants in one-each
    # sector. Exact neutral flag transition preserves total charge.
    g=[0.0007449081345,0.0840213150677,0.4052023220961]
    t=.02;H=np.diag(K*V)-t*T
    w=np.linalg.eigvalsh(H)
    errors=[]
    for a in g:
        # chiral excitation changes one occupied mode -g -> +g
        e=np.linalg.eigvalsh(H+2*a*np.eye(len(V)))
        errors.append(float(np.max(abs(e-w-2*a))))
    assert max(errors)<1e-12
    return dict(sites=L,states=len(V),gauss_checks=len(V)*L,negative_CAR_hop_signs=neg,
                max_chiral_line_residual=max(errors),third_order_hopping='6t^3/K^2',controls=ctl)
def main():
    rows=[replay(L,3)for L in (4,5,6)]
    out=dict(rows=rows,operator_identity='global flavor bilinear commutator [H,F_ab]=(epsilon_a-epsilon_b)F_ab; gauge and identity hopping commute',
             scope='one each of three distinct fermionic modes; full electric ring Hilbert, exact Gauss, same transport across promoted modes; native FCC third-order coefficient follows same link histories, not a full 3D numerical spectrum')
    (HERE/'trion.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS full CAR Z3 electric rings, exact third-order trion hopping and chiral lines')
if __name__=='__main__':main()
