"""Resolve the 192 minimal logical representatives inside Aut(B)."""
from toe_20261218_golay_bridge import *
from sympy.combinatorics import PermutationGroup,Permutation
row=next(x for x in read('logical_six') if x['index']==4)
B=codes[4][1]
U=np.array(row['logical_basis'])
A=PermutationGroup([Permutation(x) for x in row['permutations']])
W=span(B)
def identify(G):
    C3=[p for p in G.generate_schreier_sims() if p.order()==3]
    K=G.subgroup_search(lambda g:all((~g)*p*g in (p,~p) for p in C3))
    C=G.centralizer(K)
    assert K.order()==8 and C.order()==48
    assert Counter(int(x.order()) for x in K.generate_schreier_sims())=={1:1,2:5,4:2}
    L=[]
    for g in C.generate_schreier_sims():
        if g.order()==2:
            H=PermutationGroup([g]+C3)
            if H.order()==24 and H.center().order()==1:
                assert all(x.is_identity or not K.contains(x) for x in H.generate_schreier_sims())
                L.append(sorted(map(len,H.orbits())))
    assert L and len(C3)==8 # faithful action of H on four Sylow 3 groups
    print('factors',G.orbits(),K.orbits(),L[:2])
    return K,C,L
A0=PermutationGroup([Permutation(p) for p in read('orbits')['stabilizer']])
identify(A0)
orbits=[]
for k,x in enumerate(span(U)):
    if not k:continue
    Y=W^x
    if Y.sum(1).min()!=8:continue
    F=Y[Y.sum(1)==8]
    Z={tuple(y):i for i,y in enumerate(F)}
    stab=[p for p in A.generate_schreier_sims() if tuple(F[0,p.array_form]) in Z]
    group=PermutationGroup(stab)
    K,C,L=identify(group)
    Q=PermutationGroup([Permutation([Z[tuple(y[p.array_form])] for y in F]) for p in group.generators])
    o=sorted(map(len,Q.orbits()))
    dist=Counter(int(p.order()) for p in stab)
    print(k,len(F),len(stab),Q.order(),o,dist)
    orbits.append(dict(k=k,factor_orbits=L,K_orbits=sorted(map(len,K.orbits())),coord=sorted(map(len,group.orbits())),order=len(stab),image=int(Q.order()),orbits=o,spectrum=dist,center=int(group.center().order())))
Path(__file__).with_suffix('.json').write_text(json.dumps(orbits,indent=1)+'\n')
