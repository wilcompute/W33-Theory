from itertools import combinations
from collections import Counter
O=[]
for m in range(4096):
 x=0
 for j in range(12):
  if m>>j&1:x^=0xae3<<j
 x|=(x.bit_count()%2)<<23
 if x.bit_count()==8:O.append(x)
assert len(O)==759

import json
def solve():
    A=O[0]
    B=next(x for x in O if not x&A)
    C=A^B^((1<<24)-1)
    pool=[x for x in O if (x&A).bit_count()==(x&B).bit_count()==2]
    for D,E in combinations(pool,2):
        if D&E:continue
        for F in pool:
            if (F&D).bit_count()!=(F&E).bit_count() or (F&D).bit_count()!=2:continue
            H=A^B^D^E^F
            if H in O and not F&H and all((x&H).bit_count()==2 for x in [A,B,D,E]):return A,B,D,E,F,H
import numpy as np
from itertools import permutations,product
from collections import defaultdict

def edges(S):
    return [tuple(i for i in range(24) if x&y & (1<<i)) for x,y in combinations(S,2) if x&y]

def stab(S):
    pairs=[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
    E=edges(S)
    basis=[0xae3<<j | (1<<23) for j in range(12)]
    assert all(x in O for x in basis)
    H=np.array([[(b>>i)&1 for i in range(24)] for b in basis],dtype=np.int16)
    # Solve over F2 for independent swaps inside the 12 duads.
    group=[]
    for p in permutations(range(3)):
        for f in product(range(2),repeat=3):
            v=[2*p[i//2]+((i%2)^f[i//2]) for i in range(6)]
            T=[E[pairs.index(tuple(sorted((v[i],v[j]))))] for i,j in pairs]
            A=H[:,np.ravel(E)]
            B=H[:,np.ravel(T)]
            D=(A@B.T%2).ravel()
            F=np.einsum('ij,kj->ikj',A[:,::2]^A[:,1::2],B[:,::2]^B[:,1::2]).reshape(144,12)
            R=np.column_stack((F,D))
            rank=0
            for j in range(12):
                nz=np.flatnonzero(R[rank:,j])
                if not len(nz):continue
                i=rank+nz[0]
                R[[i,rank]]=R[[rank,i]]
                R[rank+1:]^=R[rank+1:,j:j+1]*R[rank]
                rank+=1

            if R[rank:,-1].any():continue
            rows=R[:rank]
            piv=[int(np.flatnonzero(row)[0]) for row in rows]
            free=sorted(set(range(12))-set(piv))
            for bits in product(range(2),repeat=len(free)):
                z=np.zeros(12,dtype=int)
                z[free]=bits
                for j,row in reversed(list(zip(piv,rows))):
                    z[j]=(row[-1]-row[:-1]@z)%2
                g=np.zeros(24,int)
                for j,(a,b) in enumerate(E):
                    g[[a,b]]=T[j][::1-2*z[j]]
                assert not (H[:,g]@H.T%2).any()
                group.append((tuple(map(int,g)),v))
    return group

def types():
    A,B=solve()[:2]
    pool=[x for x in O if (x&A).bit_count()==(x&B).bit_count()==2]
    rep={}
    counts=Counter()
    for D,E in combinations(pool,2):
        if D&E:continue
        for F in pool:
            if F<D or (F&D).bit_count()!=2 or (F&E).bit_count()!=2:continue
            H=A^B^D^E^F
            if H<=F or H not in pool or F&H or (H&D).bit_count()!=2 or (H&E).bit_count()!=2:continue
            S=A,B,D,E,F,H
            masks=[(1<<i)|(1<<j) for i,j in edges(S)]
            k=sum(all((x&m) in (0,m) for m in masks) for x in O)
            counts[k]+=1
            rep.setdefault(k,S)
    return [(k,n,rep[k],stab(rep[k])) for k,n in counts.items()]
from sympy.combinatorics import Permutation,PermutationGroup
def describe(S,G):
    X=np.zeros((6,24),int)
    for (i,j),e in zip([(i,j) for i,j in combinations(range(6),2) if i//2!=j//2],edges(S)):
        X[i,list(e)]=1
        X[j,list(e)]=-1
    assert all((r<0).sum()%2==0 for r in X)
    Z=np.array([[1,0],[0,1],[1,1],[1,-1],[1,1j],[1,-1j]],complex)
    Z/=np.linalg.norm(Z,axis=1)[:,None]
    signs=np.array([-1,-1,1,1,1,1])
    assert np.allclose(X@X.T/8,(Z.conj()@Z.T)**4*np.outer(signs,signs))
    gens=[]
    signed=0
    for g,v in G:
        if not gens or not PermutationGroup(gens).contains(Permutation(g)):
            gens.append(Permutation(g))
        signed+=int(np.all(abs(np.sum(X[list(v)][:,g]*X,axis=1))==8))
    K=PermutationGroup(gens)
    assert K.order()==len(G)
    return dict(order=int(K.order()),image=len(set(tuple(v) for g,v in G)),
       signed=signed,center=int(K.center().order()),derived=int(K.derived_subgroup().order()),
       orders=dict(Counter(int(g.order()) for g in K.generate_schreier_sims())),
       generators=[g.array_form for g in gens],vectors=X.tolist())
if __name__=='__main__':
    out=[dict(paired=k,local=n,supports=S,**describe(S,G)) for k,n,S,G in types()]
    assert sum(244823040//x['order'] for x in out)==6375600
    print(json.dumps(out,indent=2))
