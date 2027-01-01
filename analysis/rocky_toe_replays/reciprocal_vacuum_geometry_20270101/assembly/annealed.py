"""Annealed Heawood permutation covers: exact Gibbs assembly and local-tree obstruction.

No external datasets. Rational certificates and finite numerical controls.
The asymptotic theorems are proved in README.md, not inferred from finite samples.
"""
import itertools as it
from fractions import Fraction as F
import json
import math
from pathlib import Path
from collections import deque
import numpy as np

C = F(9, 250)      # certified uniform single-switch Slater energy variation
Q = F(9, 17)       # expansion parameter of the rescaled X=B^T B
BASE = np.array([[int(sum(x*y for x,y in zip(a,b)) % 2 == 0)
                  for b in it.product(range(2), repeat=3) if any(b)]
                 for a in it.product(range(2), repeat=3) if any(a)],dtype=int)
EDGES = [(int(i),int(j)+7) for i,j in zip(*np.nonzero(BASE))]
# Fixed spanning tree, then exactly 8 cotree permutations.
TREE=[]; CHORDS=[]
roots=list(range(14))
def find(i):
    while roots[i]!=i: i=roots[i]
    return i
for k,(a,b) in enumerate(EDGES):
    a,b=find(a),find(b)
    if a==b: CHORDS.append(k)
    else: TREE.append(k);roots[a]=b
assert len(TREE)==13 and len(CHORDS)==8

def fcert():
    """Pure rational certificate for |f'(x)-ell(x)| < 0.0063, 0<=x<=9."""
    ell=lambda x:F(119,1000)-F(309,50000)*x
    tol=F(63,10000)
    # f'(9)=1/(4 sqrt(13)), f'(17/5)=sqrt(20/37)/8.
    lo9,hi9=F(69337,10**6),F(69338,10**6)
    lo,hi=F(91901,10**6),F(91903,10**6)
    assert lo9**2<F(1,208)<hi9**2
    assert lo**2<F(5,592)<hi**2
    # |f''(17/5)|=1/64*(20/37)^(3/2)
    d0,d1=F(6209,10**6),F(6210,10**6)
    assert d0**2<F(1,4096)*F(20,37)**3<d1**2
    x=F(17,5)
    assert F(1,8)-ell(0)<tol and hi9-ell(9)<tol
    # convex derivative residual lies above tangent at x=17/5
    tangent_low=lo-ell(x)-(d1-F(309,50000))*(9-x)
    assert d0>F(309,50000) and tangent_low>-tol
    # ||Delta X||*=4 sqrt(2); its square is 32
    assert 32*tol**2 < C**2
    return dict(derivative_error_upper=str(tol),derivative_tangent_lower=str(tangent_low),
                trace_norm_squared=32,energy_variation_bound=str(C))

def tree_moments(K):
    """Exact number of closed walks of lengths 0,...,2K on the cubic tree."""
    d={0:1};m=[1]
    for k in range(1,2*K+1):
        z={}
        for j,x in d.items():
            z[j+1]=z.get(j+1,0)+(3 if j==0 else 2)*x
            if j: z[j-1]=z.get(j-1,0)+x
        d=z;m.append(d.get(0,0))
    assert all(x==0 for x in m[1::2])
    return m

