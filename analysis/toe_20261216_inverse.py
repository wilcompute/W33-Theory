"""Blind off-diagonal decoding after converting certificate labels to anonymous indices."""
from toe_20261216_readout import *
from fractions import Fraction as F
from itertools import combinations,permutations
from sympy import Matrix
def decode(D):
    edge=F(1183,10**12);two=F(1,10**11)
    adj=[set() for _ in range(74)]
    second=[]
    for i,j,l,h in D:
        assert l<=h
        if l>edge:adj[i].add(j);adj[j].add(i)
        elif l>two or h< -two:
            assert -edge<l<=h<edge
            second.append((i,j))
        else:assert -two<l<=h<two
    hidden=[set() for _ in adj]
    for i,j in second:
        if not adj[i]&adj[j]:hidden[i].add(j);hidden[j].add(i)
    triples=[s for s in combinations(range(74),3) if all(v in hidden[u] for u,v in combinations(s,2))]
    assert len(triples)==6 and sum(map(len,hidden))==36
    for s in triples:
        adj.append(set(s))
        for v in s:adj[v].add(len(adj)-1)
    color={0:0};queue=[0]
    for i in queue:
        for j in adj[i]:
            if j not in color:color[j]=1-color[i];queue.append(j)
            assert color[j]!=color[i]
    assert len(color)==80
    p,q=[[i for i in range(74,80) if color[i]==x] for x in [0,1]]
    def valid(m):
        H=np.array([[int(j in adj[i] or (i,j) in m or (j,i) in m) for i in range(80)] for j in range(80)])
        Y=H@H
        return bool(np.all(H.sum(0)==4) and np.max(Y-4*np.eye(80))<=1 and (Y@H*H).sum()==80*28 and np.max((Y@H)*(1-H))<=1)
    matches=[list(zip(p,s)) for s in permutations(q) if valid(list(zip(p,s)))]
    return adj,triples,matches
def neutral(D,trial):
    # Twice-difference data only. Work in exact rationals and allow unknown self terms.
    rng=np.random.default_rng(trial)
    shift=list(map(int,rng.integers(-1000000,1000000,size=74)))
    L=[[F(0)]*74 for i in range(74)]
    for i,j,l,h in D:
        # Alternate adversarial endpoints of the enclosures.
        L[i][j]=L[j][i]=shift[i]+shift[j]-2*(l if (i+j+trial)%2 else h)
    def median(x):
        y=sorted(x)
        return y[len(y)//2]
    estimate=[]
    for i in range(74):
        estimate.append(median((L[i][j]+median(L[i][k]-L[j][k] for k in range(74) if k!=i and k!=j))/2
                               for j in range(74) if j!=i))
    out=[]
    for i,j,l,h in D:
        z=(estimate[i]+estimate[j]-L[i][j])/2
        out.append((i,j,z,z))
    return out
def run():
    V=data('dark')['vertices']
    D=[]
    for name in ['second','far']:
        r=data(name)
        for i,j,*_,l,h in r['intervals']:D.append((i,j,F(l,r['denominator']),F(h,r['denominator'])))
    for e,l,h in data('near_bounds')['intervals']:D.append((*E[e],F(l),F(h)))
    assert len({tuple(sorted((i,j))) for i,j,l,h in D})==len(D)==2701
    eps=F(42,10**15)
    max_bad=max(sum(max(abs(l),abs(h))>eps for i,j,l,h in D if a in (i,j)) for a in V)
    assert max_bad<=16
    noise=F(1,10**12)
    for i,j,l,h in D:
        for t in [F(1183,10**12),F(1,10**11)]:
            for b in [t,-t]:
                assert h+3*eps+2*noise<b or l-3*eps-2*noise>b
    low=set(range(80))-set(V)
    rng=np.random.default_rng(20261216)
    for trial in range(10):
        order=list(map(int,rng.permutation(V)))
        pairs=[(order.index(i),order.index(j),l,h) for i,j,l,h in D];rng.shuffle(pairs)
        adj,triples,matches=decode(pairs)
        if trial<2:assert decode(neutral(pairs,trial))==(adj,triples,matches)
        recovered=[sorted(order[i] for i in t) for t in triples]
        for s in recovered:
            order.append(next(v for v in low if sorted(sum(e)-v for e in E if v in e and sum(e)-v in V)==s))
        assert len(set(order))==80
        edges={tuple(sorted((order[i],order[j]))) for i in range(80) for j in adj[i]}
        assert edges==set(E)-{E[e] for e in [59,93,139]}
        choices=sorted(sorted(tuple(sorted((order[a],order[b]))) for a,b in m) for m in matches)
        assert sorted(E[e] for e in [59,93,139]) in choices
    out=dict(trials=10,neutral_trials=2,max_bad=max_bad,allowed_noise=str(noise),edges=len(edges),triples=sorted(recovered),completions=choices)
    print(out)
    return out
def observability():
    d=data('dark');V=d['vertices'];A=Matrix([[int((min(i,j),max(i,j)) in E) for j in V] for i in V])
    result=[]
    for links in [[39],d['dark'],d['flips'],d['flips']+[39]]:
        S=sorted(set(V.index(v) for e in links for v in E[e]))
        Y=Matrix.eye(74)[:,S];ranks=[]
        for _ in range(74):
            piv=Y.rref()[1];ranks.append(74-len(piv))
            if len(ranks)>1 and ranks[-1]==ranks[-2]:break
            Y=Y[:,list(piv)];Y=Y.row_join(A*Y)
        result.append([len(links),ranks])
    print(result)
    return result
if __name__=='__main__':
    (P/'toe_20261216_inverse_results.json').write_text(json.dumps(dict(reconstruction=run(),dark=observability()),indent=2)+'\n')
