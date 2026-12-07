"""Python 3; numpy/scipy for mobility and screening. Run from repo or pass --repo."""
from pathlib import Path
from itertools import combinations
from functools import reduce
from operator import xor
from collections import defaultdict, Counter
from math import comb, pi, sqrt, sin
import argparse, json
from subprocess import check_output
import numpy as np
from scipy.linalg import eigh

def cluster(n, g):
    """Two-color, counterterm-balanced swap ring: K=1 TFIM, even n."""
    even = 2*np.pi*(np.arange(n)+.5)/n
    odd = 2*np.pi*np.arange(n)/n
    # Stable at moderate n. For 0<g<1 the two vacuum energies are physical.
    e = lambda p: np.sqrt(1+g*g-2*g*np.cos(p))
    delta = float(sum(e(even))-sum(e(odd)))
    # Derivative-independent replay against the full spin matrix for n<=8.
    if n<=8:
        dim=1<<n
        H=np.zeros((dim,dim))
        for a in range(dim):
            H[a,a]=-(n-2*(a ^ (((a<<1)&(dim-1))|(a>>(n-1)))).bit_count())
            for i in range(n): H[a,a^(1<<i)]=-g
        w=eigh(H,subset_by_index=(0,2),eigvals_only=True)
        assert abs((w[1]-w[0])-delta)<1e-11
        hard=float(w[2]-w[0])
    else: hard=None
    return delta,hard

def mobility():
    # Two-color restriction uses K=J/2 and transverse Γ=h sqrt(pa pb).
    # At the coarse doublet level a Z-Z bridge and transverse tunnelling
    # form a second TFIM. v=2 sqrt(Gamma lambda) in tile units.
    rows=[]
    for n in (4,6,8,10,12,16,24):
        g=.6
        delta,hard=cluster(n,g)
        leading=comb(2*n-2,n-1)/2**(n-1)*(.5**(n-1))*2*g**n
        assert delta>0
        Gamma=delta/2
        rows.append(dict(n=n,delta=delta,leading=leading,hard_gap=hard,
                         critical_speed=2*Gamma,
                         fixed_bridge_energy_gap=2*abs(.05-Gamma),
                         fixed_bridge_speed_coefficient=2*sqrt(.05*Gamma)))
    return rows

