import itertools as it, json, math
import numpy as np
from collections import deque, Counter
from fractions import Fraction

def graph(n,edges):
    adj=[[] for _ in range(n)]
    for j,(a,b) in enumerate(edges):adj[a].append((b,j,1));adj[b].append((a,j,-1))
    parent={0:None}; order=[0]
    for a in order:
        for b,j,s in adj[a]:
            if b not in parent:parent[b]=(a,j,-s);order.append(b)
    assert len(order)==n
    def particular(q):
        q=np.array(q,dtype=np.int16); e=np.zeros(len(edges),dtype=np.int16)
        for v in reversed(order[1:]):
            u,j,s=parent[v];e[j]=q[v]*s%3;q[u]+=q[v]
        assert q[0]%3==0
        return e
    inc=np.zeros((n,len(edges)),dtype=np.int16)
    for j,(a,b) in enumerate(edges):inc[a,j]=1;inc[b,j]=-1
    tree={x[1] for x in parent.values() if x is not None}; free=[j for j in range(len(edges)) if j not in tree]
    gens=[]
    for j in free:
        p=particular(-inc[:,j]);p[j]=1;gens.append(p)
    g=np.array(gens,dtype=np.int16).reshape(-1,len(edges)); coef=np.array(list(it.product(range(3), repeat=len(gens))),dtype=np.int16).reshape(3**len(gens),len(gens)); ker=coef@g%3
    assert not np.any(ker@inc.T%3)
    dist=np.full((n,n),n,dtype=int);np.fill_diagonal(dist,0)
    for a,b in edges:dist[a,b]=dist[b,a]=1
    for j in range(n):dist=np.minimum(dist,dist[:,j,None]+dist[None,j,:])
    def hist(q):
        p=particular(q);v=(ker+p)%3
        assert np.array_equal(p@inc.T%3,np.array(q)%3)
        return np.bincount(np.count_nonzero(v,axis=1),minlength=len(edges)+1),v
    return hist,dist,inc

def fk(n,edges,term,r):
    # Exact rational FK weights, omissions of common factor cancel.
    z=zq=0
    for mask in range(1<<len(edges)):
        par=list(range(n))
        def root(v):
            while par[v]!=v:v=par[v]
            return v
        for j,(a,b) in enumerate(edges):
            if mask>>j&1:par[root(a)]=root(b)
        roots=[root(a) for a in range(n)];w=r**mask.bit_count()*(1-r)**(len(edges)-mask.bit_count())*3**len(set(roots));z+=w
        if len({roots[t] for t in term})==1:zq+=w
    return zq/z

def count_hist(hist,x):return np.dot(hist,x**np.arange(len(hist)))
def exact_hist(h,x):return sum(int(a)*x**i for i,a in enumerate(h))

def do(name,n,edges,alltriple=True):
    hist,d,inc=graph(n,edges);h0,_=hist([0]*n); rows=[]; triples=[];ph={};th={}
    for a,b in it.combinations(range(n),2):
        q=np.zeros(n,dtype=int);q[a]=1;q[b]=-1;h,_=hist(q);s=int(np.flatnonzero(h)[0]);assert s==d[a,b];ph[a,b]=h
        rows.append([s,int(h[s])])
    if alltriple:
        for a,b,c in it.combinations(range(n),3):
            q=np.zeros(n,dtype=int);q[[a,b,c]]=1;h,_=hist(q);s=int(np.flatnonzero(h)[0]);steiner=int(np.min(d[a]+d[b]+d[c]));assert s==steiner
            th[a,b,c]=h; triples.append([s,int(h[s])])
    fk_checks=0; maxerr=0
    if n<=5:
        for p in [Fraction(1,10),Fraction(1,3),Fraction(1,2)]:
            x=p/(2*(1-p)); r=Fraction(3,2)*p
            for term,h in list(ph.items())+list(th.items()):
                assert exact_hist(h,x)/exact_hist(h0,x)==fk(n,edges,term,r);fk_checks+=1
    # Exact slow-charge detailed balance. Source at a=0 and moving opposite charge b.
    rates=[]
    for p in [.05,.2,.4,.6]:
        x=p/(2*(1-p));J=-math.log(x); z0=count_hist(h0,x); maxerr=0; potentials={}; rat=[]; drift=[]; fkg_margin=[]
        for (a,b),h in ph.items():potentials[a,b]=float(-math.log(count_hist(h,x)/z0))
        for k,(u,v) in enumerate(edges):
            if u==0 or v==0:continue
            qa=np.zeros(n,dtype=int);qa[0]=1;qa[u]=-1;ha,ea=hist(qa)
            qb=np.zeros(n,dtype=int);qb[0]=1;qb[v]=-1;hb,eb=hist(qb)
            za=count_hist(ha,x);zb=count_hist(hb,x)
            delta=np.array(inc[:,k]);assert np.array_equal((qa+delta)%3,qb%3)
            anew=ea.copy();anew[:,k]=(anew[:,k]+1)%3
            bnew=eb.copy();bnew[:,k]=(bnew[:,k]-1)%3
            na=np.count_nonzero(ea,axis=1);nb=np.count_nonzero(eb,axis=1)
            ra=np.sum(x**np.maximum(na,np.count_nonzero(anew,axis=1)))/za
            rb=np.sum(x**np.maximum(nb,np.count_nonzero(bnew,axis=1)))/zb
            maxerr=max(maxerr,abs(ra*za-rb*zb)/max(ra*za,rb*zb));assert abs(ra*za-rb*zb)<1e-10*max(ra*za,rb*zb)
            if d[0,u]!=d[0,v]:drift.append(float(ra/rb if d[0,u]>d[0,v] else rb/ra))
        for (a,b,c),h in th.items():
            v=-math.log(count_hist(h,x)/z0);pairvals=[potentials[a,b],potentials[a,c],potentials[b,c]];rat.append(v-.5*sum(pairvals));margin=min(v-max(pairvals),sum(sorted(pairvals)[:2])-v);assert margin>=-1e-10;fkg_margin.append(margin)
        rates.append(dict(p=p,J_over_kT=J,pair_potential_by_distance={str(int(k)):float(np.mean([v for (a,b),v in potentials.items() if d[a,b]==k])) for k in sorted(set(d.flat)-{0})},triple_nonadditive_excess_min=min(rat) if rat else None,triple_nonadditive_excess_max=max(rat) if rat else None,min_attractive_rate_ratio=min(drift) if drift else None,max_detailed_balance_residual=maxerr,minimum_FKG_margin=min(fkg_margin) if fkg_margin else None))
    return dict(name=name,n=n,edges=len(edges),kernel_states=int(sum(h0)),pair_tests=len(rows),triple_tests=len(triples),pair_census={str(k):v for k,v in sorted(Counter(map(tuple,rows)).items())},triple_census={str(k):v for k,v in sorted(Counter(map(tuple,triples)).items())},random_cluster_exact_checks=fk_checks,rates=rates)

if __name__=='__main__':
    heawood=[(p,7+l) for l in range(7) for p in [(l+j)%7 for j in [0,1,3]]]
    # K7 is huge cycle rank, so native Heawood is the computational torus comparator.
    ans=[do('tetrahedron K4',4,list(it.combinations(range(4),2))),do('Heawood incidence',14,heawood)]
    print(json.dumps(ans,indent=2))
