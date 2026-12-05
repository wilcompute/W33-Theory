"""Exact cut tunnelling plus finite-clock and Dirichlet-wall checks."""
from fractions import Fraction as F
from itertools import product
from math import cos, exp, fsum, pi, sin, sqrt
from random import Random
import json


def cut_order(L):
    """DP over proper-prefix weights, for the 2D grid of a full cut."""
    xy = list(product(range(L), repeat=2))
    index = {p:i for i,p in enumerate(xy)}
    N = L*L
    all_bits=(1<<N)-1
    e = [(1<<i,1<<index[(x1,y1)]) for i,(x,y) in enumerate(xy)
         for x1,y1 in (((x+1)%L,y),(x,(y+1)%L))]
    nbr = [0]*N
    for a,b in e:
        nbr[a.bit_length()-1] ^= b
        nbr[b.bit_length()-1] ^= a
    assert len(e) == 2*N
    boundary=[0]*(all_bits+1)
    w=[F(0)]*(all_bits+1)
    w[0]=F(1)
    for S in range(1,all_bits+1):
        b=S&-S
        R=S^b
        boundary[S]=boundary[R]+4-2*(nbr[b.bit_length()-1]&R).bit_count()
        val=F(0)
        U=S
        while U:
            j=U&-U
            U^=j
            val+=w[S^j]
        w[S]=val if S==all_bits else val/boundary[S]
    assert min(boundary[1:-1])==4
    return dict(L=L, order_link_shifts=N, power_g=4*N-2,
                total_prefix_weight=str(w[-1]), coefficient_without_g_over_delta=str(L*w[-1]/2),
                min_boundary=4, max_boundary=max(boundary))


def clock_checks(L,K,trials=400):
    xyz=list(product(range(L),repeat=3))
    index={r:i for i,r in enumerate(xyz)}
    def inc(r,j):
        u=list(r);u[j]=(u[j]+1)%L
        return tuple(u)
    def link(r,j):
        return 3*index[r]+j
    P=list(product(xyz,range(3)))
    def pf(A,r,a):
        i=(a+1)%3;j=(a+2)%3
        v = A[link(r,i)]+A[link(inc(r,i),j)]-A[link(inc(r,j),i)]-A[link(r,j)]
        return (v+K//2)%K-K//2
    def evals(A):
        return tuple(pf(A,r,a) for r,a in P)
    def label(Fs):
        assert max(abs(f)*6 for f in Fs)<K
        for r in xyz:
            assert sum(Fs[3*index[inc(r,a)]+a]-Fs[3*index[r]+a] for a in range(3))==0
        m=[]
        for a in range(3):
            planes=[sum(Fs[3*index[r]+a] for r in xyz if r[a]==b) for b in range(L)]
            assert len(set(planes))==1 and planes[0]%K==0
            m.append(planes[0]//K)
        return tuple(m)
    def transform(A,f):
        return [(A[link(r,a)]+f[index[inc(r,a)]]-f[index[r]])%K for r,a in P]
    rng=Random(193)
    rows=[]
    for m in (0,1,-1):
        A=[0]*len(P)
        b=m*K//(L*L)
        for r in xyz:
            x,y,z=r
            A[link(r,1)]=b*x%K
            if x==L-1:
                A[link(r,0)]=-b*L*y%K
        start=evals(A)
        assert label(start)==(0,0,m)
        # A coclosed global electric shift is a plane of parallel direct links.
        cut={link(r,2) for r in xyz if r[2]==0}
        assert evals([(v+(j in cut))%K for j,v in enumerate(A)])==start
        accepted=0
        for t in range(trials):
            f=[rng.randrange(K) for _ in xyz]
            A=transform(A,f)
            assert evals(A)==start
            j=rng.randrange(len(P))
            trial=A.copy()
            trial[j]=(trial[j]+rng.choice((-1,1)))%K
            ftrial=evals(trial)
            if any(6*abs(v)>=K for v in ftrial):
                continue
            assert label(ftrial)==(0,0,m)
            assert all(abs(u-v)<=1 for u,v in zip(ftrial,start))
            accepted+=1
            start=ftrial
            A=trial
        rows.append(dict(m=m,accepted=accepted,trials=trials))
    return dict(L=L,K=K,rows=rows)


def wall(L,g):
    count=3*L**3
    omegas=[2*sqrt(fsum(sin(pi*j/L)**2 for j in k))
            for k in product(range(L),repeat=3) if any(k)]
    var=g*g*fsum(omegas)/count
    def bound(m):
        beta=pi/3-2*pi*abs(m)/L**2
        assert beta>0
        P=min(1.,2*count*exp(-beta*beta/(8*var)))
        return beta,P,(8*g*g/beta**2)*P/(1-P) if P<1 else None
    b0,p0,e0=bound(0)
    b1,p1,e1=bound(1)
    w=min(omegas); mg=2*pi*pi/(g*g*L)
    r=p0+sqrt(3*p0)
    p1state=sqrt(3*p0)
    ex=(w*(r+sqrt(r*p1state))+8*g*g*r/b0**2)/(1-r) if r<1 else None
    return dict(L=L,g=g,electric_gap=g*g/(2*L),magnetic_gap=mg,
                photon_gap=w,free_determinant=(pi/(L*sin(pi/L)))**2,
                wall_relative_magnetic=(max(e0,e1)/mg) if None not in (e0,e1) else None,
                wall_relative_photon=(max(e0,ex)/w) if None not in (e0,ex) else None)


if __name__ == '__main__':
    print(json.dumps(dict(cut=[cut_order(L) for L in (3,4)],
                          clocks=[clock_checks(3,K) for K in (9,18,36,72)],
                          wall=[wall(L,g) for L,g in product((3,4,6,8,12),(0.025,0.05,0.1))]),
                     indent=2, allow_nan=False))
