"""Recover the E6 cubic by restricting E8 quadrature switches to a family."""
import numpy as np,json
from pathlib import Path
from itertools import combinations,combinations_with_replacement
from collections import Counter
from toe_20261216_switch_group import e,W,P,order

def run():
    gen=[e.idx[tuple(map(int,e.basis.row(i)))] for i in [0,1,2,3,4,7]]
    families=[[j for j,r in enumerate(e.R) if tuple(r[7:]-r[6])==v]
              for v in [(-3,-3),(3,0),(0,3)]]
    F=families[0]
    assert all(np.array_equal(e.R[f,:6],e.R[F,:6]) for f in families)
    triples=[t for t in combinations(range(27),3) if not e.R[[F[i] for i in t],:6].sum(0).any()]
    assert len(triples)==45
    reports=[]
    for f in families:
        S=np.array([[f.index(W[j,i]) for i in f] for j in gen])
        phases=(P[gen][:,f]-e.dot[gen][:,f])%4
        assert not (phases%2).any()
        D=phases//2
        signed=np.hstack([S+27*D,S+27*(1-D)])
        assert order(S)==51840 and order(signed)==3317760
        # Solve s(t)+s(g t)=sum d_i by propagation.
        sol={0:0}
        queue=[0]
        for j in queue:
            for p,d in zip(S,D):
                ids=list(triples[j])
                target=triples.index(tuple(sorted(p[ids])))
                x=int((sol[j]+sum(d[ids]))%2)
                if target not in sol:
                    sol[target]=x
                    queue.append(target)
                assert sol[target]==x
        assert len(sol)==45
        signs=[(-1)**sol[i] for i in range(45)]
        # Direct integer polynomial check grad N(grad N(x)) = N(x)x.
        terms=[[(tuple(j for j in t if j!=i),s) for t,s in zip(triples,signs) if i in t] for i in range(27)]
        for i in range(27):
            eq=Counter()
            for (a,b),c in terms[i]:
                for x,d in terms[a]:
                    for y,z in terms[b]:
                        eq[tuple(sorted(x+y))]+=c*d*z
            for t,h in zip(triples,signs):eq[tuple(sorted(t+(i,)))]-=h
            assert not any(eq.values())
        reports.append(dict(labels=f,signs=signs,negative=signs.count(-1),unsigned=order(S),signed=order(signed)))
    # Compare E8 structure constants after identifying the families by A2 switches.
    from itertools import permutations
    A,B,C=families
    gauges=[]
    for b,G in [(7,B),(8,C)]:
        j=e.idx[tuple(3*((i==6)-(i==b)) for i in range(9))]
        assert W[j,A].tolist()==G
        gauges.append((-1)**((P[j,A]-e.dot[j,A])%4//2))
    ratios=Counter()
    for t,v in zip(triples,reports[0]['signs']):
        for i,j,k in permutations(t):
            assert e.S[A[i],B[j]]==e.opp[C[k]]
            ratios[int(v*e.eps[A[i],B[j]]*gauges[0][j]*gauges[1][k])]+=1
    assert len(ratios)==1
    return dict(generators=gen,triples=triples,families=reports,
                gauges=[x.tolist() for x in gauges],bracket_ratio=dict(ratios))
if __name__=='__main__':
    result=run()
    print([f['negative'] for f in result['families']])
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
