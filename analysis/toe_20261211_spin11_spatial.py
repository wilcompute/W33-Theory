"""Exact strong anomalous Spin11 point and spatial propagation certificates."""
from itertools import product
from fractions import Fraction as F
from math import sqrt
import numpy as np
import json

def adiabatic():
    # Exact Sturm enclosures on the singlet ladder and comparison ladders
    # for every other C12,C10,charge sector.
    models=[(F(144),F(0)),(F(140),F(0)),(F(140),F(1)),(F(525,4),F(1,2)),(F(525,4),F(3,2))]
    ladders=[]
    for c,off in models:
        q=[-8+off+2*j for j in range(9) if -8+off+2*j<=8]
        diag=[x*x-c for x in q]
        sq=[max(0,c-x*x-10*x)*max(0,c-y*y+10*y) for x,y in zip(q,q[1:])]
        assert max(sq)<=152**2
        ladders.append((diag,sq))
    def eigen_interval(diag,sq,eps,j):
        b=[x*eps*eps for x in sq]
        def count(x):
            # Split reducible blocks at zero offdiagonal.
            n=0;p0=F(1);p1=diag[0]-x;sg=1
            if p1<0:n+=1;sg=-1
            for k in range(1,len(diag)):
                if b[k-1]==0:p0,p1=F(1),diag[k]-x;sg=1
                else:p0,p1=p1,(diag[k]-x)*p1-b[k-1]*p0
                if p1:
                    s=1 if p1>0 else -1
                    n+=s!=sg;sg=s
            return n
        lo,hi=F(-1000),F(1000)
        assert count(lo)==0 and count(hi)==len(diag)
        while hi-lo>F(1,10**7):
            m=(lo+hi)/2
            if count(m)>j:hi=m
            else:lo=m
        return lo,hi
    rows=[]
    for i in range(101):
        e=F(i,200);g=eigen_interval(*ladders[0],e,0);first=eigen_interval(*ladders[0],e,1)
        other=[eigen_interval(*l,e,0) for l in ladders[1:]]
        gap=min(x[0] for x in [first]+other)-g[1]
        rows.append(dict(epsilon=str(e),ground_interval=list(map(str,g)),global_gap_lower=float(gap)))
        assert gap>F(399,100)
    # Each ladder is 304-Lipschitz by row norm, so gap bound is
    # 608-Lipschitz; nearest sample distance <=1/400.
    bound=F(399,100)-F(608,400);assert bound==F(247,100)
    return dict(grid=rows,uniform_gap_lower=str(bound),scope='whole Fock space; exact rational Sturm enclosures and Lipschitz bound, 0<=epsilon<=1/2')

def run():
    W=[v for v in product((-1,1),repeat=6) if v.count(-1)%2==0]
    S={(0,)*6}
    for w in W:S|={tuple(a+b for a,b in zip(v,w)) for v in S}
    B={v[:5] for v in S if v[0]>=v[1]>=v[2]>=v[3]>=v[4]>=0}
    c=lambda v:sum(x*x+2*r*x for x,r in zip(v,(9,7,5,3,1)))
    assert len(S)==409985
    assert max(map(c,B))==544
    assert [v for v in B if c(v)==544]==[(16,0,0,0,0)]
    assert max(c(v) for v in B if v[0]%2)==531
    assert max(c(v) for v in B if not v[0]%2 and c(v)<544)==528
    # B5->D5 singlet interlacing: lambda2..5=0, so next singlet
    # Casimir <=7*16=112. Top irrep vector D5 has C10=9.
    assert max(c(v) for v in B if not any(v[1:]) and v[0]!=16)==448
    # B5 minuscule spinor product with symmetric rank8.
    cand=[tuple(x+y for x,y in zip((16,0,0,0,0),w)) for w in product((-1,1),repeat=5)]
    cand=sorted(v for v in cand if v[0]>=v[1]>=v[2]>=v[3]>=v[4]>=0)
    assert [c(v) for v in cand]==[531,631]
    # Exact gap18: ground -272, top D5 vector -254; other even
    # nonsinglets >=-2*(132-9), odd >=-2*(132.75-11.25).
    assert min(18,2*(136-112),2*(136-132+9),2*(136-F(531,4)+F(45,4)))==18
    assert 272-2*(F(531,4)-F(45,4))==29
    q=list(range(-8,9,2));a=[(144-x*x-10*x)*(144-y*y+10*y) for x,y in zip(q,q[1:])]
    rr=[1];p=[1]
    for i in range(8):
        rr.append(2*(-272-(q[i]**2-144))*rr[i]-(a[i-1]*rr[i-1] if i else 0));p.append(p[-1]*a[i])
    assert 2*(-272-(q[-1]**2-144))*rr[-1]-a[-1]*rr[-2]==0
    w=[F(x*x,y) for x,y in zip(rr,p)];w=[x/sum(w) for x in w]
    assert w==[F(i,7429) for i in (5,96,616,1760,2475,1760,616,96,5)]
    assert sum(x*(2*y)**2 for x,y in zip(w,q))==F(512,23)
    # Strong and weak atomic models: normalized addition/removal weights1/2.
    # Two-site projected neutral singlet comparator, two oriented pairs.
    # Pair creation norm4, each oriented singlet amplitude sqrt(8).
    rows=[]
    for E,gap in [(13,4),(29,18)]:
        for t in (.01,.1,.3):
            H=np.array([[0,sqrt(8)*t,sqrt(8)*t],[sqrt(8)*t,2*E,0],[sqrt(8)*t,0,2*E]])
            ev=np.linalg.eigvalsh(H);want=E-sqrt(E*E+16*t*t)
            assert abs(ev[0]-want)<1e-12
            rows.append(dict(atomic_pole=E,t=t,projected_two_cell_ground_shift=float(ev[0]),leading_shift=-8*t*t/E,
                projected_particle_gap=E-abs(t)/2-want,scope='65 local states (ground and 64 odd); neutral singlet comparator, not full bare two-cell ED'))
    # exact autonomous dressed hopping: subtract vacuum-to-pair cross blocks;
    # T'=Q_ij T Q_ij, norm<=32, T' annihilates vacuum, relative form bound.
    # for arbitrary graph degree z, gap>=gap0-32*z*abs(t).
    return dict(weights=len(S),B5_dominant_weights=len(B),B5_max_Casimir=136,second_even=132,odd_max=132.75,
        strong_anomalous=dict(epsilon='1/2',ground=-272,exact_gap=18,fermion_pole=29,green='z/(z²-841)',
            occupation_probabilities=list(map(str,w)),occupation_variance='512/23',unique_ground=True),
        bare_hopping=dict(per_bond_second_order_ground_coefficient_weak='-8/13',per_bond_second_order_ground_coefficient_strong='-8/29',
            first_order_particle_hopping='t/2',first_order_hole_hopping='-t/2',finite_volume_gap_bound='gap0-64*edges*abs(t)',
            caveat='bare hopping stability in 1D follows from product-state weak perturbation theorem for sufficiently small t; no explicit uniform threshold here'),
        dressed_hopping=dict(gap_bound='gap0-32*z*abs(t)',strong_cubic_lattice_t_bound='3/32',weak_cubic_lattice_t_bound='1/48',
            caveat='requires explicit local two-cell ground projector; not bare hopping'),
        projected_two_cell=rows,adiabatic_path=adiabatic())
if __name__=='__main__':print(json.dumps(run(),indent=2))
