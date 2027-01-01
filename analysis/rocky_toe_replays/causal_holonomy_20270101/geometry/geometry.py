"""Anonymous exchange geometry; all core certificates use Python stdlib."""
import itertools as it, collections as C, json, math, random
from pathlib import Path
R=random.Random(20270101)
def mul(p,q): return tuple(p[i] for i in q)
def swap(n,e):
    a=list(range(n)); i,j=e;a[i],a[j]=a[j],a[i];return tuple(a)
def rank(p):
    seen=set();c=0
    for i in range(len(p)):
        if i not in seen:
            c+=1
            while i not in seen:
                seen.add(i);i=p[i]
    return len(p)-c
def rank_word(n,E):
    p=tuple(range(n))
    for e in E:p=mul(p,swap(n,e))
    return rank(p)
def root_from_ledger(m,pairs,stars):
    # Each adjacent pair establishes a shared anonymous vertex;
    # reconstruct its entire star via 3-generator star predicate.
    V=set()
    for i,j in pairs:
        s=frozenset([i,j]+[k for k in range(m) if k!=i and k!=j and tuple(sorted((i,j,k))) in stars])
        V.add(s)
    V=list(V)
    for e in range(m):
        incidence=sum(e in s for s in V)
        assert incidence<=2
        V.extend([frozenset([e])]*(2-incidence))
    return C.Counter(V)
def distances(n,E):
    W=[[] for _ in range(n)]
    for a,b in E:W[a].append(b);W[b].append(a)
    D=[]
    for i in range(n):
        d={i:0};q=C.deque([i])
        while q:
            j=q.popleft()
            for k in W[j]:
                if k not in d:d[k]=d[j]+1;q.append(k)
        D.append(d)
    return D
def cayley(n,E):
    ident=tuple(range(n));S=[swap(n,e) for e in E];d={ident:0};q=C.deque([ident])
    while q:
        p=q.popleft()
        for s in S:
            a=mul(p,s)
            if a not in d:d[a]=d[p]+1;q.append(a)
    return d
def all_graphs(n):
    U=list(it.combinations(range(n),2))
    for mask in range(1<<len(U)):yield [e for i,e in enumerate(U) if mask>>i&1]
def reconstruct_all(n):
    U=list(it.combinations(range(n),2))
    # Precompute the measured ledger on the full alphabet, then restrict to unknown primitive set.
    pairset={p for p in it.combinations(range(len(U)),2) if rank_word(n,[U[k] for k in (p[0],p[1],p[0],p[1])])==2}
    starset={t for t in it.combinations(range(len(U)),3) if all(p in pairset for p in it.combinations(t,2)) and rank_word(n,[U[k] for k in t])==3}
    count=0
    for mask in range(1<<len(U)):
        ids=[k for k in range(len(U)) if mask>>k&1]
        # Scramble operation names (geometry labels absent from inference).
        R.shuffle(ids); inv={k:i for i,k in enumerate(ids)}
        P={tuple(sorted(inv[k] for k in p)) for p in pairset if all(k in inv for k in p)}
        S={tuple(sorted(inv[k] for k in t)) for t in starset if all(k in inv for k in t)}
        got=root_from_ledger(len(ids),P,S)
        truth=C.Counter(s for v in range(n) if (s:=frozenset(i for i,k in enumerate(ids) if v in U[k])))
        assert got==truth
        count+=1
    return count
def components_rank(n,E):return sum(1 for i,d in enumerate(distances(n,E)) if i==min(d)) 
def forest_test():
    cnt=0;orders=0; hist=C.Counter()
    for n in range(2,7):
        for E in all_graphs(n):
            r=n-components_rank(n,E)
            once=rank_word(n,E)
            assert once<=r and ((once==len(E))==(len(E)==r))
            if len(E)==n-1 and once==n-1:hist[n]+=1
            # all permutations for small cycles, randomized orders otherwise
            if n<=4:
                seqs=it.permutations(E)
            else:
                seqs=[R.sample(E,len(E)),R.sample(E,len(E))]
            for seq in seqs:
                assert (rank_word(n,seq)==len(E))==(len(E)==r)
                orders+=1
            cnt+=1
        assert hist[n]==n**(n-2)
    return cnt,orders,dict(hist)
def bfs_test():
    cnt=checks=0; maxcost=0
    for n in range(2,7):
        gs=all_graphs(n) if n<=5 else (E for i,E in enumerate(all_graphs(n)) if i%263==0)
        for E in gs:
            D=distances(n,E); W=cayley(n,E);cnt+=1
            for i,j in it.combinations(range(n),2):
                p=swap(n,(i,j))
                if j in D[i]:
                    assert W[p]==2*D[i][j]-1;checks+=1;maxcost=max(maxcost,W[p])
                else:assert p not in W
    return cnt,checks,maxcost
