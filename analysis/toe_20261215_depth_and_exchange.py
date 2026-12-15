"""All ternary depths, leading cut coefficients, zero-flux star exchanges."""
import json, math, itertools as it
from pathlib import Path
from collections import Counter
import numpy as np
P=Path(__file__).parent
def read(n):return json.loads((P/('toe_20261215_'+n+'_results.json')).read_text())
def graph():
    d=read('temporal_native_five_fronts')['native']
    E=[tuple(r['endpoints']) for r in d['edgeCases']]
    marked=set(d['picked']); keep=[i for i in range(len(E)) if i not in marked]
    adj=[[] for _ in range(80)]
    for i in keep:
        a,b=E[i];assert a<b
        adj[a].append((b,i));adj[b].append((a,i))
    loops=[]
    def dfs(p,es):
        if len(p)==8:
            if p[1]>p[-1]:return
            for b,i in adj[p[-1]]:
                if b==p[0]:
                    r=np.zeros(160,dtype=int)
                    for k,j in enumerate(es+[i]):r[j]=1 if p[k]<p[(k+1)%8] else -1
                    loops.append(r);return
            return
        for b,i in adj[p[-1]]:
            if b>p[0] and b not in p:dfs(p+[b],es+[i])
    for a in range(80):dfs([a],[])
    L=np.array(loops);assert len(L)==1382
    reached={0};pending=[0]
    while pending:
        for b,i in adj[pending.pop()]:
            if b not in reached:reached.add(b);pending.append(b)
    assert len(reached)==80
    # Unit pivot minor mod3 -> generators of full cycle module over Z/3^k.
    A=L[:,keep].copy()%3;rank=0
    for j in range(len(keep)):
        q=np.flatnonzero(A[rank:,j])
        if not len(q):continue
        i=rank+q[0];A[[rank,i]]=A[[i,rank]];A[rank]=A[rank]*A[rank,j]%3
        A[rank+1:]=(A[rank+1:]-A[rank+1:,j,None]*A[rank])%3
        rank+=1
    assert rank==len(keep)-79==78
    return E,marked,adj,L
def depth(E,marked,adj,L):
    prior=read('native_minimal_cut_coefficients'); stars=[]
    for v,nb in enumerate(adj):
        w=np.zeros(160,dtype=int)
        for b,i in nb:w[i]=1 if v==E[i][0] else -1
        assert not np.any(L@w)
        support=np.flatnonzero(w);d=len(support)
        assert d in (3,4)
        a=tuple((int(i),int(w[i]%3)) for i in support)
        if a[0][1]==2:a=tuple((i,3-t) for i,t in a)
        old=next(c for c in prior['coeffs'] if tuple(map(tuple,c['word']))==a)
        den={}
        for mask in range(1,2**d-1):
            s=np.array([i for j,i in enumerate(support) if mask>>j&1])
            z=L[:,s]@w[s];assert max(abs(z))==1
            den[mask]=int(np.count_nonzero(z));assert den[mask]>0
        orderSum=0.
        for perm in it.permutations(range(d)):
            mask=0;val=1.
            for j in perm[:-1]:
                mask|=1<<j;val/=den[mask]
            orderSum+=val
        stars.append((v,support,d,orderSum,float(old['value'])))
    assert len(stars)==len(prior['coeffs'])==80
    # coefficients in N² * (charged energy - vacuum) vs x=N² r,
    # at order x^(2d-1). Fourier fhat=(-1)^k cos(pi k/N)/(4 sin²(pi k/N)).
    def multiplier(N,d):
        k=np.arange(1,(N+1)//2,dtype=float);s=np.sin(np.pi*k/N);c=np.cos(np.pi*k/N)
        terms=2*(-1.)**(d*(k+1))*c**d/(4**d*2.**(d-2)*(N*s)**(4*d-4))
        assert np.all(np.abs(terms[:-1])>np.abs(terms[1:])) if len(terms)>1 else True
        return float(terms.sum())
    from scipy.special import zeta
    def limit(d):
        p=4*d-4;z=zeta(p)
        return float(2*z*(1-2.**(1-p) if d%2 else 1)/(4**d*2.**(d-2)*np.pi**p))
    for v,s,d,g,old in stars:assert abs(g*multiplier(3,d)*3**(4*d-4)-old)<1e-17
    rows=[]
    for N in [3,9,27,81,243,729,2187,6561]:
        row={'N':N}
        for d in [3,4]:
            vals=[]
            for i in range(160):
                if i in marked:continue
                ss=[a for a in stars if i in a[1]]
                if min(a[2] for a in ss)!=d:continue
                vals.append(sum(a[3] for a in ss if a[2]==d)*multiplier(N,d))
            row[str(d)]={'min':min(vals),'max':max(vals),'normalized_to_limit':multiplier(N,d)/limit(d)}
        rows.append(row)
    # Leading finite-resolution correction from cos^d(y)*(y/sin y)^(4d-4).
    # d=3: -y²/6; d=4: y² coefficient exactly zero, -4 y⁴/15.
    eta=lambda s:(1-2.**(1-s))*zeta(s)
    corrections={'3':float(-np.pi**2/6*eta(6)/eta(8)),'4':float(-4*np.pi**4/15*zeta(8)/zeta(12))}
    return {'scaled_limit_relative_correction':corrections,'correction_powers':{'3':2,'4':4},'cycle_rank':78,'stars':dict(Counter(a[2] for a in stars)),'rows':rows,'limit_multiplier':{str(d):limit(d) for d in [3,4]},'uniform_K_gap_lower':8,'perturbation_norm_upper':160/8}
def exchange(E,marked,adj):
    rows=[];n=0
    for v,nb in enumerate(adj):
        for trio in it.combinations([b for b,i in nb],3):
            a,b,c=trio;occ={a,b};initial=occ.copy();f=Counter();sign=1
            for u,w in [(a,v),(v,c),(b,v),(v,a),(c,v),(v,b)]:
                assert u in occ and w not in occ
                sign*=(-1)**sum(min(u,w)<j<max(u,w) for j in occ)
                occ.remove(u);occ.add(w);e=tuple(sorted((u,w)));f[e]+=1 if u<w else -1
                assert max(abs(x) for x in f.values())<=1
            assert occ==initial and not any(f.values()) and sign==-1
            n+=1
    # tree star 2-particle sector: Gauss flux determined by occupancies.
    states=list(it.combinations(range(4),2));B=np.zeros((6,6));F=B.copy()
    for i,ss in enumerate(states):
        for u,w in [(0,j) for j in [1,2,3]]+[(j,0) for j in [1,2,3]]:
            if u in ss and w not in ss:
                j=states.index(tuple(sorted((set(ss)-{u})|{w})))
                B[i,j]=1;F[i,j]=(-1)**sum(min(u,w)<k<max(u,w) for k in ss)
    assert np.allclose(B,B.T) and np.allclose(F,F.T) and np.all(B.sum(axis=1)==2)
    return {'native_star_exchanges':n,'degree_hist':dict(Counter(map(len,adj))), 'boson_spectrum':np.linalg.eigvalsh(B).tolist(),'fermion_spectrum':np.linalg.eigvalsh(F).tolist(),'boson_trace6':int(np.trace(np.linalg.matrix_power(B,6))),'fermion_trace6':int(np.trace(np.linalg.matrix_power(F,6)))}
if __name__=='__main__':
    E,marked,adj,L=graph()
    print(json.dumps({'depth':depth(E,marked,adj,L),'exchange':exchange(E,marked,adj)},indent=2))
