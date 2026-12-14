"""Independent TOE comparator: duality metricity and Heisenberg flux topology.
Run python analysis/toe_20261214_duality_flux_topology.py. No repo imports.
Sympy exact arithmetic; finite field computations use integer arithmetic.
The supplied duality is a physical assumption; the flux model is 2+1D.
"""
import itertools as it
import random
import json
from collections import Counter, deque
import sympy as s

def omega(a,b,p):
    return sum(a[i]*b[i+1]-a[i+1]*b[i] for i in range(0,len(a),2))%p

def rank(rows,p,n):
    a=[list(x) for x in rows]; r=0
    for j in range(n):
        k=next((k for k in range(r,len(a)) if a[k][j]%p),None)
        if k is None: continue
        a[r],a[k]=a[k],a[r]
        a[r]=[(x*pow(a[r][j]%p,-1,p))%p for x in a[r]]
        for k in range(len(a)):
            if k!=r:
                f=a[k][j];a[k]=[(x-f*y)%p for x,y in zip(a[k],a[r])]
        r+=1
    return r

def braid(v,z,i,p,inv=False):
    v=list(v);z=list(z);w=omega(v[i],v[i+1],p)
    if inv: z[i],z[i+1]=z[i+1],(z[i]+w)%p
    else: z[i],z[i+1]=(z[i+1]+w)%p,z[i]
    v[i],v[i+1]=v[i+1],v[i]
    return tuple(v),tuple(z)

def pure(v,i,j,p):
    m=len(v);x=(tuple(v),(0,)*m)
    seq=list(range(j-1,i,-1))
    for a in seq:x=braid(*x,a,p)
    for _ in range(2):x=braid(*x,i,p)
    for a in reversed(seq):x=braid(*x,a,p,True)
    assert x[0]==tuple(v)
    w=omega(v[i],v[j],p)
    expect=tuple((-w if a==i else w if a==j else 0)%p for a in range(m))
    assert x[1]==expect
    return x[1]

def flux(v,p,enumerate_orbit=False):
    m=len(v);n=len(v[0]);edges=[];groups=[{i} for i in range(m)]
    for i,j in it.combinations(range(m),2):
        g=pure(v,i,j,p)
        if any(g):
            edges.append(g)
            a=next(c for c in groups if i in c);b=next(c for c in groups if j in c)
            if a is not b:groups.remove(a);groups.remove(b);groups.append(a|b)
    sums=[tuple(sum(v[i][j] for i in c)%p for j in range(n)) for c in groups]
    gauge=[tuple(omega(tuple(int(j==k) for j in range(n)),x,p) for x in v) for k in range(n)]
    r=rank(v,p,n); sr=rank(sums,p,n);c=len(groups)
    assert rank(edges,p,m)==m-c
    assert rank(gauge,p,m)==r
    q=rank(edges+gauge,p,m)-r
    assert q==m-c-r+sr
    if enumerate_orbit:
        def closure(gs):
            start=(0,)*m;seen={start};todo=deque([start])
            while todo:
                a=todo.popleft()
                for b in gs:
                    x=tuple((u+w)%p for u,w in zip(a,b))
                    if x not in seen:seen.add(x);todo.append(x)
            return seen
        orb=closure(edges);gg=closure(gauge)
        assert len(orb)==p**(m-c)
        assert len(orb & gg)==p**(r-sr)
        assert len(orb)//len(orb & gg)==p**q
    return dict(strands=m,rank=r,components=c,component_sum_rank=sr,pure_orbit=p**(m-c),gauge_orbit=p**q)

def cross(v):
    a,b,c=v;return s.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])

def maxwell(rng):
    I=s.eye(3);Z=s.zeros(3);J=Z.row_join(I).col_join((-I).row_join(Z))
    t=s.symbols('t')
    for _ in range(50):
        X=s.Matrix(3,3,[rng.randrange(-3,4) for _ in range(9)])
        A=I+X.T*X;v=s.Matrix([rng.randrange(-2,3) for _ in range(3)])
        k=s.Matrix([rng.randrange(-3,4) for _ in range(3)])
        C=cross(v);K=cross(k);H=A.row_join(C).col_join((-C).row_join(A))
        M=Z.row_join(K).col_join((-K).row_join(Z))*H
        q=(k.T*A.adjugate()*k)[0]
        assert s.expand(M.charpoly(t).as_expr()-t**2*((t-k.dot(v))**2-q)**2)==0
        assert H*J==J*H
        assert H.det()==(A.det()-(v.T*A*v)[0])**2
        Q=A.adjugate()
        assert Q.adjugate()==A.det()*A
    H=s.diag(1,2,3,4,5,6);K=cross((0,0,1));L=Z.row_join(K).col_join((-K).row_join(Z))
    T=(H+J.T*H*J)/2
    assert s.expand((L*H).charpoly(t).as_expr()-t**2*(t*t-5)*(t*t-8))==0
    assert s.expand((L*T).charpoly(t).as_expr()-t**2*(t*t-s.Rational(35,4))**2)==0
    for _ in range(50):
        X=s.Matrix(3,3,[rng.randrange(-3,4) for _ in range(9)])
        Y=s.Matrix(3,3,[rng.randrange(-3,4) for _ in range(9)])
        A=I+X.T*X;B=I+Y.T*Y
        mismatch=(A.adjugate()+B.adjugate())/2-((A+B)/2).adjugate()
        assert mismatch==(A-B).adjugate()/4
        assert (mismatch==Z)==((A-B).rank()<=1)
    A=I;B=s.diag(3,3,1)
    scalar=(A.adjugate()+B.adjugate())/2;photon=((A+B)/2).adjugate()
    assert scalar==s.diag(2,2,5) and photon==s.diag(2,2,4)
    return dict(exact_charpoly_checks=50,cofactor_blocking_checks=50,hostile_squared_speeds=[5,8],twirled_squared_speeds=['35/4','35/4'],scalar_blocked_cone=[2,2,5],photon_blocked_cone=[2,2,4])