def rook_shrikhande():
    V=list(it.product(range(4),repeat=2)); S={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
    graphs={'rook':[(i,j) for i,j in it.combinations(range(16),2) if V[i][0]==V[j][0] or V[i][1]==V[j][1]],'shrikhande':[(i,j) for i,j in it.combinations(range(16),2) if tuple((a-b)%4 for a,b in zip(V[i],V[j])) in S]}
    O={}
    for name,E in graphs.items():
        N=[{j if i==k else i for i,j in E if k in (i,j)} for k in range(16)]
        assert all(len(n)==6 for n in N)
        assert all(len(N[i]&N[j])==2 for i,j in it.combinations(range(16),2))
        cliques=[sum(all(j in N[i] for i,j in it.combinations(A,2)) for A in it.combinations(range(16),k)) for k in [3,4]]
        # local link shape (two triangles vs single 6-cycle); obtainable from reconstructed graph
        link=sorted(len(d) for d in distances(16,[(i,j) for i,j in E if i in N[0] and j in N[0]]) if len(d)>1)
        O[name]={'edges':len(E),'triangles':cliques[0],'4cliques':cliques[1],'local_component_sizes_per_node':link,'common_neighbors':2,'spectrum':{'6':1,'2':6,'-2':9}}
    assert O['rook']['4cliques']==8 and O['shrikhande']['4cliques']==0
    return O
def partial_swap():
    # Verify using permutation combination inner products, no tensor state basis.
    maxerr=0; count=0; examples=[]
    for d in [2,3,4,7]:
        n=4;id=tuple(range(n));e=swap(n,(0,1))
        for adj,f in [(True,swap(n,(1,2))),(False,swap(n,(2,3)))]:
            for t in [.01,.1,.3,.8,1.4]:
                for s in [.02,.2,.7,1.1]:
                    p,q=mul(e,f),mul(f,e)
                    # normalized Frobenius squared of [U,V], computed via traces.
                    z=math.sin(t)**2*math.sin(s)**2*(2-2*d**(-rank(mul(tuple(p.index(i) for i in range(n)),q))))
                    loss1=1-abs(math.cos(t)-1j*math.sin(t)*d**-1)**2
                    loss2=1-abs(math.cos(s)-1j*math.sin(s)*d**-1)**2
                    expected=2*loss1*loss2/(1-d**-2) if adj else 0.
                    maxerr=max(maxerr,abs(z-expected));count+=1
                    if d==3 and t==.3 and s==.7:examples.append([adj,z])
    assert maxerr<1e-14
    return {'tests':count,'maximum_residual':maxerr,'examples':examples}
def temporal_test():
    # G_e(z) = I + z(S_e-I), analytically identical to exp(-i theta(S-I))
    # for z=(1-exp(2i theta))/2. Coefficients are exact signed integers.
    # Min-hop DP independent of polynomial amplitudes.
    n=4; edges=list(it.combinations(range(n),2)); cases=list(it.permutations(edges))
    cases.extend(tuple(R.choice(edges) for _ in range(10)) for _ in range(512))
    counts=C.Counter(); history_endpoints=C.defaultdict(set)
    for seq in cases:
        m=len(seq)
        for source in range(n):
            a=[[0]*(m+1) for _ in range(n)];a[source][0]=1
            dist=[m+1]*n;ways=[0]*n;dist[source]=0;ways[source]=1
            for i,j in seq:
                ai,aj=a[i],a[j]
                delta=[y-x for x,y in zip(ai,aj)]
                a[i]=[ai[k]+(delta[k-1] if k else 0) for k in range(m+1)]
                a[j]=[aj[k]-(delta[k-1] if k else 0) for k in range(m+1)]
                di,dj=dist[i],dist[j];wi,wj=ways[i],ways[j]
                if dj+1<di:dist[i],ways[i]=dj+1,wj
                elif dj+1==di:ways[i]+=wj
                if di+1<dj:dist[j],ways[j]=di+1,wi
                elif di+1==dj:ways[j]+=wi
            for dest in range(n):
                nonzero=[k for k,q in enumerate(a[dest]) if q]
                if dist[dest]>m:
                    assert not nonzero;counts['unreachable']+=1
                else:
                    assert min(nonzero)==dist[dest] and a[dest][dist[dest]]==ways[dest]
                    counts['reachable']+=1
                    counts['max_shortest_history_count']=max(counts['max_shortest_history_count'],ways[dest])
        if m==6:
            # Equivalence under swapping adjacent *commuting* exchange events:
            # record relative order for every dependent pair, all edges once.
            pos={e:i for i,e in enumerate(seq)}
            key=tuple(pos[e]<pos[f] for e,f in it.combinations(edges,2) if set(e)&set(f))
            p=tuple(range(n))
            for e in seq:p=mul(p,swap(n,e))
            history_endpoints[p].add(key)
    counts['orders']=len(cases)
    counts['distinct_swap_endpoints']=len(history_endpoints)
    counts['distinct_causal_records']=sum(len(keys) for keys in history_endpoints.values())
    counts['max_records_same_endpoint']=max(map(len,history_endpoints.values()))
    return dict(counts)
def main():
    result={'reconstruction':{n:reconstruct_all(n) for n in range(2,7)},'forest':forest_test(),'word_metric':bfs_test(),'cospectral_pair':rook_shrikhande(),'partial_exchange':partial_swap(),'temporal':temporal_test()}
    print(json.dumps(result,indent=2));Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