def sqrt_interval(x,K=30):
    p=10**K
    a=math.isqrt((x.numerator*p*p)//x.denominator)
    return F(a,p),F(a+1,p)
def e_tree_cert(K=80):
    m=tree_moments(K)
    mu=[sum(F(math.comb(k,j))*F(2,9)**j*(-1)**(k-j)*m[2*j]
            for j in range(k+1)) for k in range(K+1)]
    assert all(abs(x)<=1 for x in mu)
    coeff=F(1);S=F(1)
    for k in range(1,K+1):
        coeff*=F(3-2*k,2*k)
        S+=coeff*Q**k*mu[k]
    tail=Q**(K+1)/(1-Q)
    lo,hi=sqrt_interval(F(17,8))
    energy=(-7*hi*(S+tail),-7*lo*(S-tail))
    lo3,hi3=sqrt_interval(F(13,4));lo2,hi2=sqrt_interval(F(3,2))
    e0=(-hi3-6*hi2,-lo3-6*lo2)
    preference=(energy[0]-e0[1],energy[1]-e0[0])
    assert energy[0]<energy[1] and preference[0]>0
    return dict(K=K,even_moments=m[:21:2],
                energy_interval=[float(x) for x in energy],
                isolated_interval=[float(x) for x in e0],
                preference_interval=[float(x) for x in preference],
                rigorous_interval_width=float(energy[1]-energy[0]),
                outward_decimal_bounds_K=15,
                energy_exact_decimal_enclosure=[str(F((energy[0]*10**15).__floor__(),10**15)), str(F((energy[1]*10**15).__ceil__(),10**15))],
                e0_exact_decimal_enclosure=[str(F((e0[0]*10**15).__floor__(),10**15)),str(F((e0[1]*10**15).__ceil__(),10**15))]), float(sum(energy)/2),float(sum(e0)/2)

def permutations(N,rng=None):
    p=[np.arange(N,dtype=int) for _ in EDGES]
    if rng is not None:
        for j in CHORDS:p[j]=rng.permutation(N)
    return p
def adjacency(p):
    N=len(p[0])
    A=np.empty((14*N,3),dtype=int);k=[0]*14
    for (a,b),v in zip(EDGES,p):
        A[a*N:(a+1)*N,k[a]]=b*N+v;k[a]+=1
        A[b*N+v,k[b]]=a*N+np.arange(N);k[b]+=1
    assert k==[3]*14
    return A
def energy(p):
    N=len(p[0]); B=np.zeros((7*N,7*N),dtype=float)
    for (a,b),v in zip(EDGES,p):
        B[a*N+np.arange(N),(b-7)*N+v]=1.
    x=np.linalg.eigvalsh(B.T@B)
    assert x[0]>-1e-9 and x[-1]<=9+1e-9
    # Trace first two moments are independent of geometry, since no 4-cycles.
    assert abs(x.sum()-21*N)<1e-6 and abs(x@x-105*N)<1e-6
    Y=(2*x-9)/9
    return -float(np.sqrt(1.+x/4).sum()),Y
def components(p):
    N=len(p[0]);parent=list(range(N))
    def f(a):
        while parent[a]!=a:
            parent[a]=parent[parent[a]]
            a=parent[a]
        return a
    for j in CHORDS:
        for k,l in enumerate(p[j]):
            a,b=f(k),f(int(l))
            parent[a]=b
    return len(set(f(i) for i in range(N)))
def ball(A,v,r):
    """Induced ball, including same-radius edges; return vertex set and tree test."""
    seen={int(v):0};q=[int(v)];twice_edges=0
    for u in q:
        if seen[u]==r:continue
        for w in A[u]:
            w=int(w)
            if w not in seen:
                seen[w]=seen[u]+1;q.append(w)
    # Graph is undirected and simple.
    for u in q:
        for w in A[u]:
            twice_edges+=int(int(w) in seen)
    return set(seen),twice_edges==2*(len(seen)-1)
def insertion(p,slots):
    N=len(p[0]);P=[np.append(q,N) for q in p]
    assert len(slots)==len(CHORDS)
    for j,a in zip(CHORDS,slots):
        P[j][a],P[j][N]=P[j][N],P[j][a]
    return P
def deletion(P):
    N=len(P[0])-1;p=[];slots=[]
    for j,q in enumerate(P):
        a=int(np.flatnonzero(q==N)[0]);v=q.copy()
        v[a],v[N]=v[N],v[a]
        p.append(v[:-1])
        if j in CHORDS:slots.append(a)
        else:assert a==N
    return p,slots
def polynomial_tail(K):
    q=float(Q)
    return math.sqrt(17/8)*(8*math.sqrt(2)/9)*q**(K+1)*((K+1)-K*q)/(1-q)**2
def finite_controls(e_tree,e0):
    rng=np.random.default_rng(202701012)
    out=[]
    for N in (2,4,8,16,32,64,128):
        for rep in range(2):
            p=permutations(N,rng);E,Y=energy(p)
            a,b=map(int,rng.choice(N,2,replace=False));j=int(rng.choice(CHORDS))
            p1=[q.copy() for q in p];p1[j][a],p1[j][b]=p1[j][b],p1[j][a]
            E1,Y1=energy(p1);de=E1-E
            assert abs(de)<float(C)
            tails={}
            for K in (4,8,12,16,24):
                coeff=1.;z=0.
                for k in range(1,K+1):
                    coeff*=(1.5-k)/k
                    z-=math.sqrt(17/8)*coeff*float(Q)**k*(np.sum(Y1**k)-np.sum(Y**k))
                err=abs(z-de);bd=polynomial_tail(K)
                assert err<bd+1e-10
                tails[str(K)]=dict(error=err,bound=bd)
            slots=rng.integers(0,N+1,len(CHORDS));p2=insertion(p,slots)
            p_back,s_back=deletion(p2)
            assert all(np.array_equal(a,b) for a,b in zip(p,p_back)) and np.array_equal(slots,s_back)
            E2,_=energy(p2)
            assert abs(E2-E-e0)<len(CHORDS)*float(C)+1e-10
            A=adjacency(p);bad=[]
            for r in (1,2,3,4):
                bad.append(sum(not ball(A,v,r)[1] for v in range(14*N))/(14*N))
            out.append(dict(N=N,rep=rep,components=components(p),energy_per_sheet=E/N,
                            energy_excess_above_tree=E/N-e_tree,non_tree_ball_fractions=bad,
                            switch_energy_change=de,local_polynomial_controls=tails,
                            insertion_energy=E2-E,insertion_error_from_tree=E2-E-e_tree))
    return out

def exact_two_sheet(e0):
    # Exhaustive 2^8 tuples; exact graph connectivity plus numerical Boltzmann energies.
    rows=[];E=[]
    for bits in it.product(range(2),repeat=8):
        p=permutations(2)
        for j,b in zip(CHORDS,bits):
            if b:p[j]=p[j][::-1]
        n=components(p)
        assert n==(2 if not any(bits) else 1)
        x,_=energy(p);E.append(x)
    E=np.array(E); assert abs(E[0]-2*e0)<1e-10 and np.min(E[1:])>=E[0]-1e-10
    for beta in [0,1,4,16,64,256]:
        w=np.exp(-beta*(E-E[0]));P=w/w.sum()
        assert abs(P[0]-math.exp(-beta*E[0]+beta*E[0])/w.sum())<1e-12
        rows.append(dict(beta=beta,partition_relative=float(w.sum()),disconnected_probability=float(P[0])))
    return dict(total_tuples=256,connected_tuples=255,gibbs_controls=rows)

def matched_insert_local():
    """Verify exact polynomial increment on a large graph via only affected balls.

    Use independent uniform predecessor slots, search for locally tree-like disjoint
    regions for K=2,3,4. No spectral diagonalization needed.
    """
    rng=np.random.default_rng(72101);rows=[]
    # K=4 requires a larger volume for the sufficient radius 2K+1 certificate.
    for N,K in [(512,2),(4096,3),(32768,4)]:
        m=2*K;found=False;tries=0
        p=permutations(N,rng);A=adjacency(p)
        # Pick one old sheet at each matching from an independent uniform proposal,
        # retaining only when the radius-m balls around pair endpoints are trees,
        # and mutually at distance >m. This is a deterministic certificate
        # experiment, not a sample of the annealed measure.
        # A radius-m affected ball suffices, but disjointness at 2m ensures all
        # local trace witnesses can be certified without global traversal.
        slots=[];old_ends=[];used=set()
        for j in CHORDS:
            a,b=EDGES[j]
            for rep in range(5000):
                tries+=1;i=int(rng.integers(N));u=a*N+i;v=b*N+int(p[j][i])
                # Rooted distance m ball around edge endpoints.
                U,ok=ball(A,u,m);V,ok2=ball(A,v,m)
                if ok and ok2 and not ((U|V)&used):
                    slots.append(i);old_ends.extend((u,v));used|=U|V;break
            else: raise AssertionError(('could not find disjoint old tree neighborhoods',N,K,j))
        P=insertion(p,slots);AA=adjacency(P)
        NN=N+1
        # Old coordinates convert from v*N+i to v*(N+1)+i.
        def lift(u):return (u//N)*NN+u%N
        def drop(u):
            i=u%NN
            return None if i==N else (u//NN)*N+i
        new_ends=[lift(u) for u in old_ends]+[v*NN+N for v in range(14)]
        # Closed length m walk touching an altered edge is rooted at distance <=K
        # from altered endpoints in either old or new graph.
        old_affected=set().union(*(ball(A,u,K)[0] for u in old_ends))
        new_affected=set().union(*(ball(AA,u,K)[0] for u in new_ends))
        old_affected|={drop(u) for u in new_affected if drop(u) is not None}
        new_affected|={lift(u) for u in old_affected}
        # Recount all rooted moments at affected points, certify unaffected cancel.
        # Use the full ball tree criterion if true; otherwise exact dynamic count.
        moments=tree_moments(K)
        def counts(G,z):
            if ball(G,z,K)[1]:return moments[::2]
            d={int(z):1};ans=[1]
            for k in range(1,m+1):
                dd={}
                for u,x in d.items():
                    for v in G[u]:
                        vv=int(v);dd[vv]=dd.get(vv,0)+x
                d=dd
                if k%2==0:ans.append(d.get(z,0))
            return ans
        # X=B^T B lives on the line bipartition only.
        old=[z for z in old_affected if z>=7*N];new=[z for z in new_affected if z>=7*NN]
        om=np.sum(np.array([counts(A,z) for z in old],dtype=np.int64),axis=0)
        nm=np.sum(np.array([counts(AA,z) for z in new],dtype=np.int64),axis=0)
        delta=(nm-om).tolist()
        expected=[7*x for x in moments[::2]]
        assert delta==expected,(N,K,delta,expected)
        rows.append(dict(N=N,K=K,predecessor_trials=tries,affected_old_line_roots=len(old),
                         affected_new_line_roots=len(new),trace_increment=delta,expected=expected))
    return rows

def main():
    certificate=fcert()
    tree,e_tree,e0=e_tree_cert()
    rows=finite_controls(e_tree,e0)
    two=exact_two_sheet(e0)
    insertion_rows=matched_insert_local()
    out=dict(base_graph='Heawood',spanning_tree=TREE,cotree_edges=CHORDS,
             single_switch_certificate=certificate,tree_energy=tree,
             connectivity_asymptotic_exponent=-7,
             connectivity_prefactor=[dict(beta=b,value=math.exp(b*(e_tree-e0))) for b in [0,1,4,16,64,256]],
             finite_controls=rows,two_sheet_exhaustive=two,local_insertion_checks=insertion_rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('Certified energy switch',certificate,'tree energy',tree)
    print('Finite controls',len(rows),'exact two-sheet tuples',two['total_tuples'])
    print('Local insertion trace checks',insertion_rows)
if __name__=='__main__':main()
