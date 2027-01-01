"""Quantum apex gluing; actual Lorentzian hinge geometry and soft deformation."""
import numpy as np
from itertools import combinations,product,permutations
from collections import defaultdict
import sympy as s
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.optimize import lsq_linear
from pathlib import Path
import json

def setup(cells):
    E=[]
    for i,j in combinations(range(len(cells)),2):
        fs=tuple(sorted(set(cells[i])&set(cells[j])))
        if len(fs)==4:
            E.append((i,j,list(combinations(fs,2))))
    return E

def patterns(cells):
    N=len(cells); A=np.array(list(product(range(5),repeat=N)))
    geom=np.array(cells)[np.arange(N),A]
    E=setup(cells)
    # full-star intervals normalized by s0=2/3. Per-edge mismatch squared at q=0.
    costs=np.zeros(len(A),int); mis=np.zeros(len(A),int)
    for i,j,faceedges in E:
        e=np.zeros(len(A),int)
        for a,b in faceedges:
            li=(geom[:,i]!=a)&(geom[:,i]!=b)
            lj=(geom[:,j]!=a)&(geom[:,j]!=b)
            e+=li!=lj
        costs+=e;mis+=e>0
    return A,geom,E,costs,mis

def quantum(cells):
    A,geom,E,costs,mis=patterns(cells);n=len(cells);d=len(A)
    minima=np.flatnonzero(costs==costs.min())
    # local complete-graph apex flip, no fitted energy preference.
    B=sp.csr_matrix(np.ones((5,5))-np.eye(5));T=sp.csr_matrix((d,d))
    for i in range(n):
        T=T+sp.kron(sp.kron(sp.eye(5**i),B),sp.eye(5**(n-i-1)),format='csr')
    rows=[]
    for g in (.02,.1,.3,1.):
        H=sp.diags(costs.astype(float))-g*T
        e,v=eigsh(H,k=3,which='SA',tol=1e-10,v0=np.random.default_rng(19).normal(size=d))
        order=np.argsort(e);e=e[order];v=v[:,order]
        # Uniform start is in the invariant representation and avoids admixture
        # of almost degenerate nontrivial permutation sectors in the ground vector.
        e0,v0=eigsh(H,k=1,which='SA',tol=1e-12,v0=np.ones(d)/np.sqrt(d))
        assert abs(e0[0]-e[0])<1e-8
        p=v0[:,0]**2
        apexfrac=float(p@(geom==5).mean(axis=1))
        # All six labels are symmetry-equivalent on the closed boundary;
        # Perron uniqueness fixes this observable exactly (not just numerically).
        if n==6:
            assert abs(apexfrac-1/6)<1e-6
            apexfrac=1/6
        rows.append(dict(g=g,energy=float(e[0]),gap=float(e[1]-e[0]),minimum_weight=float(p[minima].sum()),face_cost=float(p@costs),mismatch=float(p@mis),apex5_fraction=apexfrac))
    return dict(cells=n,faces=len(E),dimension=d,classical_energy=int(costs.min()),classical_degeneracy=len(minima),minimum_mismatch=int(mis[minima].min()),classical_histogram={str(k):int(np.sum(costs==k)) for k in np.unique(costs)},quantum=rows)

def soft(cells):
    A,geom,E,costs,mis=patterns(cells);n=len(cells)
    # Pure q contrast deform: a=q*s; fixed base s.
    # squared mismatch sum plus lambda*sum q²; q in [-.5,.24], never crosses null hinge q=.25.
    # For fixed apex pattern all terms are affine in q. Use exact unconstrained solve or bounded LS.
    # Enumerate all at zero elastic penalty and lambda=1,10. Cost /s².
    rows=[]
    for lam in (0.,1.,10.):
       best=1e99; bestq=None;bestapex=None; solved=0
       # By per-incompatible facet lower bound at fixed s: at least 3*(1-.24)^2 for one apex omitted,
       # or 4*(1-.24)^2 for two shared distinct. So cost >= .76²*costs; prune safely.
       for k in np.argsort(costs):
           if costs[k]*.76**2>best+1e-12:break
           p=geom[k];r=[];b=[]
           for i,j,faceedges in E:
             for a,c in faceedges:
                ai=p[i] in (a,c);aj=p[j] in (a,c)
                row=np.zeros(n);row[i]=ai;row[j]=-aj
                r.append(row);b.append(float(ai)-float(aj))
           if lam:
             r.extend(np.sqrt(lam)*np.eye(n));b.extend(np.zeros(n))
           R=np.array(r);B=np.array(b)
           fit=lsq_linear(R,B,bounds=(-.5,.24),tol=1e-12)
           val=float(np.linalg.norm(R@fit.x-B)**2); solved+=1
           if val<best-1e-11:best=val;bestq=fit.x.tolist();bestapex=p.tolist()
       rows.append(dict(elastic_lambda=lam,minimum_energy=best,q=bestq,apex=bestapex,solved=solved))
    return rows

