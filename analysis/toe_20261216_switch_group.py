"""Independent Schreier-Sims check, using eight E8 basis reflections."""
import numpy as np,json
from pathlib import Path
from sympy.combinatorics import Permutation,PermutationGroup
import toe_20261216_adjoint_switch as e
from toe_20261216_braid_phase import W,P

def order(A):return int(PermutationGroup([Permutation(list(map(int,x))) for x in A]).order())
def run():
    a=np.arange(480)//2
    k=1+2*(np.arange(480)%2)
    reps=np.minimum(np.arange(240),e.opp)
    ids=2*np.searchsorted(np.unique(reps),reps[a])+np.arange(480)%2
    chosen=np.flatnonzero(a==reps[a])
    gen=[e.idx[tuple(map(int,row))] for row in e.basis.tolist()]
    L=2*W[gen][:,a]+((k[None,:]+(P[gen]-e.dot[gen])[:,a])%4)//2
    Q=ids[L[:,chosen]]
    Y=Q[:,::2]//2
    for j,p in enumerate(L):
        for i,q in enumerate(L[:j]):
            t=p[q]
            if e.dot[gen[i],gen[j]]:assert np.array_equal(t[t[t]],np.arange(480))
            else:assert np.array_equal(t,q[p])
    data=dict(roots=gen,weyl=order(W[gen]),oriented=order(L),switch=order(Q),lines=order(Y),
              squares=order(np.array([row[row] for row in Q])))
    assert data['weyl']==2*data['lines']==696729600
    assert data['squares']==256
    assert data['oriented']==2*data['switch']==data['weyl']*256
    # Any lift of a simple generator differs by a product of the eight squares.
    # Test the Coxeter relations, which are linear in those 64 bits.
    n=240
    I=np.arange(n)
    sq=np.array([row[row] for row in Q])
    def relations(V):
        r=[p[p] for p in V]
        for j,p in enumerate(V):
            for i,q in enumerate(V[:j]):
                t=p[q]
                r.append(t[t[t]] if e.dot[gen[i],gen[j]] else t[t])
        D=np.array(r)^I
        assert D.max()<=1
        return D[:,::2]
    base=relations(Q)
    differences=[]
    for i in range(8):
        for t in sq:
            V=Q.copy()
            V[i]=t[V[i]]
            differences.append(relations(V)^base)
    def rank(A):
        piv={}
        for row in A:
            x=int.from_bytes(np.packbits(row.ravel()).tobytes(),'big')
            while x:
                j=x.bit_length()
                if j not in piv:
                    piv[j]=x
                    break
                x^=piv[j]
        return len(piv)
    data['lift_constraints']=[rank(differences),rank(differences+[base])]
    from itertools import combinations
    pairs=[(i,j) for j in range(8) for i in range(j)]
    def ranks(subset):
        take=list(subset)+[8+t for t,(i,j) in enumerate(pairs) if i in subset and j in subset]
        columns=[d[take] for j,d in enumerate(differences) if j//8 in subset]
        return [rank(columns),rank(columns+[base[take]])]
    data['D4']=ranks([1,2,3,7])
    data['minimal']=[]
    for size in range(1,9):
        for subset in combinations(range(8),size):
            x,y=ranks(subset)
            if y>x:data['minimal'].append(subset)
        if data['minimal']:break
    assert data['lift_constraints']==[56,57]
    return data
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