def double(p,n):
    # Independently census conjugacy classes and centralizers using the commutator.
    V=list(it.product(range(p),repeat=2*n));zero=V[0]
    dim=Counter();spins=Counter()
    for a in V:
        W=[b for b in V if omega(a,b,p)==0]
        if a==zero:
            assert len(W)==p**(2*n)
            for z in range(p):
                dim[1]+=p**(2*n);spins[(1,0)]+=p**(2*n)
                for j in range(1,p):
                    dim[p**n]+=1;spins[(p**n,z*j%p)]+=1
        else:
            assert len(W)==p**(2*n-1)
            # Center of centralizer projects to span(a); verify exact radical.
            rad=[b for b in W if all(omega(b,c,p)==0 for c in W)]
            assert len(rad)==p
            for j in range(p):
                dim[p]+=p**(2*n-2);spins[(p,j)]+=p**(2*n-2)
                dim[p**n]+=p-1;spins[(p**n,j)]+=p-1
    assert sum(d*d*m for d,m in dim.items())==p**(4*n+2)
    assert sum(dim.values())==sum(spins.values())
    N=p**(2*n+1)
    return dict(dimensions=dict(dim),spin_exponents={str(k):v for k,v in spins.items()},torus=sum(dim.values()),genus2=sum(m*(N//d)**2 for d,m in dim.items()))

def twisted(p,n):
    # Central Fourier dual: trilinear 3-cocycle a*omega(w,u)/2 on V x F_p.
    # Alternating slant form for flux (v,a) gives all projective dimensions.
    m=2*n+1; basis=list(tuple(int(i==j) for i in range(m)) for j in range(m))
    count=Counter();dims=Counter();spins=Counter()
    for g in it.product(range(p),repeat=m):
        v,a=g[:-1],g[-1]
        def B(x,y):
            w,b=x[:-1],x[-1];u,c=y[:-1],y[-1]
            return (a*omega(w,u,p)-b*omega(v,u,p)+c*omega(v,w,p))%p
        mat=[[B(x,y) for y in basis] for x in basis]
        r=rank(mat,p,m);count[r]+=1
        assert all(B(g,x)==0 for x in basis)
        assert r==(2*n if a else 2 if any(v) else 0)
        d=p**(r//2);number=p**(m-r);dims[d]+=number
        if any(g):
            for j in range(p):spins[(d,j)]+=number//p
        else:spins[(d,0)]+=number
    return dict(rank_census=dict(count),dimensions=dict(dims),spin_exponents={str(k):v for k,v in spins.items()})

def main():
    rng=random.Random(20261214);result={'maxwell':maxwell(rng),'double':{},'braid':{}}
    for p,n in [(3,1),(3,2),(5,1),(5,2)]:
        d=double(p,n);t=twisted(p,n)
        assert d['dimensions']==t['dimensions'] and d['spin_exponents']==t['spin_exponents']
        result['double'][str((p,n))]=d
        result.setdefault('twisted_rank_census',{})[str((p,n))]=t['rank_census']
        checked=0
        for _ in range(100):
            m=rng.randrange(2,7);v=tuple(tuple(rng.randrange(p) for _ in range(2*n)) for _ in range(m))
            flux(v,p,enumerate_orbit=(p==3 or m<=4));checked+=1
            z=tuple(rng.randrange(p) for _ in range(m))
            for i in range(m-1):
                assert braid(*braid(v,z,i,p),i,p,True)==(v,z)
            if m>=3:
                a=b=(v,z)
                for i in (0,1,0):a=braid(*a,i,p)
                for i in (1,0,1):b=braid(*b,i,p)
                assert a==b
        result['braid'][str((p,n))]={'random_checks':checked}
    result['examples']=[flux(v,3,True) for v in [((1,0),(0,1),(2,2)),((1,0),(0,1),(2,0),(0,2)),((1,0),(1,0),(0,1),(0,2),(1,0))]]
    result['minimal_full_rank_closed']={}
    for p,n in [(3,1),(3,2),(3,3),(5,1),(5,2),(5,3)]:
        basis=tuple(tuple(int(i==j) for i in range(2*n)) for j in range(2*n))
        neg=tuple(p-1 for _ in range(2*n))
        v=basis+(neg,)
        a=flux(v,p);assert a['components']==1 and a['rank']==2*n and a['gauge_orbit']==1
        v=basis+(basis[0],tuple((x-y)%p for x,y in zip(neg,basis[0])))
        b=flux(v,p);assert b['components']==1 and b['rank']==2*n and b['gauge_orbit']==p
        result['minimal_full_rank_closed'][str((p,n))]=[a,b]
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