def relay(k):
    # Site 0 stores bound charge; remaining k-1 sites hard-core.
    # Mask DAG edges are unit positive hops. Include every shortest history.
    n=k-1
    # A hop increases mask integer, so topological order is numeric.
    d=[0]*(1<<n); d[0]=1
    for m in range(1<<n):
        if not (m&1): d[m|1]+=d[m]
        for i in range(n-1):
            if ((m>>i)&3)==1: d[m^(3<<i)]+=d[m]
    # Exact max electrostatic discount for equally centered endpoint fluxes.
    payoff=sum((i*i)//4 for i in range(1,k))
    def discount(mask):
        x=0; value=0
        for i in range(1,n+1):
            x+=((mask>>(n-i))&1)
            value+=x*(i-x)
        return value
    assert max(discount(m) for m in range(1<<n))==payoff
    return dict(k=k,order=k*(k-1)//2,peak_link=k-1,
                shortest_histories=d[-1],exact_max_electric_discount=payoff)

def alias():
    # H and H+2πq agree at unit tick; a second, irrational tick excludes
    # every integer branch with exact phases.
    out=[]
    for n in (10,100,1000,10000):
        err,b=min((abs(2*sin(pi*k*(sqrt(5)-1)/2)),k) for k in range(1,n+1))
        out.append(dict(max_branch=n,nearest_branch=b,unitary_separation=err))
    return out

def screen():
    out=[]
    for L in (8,16,32):
      for weak in (.01,.1,1):
        a=np.ones(L); b=np.ones(L-1); b[0]=weak
        R=sum(1/b); mu=1
        D=np.diff(np.eye(L),axis=0)
        K=D.T@np.diag(b)@D; K[-1,-1]+=mu
        w,v=eigh(K,subset_by_index=(0,0)); f=v[:,0]
        bound=f[0]**2/(R+1/mu)
        assert w[0]>=bound-1e-13
        # Constrain f0=1, minimize static energy, all increments equal in flux units.
        fixed=np.r_[1,np.linalg.solve(K[1:,1:],-K[1:,0])]
        assert abs(fixed@K@fixed-1/(R+1/mu))<1e-13
        assert abs(fixed[-1]-1/(1+mu*R))<1e-13
        out.append(dict(L=L,first_link=weak,lowest_mass_squared=w[0],
                        lowest_boundary_ratio=abs(f[-1]/f[0]),
                        anchored_static_cost=1/(R+1/mu),anchored_endpoint=fixed[-1]))
    return out

def magic(repo, ref):
    def get(name):
        p='data/toe_20261206_'+name+'.json'
        if ref: return json.loads(check_output(['git','-C',str(repo),'show',ref+':'+p]))
        return json.loads((repo/p).read_text())
    support=lambda a: sum(1<<j for j in a)
    q=list(map(support,get('collective_quadric')['quadricSupports']))
    dist=get('feedback_distill'); rep=get('locality_repair')
    x=[q[i] for i in dist['axes']]; z=list(map(support,rep['newDualSupports']))
    sp=[support(t['support']) for t in rep['chosen']]
    par=lambda m:m.bit_count()%2
    encode=lambda a,axes:sum(par(a&b)<<j for j,b in enumerate(axes))
    raw=[encode(a,x) for a in q]
    synd=lambda m: reduce(xor,(j+1 for j in range(15) if m>>j&1),0)
    outer=[synd(m) for m in raw]
    p=list(map(par,raw))
    spec=[encode(a,sp) for a in q]
    assert sum(a==b==0 and c for a,b,c in zip(outer,spec,p))==0
    # Full compatible syndrome, modulo the physical pairing radical.
    basis=[]; piv={}
    for a in q:
        v=a
        while v:
            b=v.bit_length()
            if b not in piv: piv[b]=v; basis.append(a); break
            v^=piv[b]
    label_z=[encode(a,basis) for a in z]
    full=[]
    for m,a in zip(raw,q):
        l=encode(a,basis)
        for j in range(15):
            if m>>j&1: l^=label_z[j]
        full.append(l)
    def census(key):
        h=defaultdict(lambda:[0,0])
        for k,b in zip(key,p): h[k][b]+=1
        return sum(a*b for a,b in h.values()),h, sum(comb(a+b,2) for a,b in h.values())
    keys=[a^(b<<4) for a,b in zip(outer,spec)]
    bad,h,accepted=census(keys)
    native_only,h0,acc0=census(outer)
    fullbad,hf,fullacc=census(list(zip(outer,full)))
    witnesses={}
    for j,(k,b) in enumerate(zip(keys,p)):
        if h[k][1-b]:
            witnesses.setdefault((k,b),j)
    witness=next((a,witnesses[k,1]) for (k,b),a in witnesses.items() if b==0)
    full_witness=None
    bins=defaultdict(lambda:[[],[]])
    for j,(o,f,b) in enumerate(zip(outer,full,p)): bins[o,f][b].append(j)
    for a,b in bins.values():
        if a and b: full_witness=[a[0],b[0]]; break
    # Common parity shear Z_j -> Z_j+w for all j. w is chosen in the
    # annihilator of all measured X checks; existing check supports unchanged.
    indices=defaultdict(lambda:[[],[]])
    for j,(k,b) in enumerate(zip(keys,p)): indices[k][b].append(j)
    forbidden={full[i]^full[j] for a,b in indices.values() for i in a for j in b}
    assert 0 in forbidden
    same=defaultdict(list)
    chosen_shear=None
    for j,(m,t) in enumerate(zip(raw,spec)):
        for i in same[m,t]:
            w=q[i]^q[j]
            l=full[i]^full[j]
            if l not in forbidden:
                score=(w.bit_count(),i,j)
                if chosen_shear is None or score<chosen_shear[0]:
                    chosen_shear=(score,w,l)
        same[m,t].append(j)
    (ws,ia,ib),wv,wl=chosen_shear
    assert not encode(wv,x) and not encode(wv,sp) and wl
    changed=[f^(wl if b else 0) for f,b in zip(full,p)]
    full_after,_,full_after_acc=census(list(zip(outer,changed)))
    assert full_after==0
    # New projected check x' = x + <x,w> outer logical X.
    # On the seven existing spectators and all X stabilizers this is identity.
    # This conjugate shear is a geometry change of the *packing*, not hardware.

    # Directly construct an actual finite ideal-check repair after repacking.
    newz=[v^wv for v in z]
    assert all(encode(v,x)==1<<j for j,v in enumerate(newz))
    assert all(encode(v,newz)==0 for v in sp)
    cx=reduce(xor,x,0)
    assert support(dist["outerLogicalX"])==cx
    cand2=set()
    for v in q:
        a=v
        for j in range(15):
            if par(v&newz[j]): a^=x[j]
        if 0<a.bit_count()<=32 and a not in sp: cand2.add(a)
    assert all(not encode(a,newz) for a in cand2)
    rem=Counter(q[i]^q[j] for a,b in indices.values() for i in a for j in b)
    assert rem.total()==bad
    repair_checks=[]
    while rem:
        score,v=max((sum(n for m,n in rem.items() if par(m&a))/a.bit_count(),a)
                    for a in cand2)
        assert score>0
        cand2.remove(v)
        rem=Counter({m:n for m,n in rem.items() if not par(m&v)})
        repair_checks.append(dict(weight=v.bit_count(),remaining_bad=rem.total(),
                                  support=[i for i in range(130) if v>>i&1]))
    k_all=[k ^ (encode(a,[support(c['support']) for c in repair_checks])<<11)
           for k,a in zip(keys,q)]
    final_bad,_,final_acc=census(k_all)
    assert final_bad==0
    assert sum(k==0 and b for k,b in zip(k_all,p))==0
    # Greedy compatible low-weight checks. Every candidate is a true physical
    # representative, obtained by projection into the raw Z annihilator.
    cand=[]
    for a in q:
        b=a
        for j in range(15):
            if par(a&z[j]): b^=x[j]
        if 0<b.bit_count()<=16 and b not in sp: cand.append(b)
    cand=list(dict.fromkeys(cand))
    opt=[]
    for step in range(2):
        best=None
        for v in cand:
            splits=[k ^ (par(v&a)<<(11+step)) for k,a in zip(keys,q)]
            cost,_,acc=census(splits)
            score=(cost,v.bit_count(),v)
            if best is None or score<best[0]: best=(score,splits,acc)
        (cost,w,v),keys,acc=best
        cand.remove(v)
        opt.append(dict(remaining_bad=cost,accepted=acc,weight=w,
                        support=[i for i in range(130) if v>>i&1]))
    return dict(single_bursts=len(q),tested_pairs=comb(len(q),2),outer_only_bad=native_only,
                outer_only_accepted=acc0,repaired_bad=bad,repaired_accepted=accepted,
                full_compatible_bad=fullbad,full_compatible_accepted=fullacc,full_witness=full_witness,
                shear=dict(weight=ws,indices=[ia,ib],support=[i for i in range(130) if wv>>i&1],
                           forbidden_residuals=len(forbidden),remaining_full_bad=full_after,
                           full_compatible_accepted=full_after_acc,
                           new_dual_weights=[(v^wv).bit_count() for v in z], checks=repair_checks,
                           check_weight=sum(c["weight"] for c in repair_checks),final_accepted=final_acc),
                witness=witness,witness_symmetric_difference_weight=(q[witness[0]]^q[witness[1]]).bit_count(),
                candidate_count=len(cand)+2,added=opt)

def pascal():
    # Classical 7-point torus: two disjoint Fano planes on same point set.
    # The full binary projective group has only two orbits on triangles.
    from itertools import permutations
    tri=lambda a:tuple(sorted(a))
    triples=set(combinations(range(1,8),3))
    F={t for t in triples if t[0]^t[1]^t[2]==0}
    planes={frozenset(tri(p[i-1] for i in t) for t in F) for p in permutations(range(1,8))}
    iso=Counter(len(F & g) for g in planes)
    orientable=0
    for G in planes:
        if F&G: continue
        faces=sorted(F|G)
        edges=defaultdict(list)
        for i,(a,b,c) in enumerate(faces):
            for u,v in ((a,b),(b,c),(c,a)):
                edges[tri((u,v))].append((i,1 if u<v else -1))
        adj=defaultdict(list)
        for e in edges.values():
            (i,s),(j,t)=e
            adj[i].append((j,-s*t)); adj[j].append((i,-s*t))
        sign={0:1}; todo=[0]; ok=True
        for i in todo:
            for j,z in adj[i]:
                if j not in sign: sign[j]=z*sign[i]; todo.append(j)
                elif sign[j]!=z*sign[i]: ok=False
        # Independent vertex-link connectivity.
        for v in range(1,8):
            link=defaultdict(set)
            for t in faces:
                if v in t:
                    a,b=[j for j in t if j!=v]
                    link[a].add(b); link[b].add(a)
            seen={next(iter(link))}
            for _ in range(6): seen |= set().union(*(link[j] for j in seen))
            assert len(seen)==6 and {len(s) for s in link.values()}=={2}
        orientable+=ok
    assert len(planes)==30 and orientable==iso[0]
    return dict(fano_planes=len(planes),relative_intersection_counts=dict(iso),
                orientable_disjoint_partners=orientable,
                ordered_pairs=len(planes)*orientable,unlabeled_face_sets=len(planes)*orientable//2)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,default=Path.cwd()); p.add_argument('--ref')
    a=p.parse_args()
    result=dict(mobility=mobility(),relay=[relay(k) for k in (3,4,5,6,9,15)],
                clock=alias(),screening=screen(),magic=magic(a.repo,a.ref),pascal=pascal())
    print(json.dumps(result,indent=2))