def hinge():
    q=s.symbols('q', real=True);f=q-s.Rational(1,2)
    G=s.eye(4)/2+f*s.ones(4)
    H=G[:2,:2];N=G[2:,2:]-G[2:,:2]*H.inv()*G[:2,2:]
    cos=s.factor(N[0,1]/N[0,0])
    assert cos==(2*q-1)/(2*(3*q-1)) or s.simplify(cos-(2*q-1)/(2*(3*q-1)))==0
    r,b=s.symbols('r b',positive=True)
    B=s.Matrix([[0]]) # use exact inverse-Laplacian comparison to symbolic intervals
    L=s.zeros(5)
    for i,j in combinations(range(5),2):
        w=-r if i==0 else b
        L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
    M=(L+s.ones(5)/5).inv()-s.ones(5)/5
    base=s.factor(M[1,1]+M[2,2]-2*M[1,2]);apex=s.factor(M[0,0]+M[1,1]-2*M[0,1])
    assert s.simplify(base-2/(4*b-r))==0 and s.simplify(apex-(r-b)/(r*(4*b-r)))==0
    rows=[]
    for qq in (-10.,-1.,-.5,0.,.1,.2,.24):
        c=float(cos.subs(q,qq));delta=2*np.pi-3*np.arccos(c)
        rows.append(dict(q=qq,cosine=c,deficit=float(delta)))
    assert abs(rows[3]['deficit']-np.pi)<1e-12
    return dict(base=str(base),apex=str(apex),ratio=str(s.factor(apex/base)),angle_cos=str(cos),normal_norm=str(s.factor(N[0,0])),cone_internal_hinges=10,incident_simplices=3,null_star_hinge_area=1/6,null_star_deficit=float(np.pi),all_q_lower_deficit=float(2*np.pi-3*np.arccos(1/3)),samples=rows)
def tunneling(cells):
    A,G,E,costs,mis=patterns(cells)
    M=np.flatnonzero(costs==12)
    majority=[int(np.bincount(G[i]).argmax()) for i in M]
    assert all(np.count_nonzero(G[i]==m)==5 for i,m in zip(M,majority))
    idx={tuple(a):i for i,a in enumerate(G)}
    paircoeff=[]
    for x,y in combinations(range(len(M)),2):
        a,b=G[M[x]],G[M[y]]
        diff=np.flatnonzero(a!=b)
        if majority[x]==majority[y]:
            assert len(diff)==1
            continue
        assert len(diff)>=4
        if len(diff)>4:continue
        coeff=s.Rational(0);denoms=[]
        for order in permutations(diff):
            c=a.copy();ds=[]
            for i in order[:-1]:
                c[i]=b[i];ds.append(int(costs[idx[tuple(c)]]-12))
            assert min(ds)>0
            denoms.append(ds)
            coeff+=s.Rational(1,int(s.prod(ds)))
        paircoeff.append(coeff)
    assert len(paircoeff)==15 and len(set(paircoeff))==1
    amp=paircoeff[0]/5 # expectation in normalized K5 uniform intragroup ground state
    return dict(intergroup_pairs=len(paircoeff),min_hamming=4,histories=24,bare_coefficient=str(paircoeff[0]),group_coefficient=str(amp),predicted_gap_coefficient=str(6*amp),value=float(6*amp),sample_denominators=denoms[:3])
def main():
    cone=[tuple(t)+(5,) for t in combinations(range(5),4)]
    boundary=list(combinations(range(6),5))
    return dict(hinge=hinge(),cone=quantum(cone),boundary=quantum(boundary),soft_boundary=soft(boundary),tunneling=tunneling(boundary))
if __name__=='__main__':
    r=main();print(json.dumps(r,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
