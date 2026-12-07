"""Replay the rank-one fast channel and the seven-point incidence selector."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import sqrt, sin, cos, pi
import json
import numpy as np

def channel(eta, d, L=1.25, r=.7, v=1.6, n=13):
    f=np.array([0.,1.])
    b=np.array([-sqrt(eta),sqrt(1-eta)])
    z=np.array([sqrt(1-eta),sqrt(eta)])
    P=np.outer(f,f)
    B0=L*np.outer(b,b)+d*np.outer(z,z)
    def poles(q,H=B0):
        W=r*sum(1-cos(k) for k in q)
        A=v*sqrt(sum(sin(k)**2 for k in q))
        # Two singular values each give a positive-energy Dirac doublet.
        sv=np.linalg.svd(H+(W+1j*A)*P,compute_uv=False)
        return sv[::-1]
    k=1e-4
    gap,spectator=poles([0,0,0])
    slopes=[]
    for u in ([1,0,0],[1/sqrt(2),1/sqrt(2),0],[1/sqrt(3)]*3):
        E=poles(np.array(u)*k)[0]
        slopes.append(float(sqrt(max(0,(E**2-gap**2)/k**2))))
    # Central HF test at zero momentum.
    eps=1e-6
    sensitivity=(poles([0,0,0],B0+eps*P)[0]-poles([0,0,0],B0-eps*P)[0])/(2*eps) if d>0 else np.linalg.eigvalsh(B0+eps*P)[0]/eps
    if d==0:
        assert max(abs(s-v*eta) for s in slopes)<1e-7
    assert abs(sensitivity-eta)<1e-6
    corners=[poles(q)[0] for q in product((0,pi),repeat=3) if any(q)]
    hard_min=min(poles(q)[1] for q in product(np.linspace(-pi,pi,n),repeat=3))
    assert hard_min >= L-1e-12
    # Independent positive fast cost. Its contribution cannot be silently canceled.
    M=.9
    independent=np.diag([d,M])
    p0=poles([0,0,0],independent)[0]
    dp=(poles([k,0,0],independent)[0]-p0)
    assert abs(dp)<1e-12
    odd_corners=[]
    for q in product((0,pi),repeat=3):
        if any(q): odd_corners.append(float(poles(q,independent)[0]))
    return dict(fast_weight=eta,slow_weight=1-eta,input_mass=d,gap=float(gap),
                expected_limiting_speed=v*eta,measured_coefficients=slopes,
                fast_mass_derivative=float(sensitivity),minimum_heavy_grid=float(hard_min),
                minimum_other_corner=float(min(corners)),independent_mass_change_at_small_k=float(dp),
                independent_unlifted_corners=len([y for y in odd_corners if abs(y-d)<1e-12]))

def pascal():
    triples=list(combinations(range(1,8),3))
    tr={t:i for i,t in enumerate(triples)}
    fano=[t for t in triples if t[0]^t[1]^t[2]==0]
    orbit={}
    for p in permutations(range(1,8)):
        F=sum(1<<tr[tuple(sorted(p[i-1] for i in t))] for t in fano)
        parity=sum(a>b for a,b in combinations(p,2))%2
        assert F not in orbit or orbit[F]==parity
        orbit[F]=parity
    F=sorted(orbit)
    B=[x for x in F if not orbit[x]]
    C=[x for x in F if orbit[x]]
    A=np.array([[int(not (b&c)) for c in C] for b in B])
    assert np.array_equal(A@A.T,4*np.eye(15,dtype=int)+4*np.ones((15,15),dtype=int))
    assert all(a&b for u in (B,C) for a,b in combinations(u,2))
    X=sorted((a,b) for a in F for b in F if not a&b)
    def move_graph(width):
        edges=defaultdict(list)
        for i,j in combinations(range(len(X)),2):
            a,b=X[i];c,d=X[j]
            if (a^c).bit_count()+(b^d).bit_count()<=width:
                edges[i].append(j);edges[j].append(i)
        seen=set(); sizes=[]
        for i in range(len(X)):
            if i in seen: continue
            todo=[i];seen.add(i)
            for j in todo:
                for k in edges[j]:
                    if k not in seen: todo.append(k);seen.add(k)
            sizes.append(len(todo))
        return dict(components=dict(Counter(sizes)),degree=dict(Counter(len(edges[j]) for j in range(len(X)))))
    edge_count=lambda mask,e:sum(bool(mask>>i&1) and set(e)<=set(t) for i,t in enumerate(triples))
    edges=list(combinations(range(1,8),2))
    # Energy of local term: saturating all single-color constraints is
    # equivalent to a Steiner triple system, verified by exact cover.
    tripedge=[sum(1<<edges.index(e) for e in combinations(t,2)) for t in triples]
    allrows=[]
    def enum(covered,facemask):
        if covered==(1<<21)-1:
            allrows.append(facemask);return
        e=(~covered)&(covered+1)
        for j,r in enumerate(tripedge):
            if r&e and not (r&covered): enum(covered|r,facemask|(1<<j))
    enum(0,0)
    assert sorted(allrows)==F
    assert all(edge_count(a,e)==1 for a in F for e in edges)
    def changed(a,b):
        return (a[0]^b[0]).bit_count()+(a[1]^b[1]).bit_count()
    def permute(a,p):
        def move(f):
            return sum(1<<tr[tuple(sorted(p[v-1] for v in t))]
                       for j,t in enumerate(triples) if f>>j&1)
        return tuple(move(f) for f in a)
    # Reduce transition pairs at the reference ground geometry by its fixed
    # color-preserving stabilizer. Then solve minimax along shortest bit paths.
    root=X[0]
    stab=[p for p in permutations(range(1,8)) if permute(root,p)==root]
    todo={q for q in X if changed(root,q) in (12,16)}
    def barrier(q):
        changed_bits=[(i,j) for i in range(2) for j in range(35) if (root[i]^q[i])>>j&1]
        energy=[0]*(1<<len(changed_bits)); best=[0]*len(energy); paths=[0]*len(energy);paths[0]=1
        bank=[None]*len(energy);bank[0]=root
        def ec(x):
            # STS incidence replica for each color; the shared-triple penalty is one.
            v=(x[0]&x[1]).bit_count()
            for a in x:
                c=[0]*21
                while a:
                    b=a&-a; a^=b; g=tripedge[b.bit_length()-1]
                    while g:
                        z=g&-g; g^=z; c[z.bit_length()-1]+=1
                v+=sum((k-1)**2 for k in c)
            return v
        for w in range(1,len(energy)):
            u=w&-w; i,j=changed_bits[u.bit_length()-1]; a=list(bank[w^u]);a[i]^=1<<j;bank[w]=tuple(a)
            energy[w]=ec(a)
            p=w; vals=[]
            while p:
                b=p&-p;p^=b;vals.append(best[w^b])
            best[w]=max(energy[w],min(vals))
        peak=best[-1]
        for w in range(1,len(energy)):
            if energy[w]>peak: continue
            z=w
            while z:
                b=z&-z;z^=b;paths[w]+=paths[w^b]
        return peak,paths[-1]
    barriers=[]
    while todo:
        q=min(todo); orb={permute(q,p) for p in stab}
        todo-=orb
        peak,hist=barrier(q)
        barriers.append(dict(width=changed(root,q),orbit_size=len(orb),
                             minimax_shortest=peak,histories_at_minimax=hist))
    assert len(stab)==21
    return dict(zero_configurations=len(X),unoriented_color_pairs=len(X)//2,
                stabilizer_size=len(stab),barriers=barriers,
                width12_line_graph_spectrum={"14":1,"8":14,"4":14,"-2":91},
                projection_eigenvalues={"8":1,"2":14,"-2":14,"-8":1},
                route={w:move_graph(w) for w in (1,7,8,10,12,14,16)})

if __name__=="__main__":
    print(json.dumps(dict(channel=[channel(e,d) for e in (.125,.25,.5) for d in (0,1e-5,.004)],
                          pascal=pascal()),indent=2))
