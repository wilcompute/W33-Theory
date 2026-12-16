"""Combinatorial test of the edge-39 coincidence across all marking orbits."""
from toe_20261216_eighth import graph,original,P,read
from itertools import combinations
from collections import Counter
import numpy as np,json
def run():
    E=graph()[0];L0=original(E);rows=[]
    for r in read('matching_law')['orbits']:
        m=r['deleted'];L=L0[~np.any(L0[:,m],axis=1)]
        G=L.T@L
        S=[[j for j,e in enumerate(E) if i in e and j not in m] for i in range(80)]
        N=[{sum(E[e])-v for e in s} for v,s in enumerate(S)]
        V=[v for v in range(80) if len(S[v])==4]
        F=[e for e,(i,j) in enumerate(E) if i in V and j in V]
        def ident(i,j):
            return np.count_nonzero(G[np.ix_(S[i],S[j])])
        Z={(i,j) for i in V for j in V if i!=j and j not in N[i] and not N[i]&N[j] and ident(i,j) in [0,4]}
        pairs=[(e,f) for e,f in combinations(F,2) if all((v,w) in Z for v in E[e] for w in E[f])]
        join=r['joining_edges']
        core=sorted(set.intersection(*map(set,pairs))) if pairs else []
        # Count shortest paths through the candidate joining edge on the induced graph.
        A=np.array([[int(i in V and j in V and j in N[i]) for i in range(80)] for j in range(80)],np.int64)
        W=np.linalg.matrix_power(A,4)
        def paths(e):
            B=A.copy();i,j=E[e];B[i,j]=B[j,i]=0
            T=W-np.linalg.matrix_power(B,4)
            return int(np.count_nonzero((W==4)&(T==1)&(A@A==0))//2)
        counts={e:paths(e) for e in F}
        rows.append(dict(m=m,weight=r['orbit_size'],joining=join,core=core,zeros=pairs,
                         low_adjacent=sum(len(N[i]-set(V)) for i in range(80) if i not in V)//2,
                         candidate_paths=[counts[e] for e in join],max_paths=max(counts.values()),
                         edges_with_paths=sum(v>0 for v in counts.values())))
        if m==[59,93,139]:
            rows[-1]['native_paths']=counts
            assert pairs==[(29,39),(39,60)]
    print(Counter((bool(r['joining']),len(r['zeros']),r['joining']==r['core']) for r in rows))
    for r in rows:
        if r['joining'] or r['zeros']:print({k:v for k,v in r.items() if k!='native_paths'})
    return rows
if __name__=='__main__':
    (P/'toe_20261216_selector_results.json').write_text(json.dumps(run(),indent=2)+'\n')
