"""Explicit E8 Cartan 3-form, primitive transgression generators, logical connectivity."""
from itertools import combinations,product
from collections import defaultdict,Counter
import numpy as np
import sympy as sp
import networkx as nx
import json

def run():
    R=[]
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            v=[0]*8;v[i]=a;v[j]=b;R.append(tuple(v))
    R += [v for v in product((-1,1),repeat=8) if v.count(-1)%2==0]
    S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0)]
    for i in range(6):
        v=[0]*8;v[i]=-2;v[i+1]=2;S.append(tuple(v))
    M=sp.Matrix(S).T;G=np.array(M.T*M/4,dtype=int);L=np.tril(G,-1)+np.eye(8,dtype=int)
    C=np.array([tuple(map(int,M.inv()*sp.Matrix(v))) for v in R]);ix={tuple(v):i+8 for i,v in enumerate(C)}
    def br(i,j):
        if i<8 and j<8:return {}
        if i<8:return {j:int(G[i]@C[j-8])}
        if j<8:return {i:-int(G[j]@C[i-8])}
        a,b=C[i-8],C[j-8];c=tuple(a+b);sg=(-1)**int((a@L@b)%2)
        if not any(c):return {k:sg*int(x) for k,x in enumerate(a) if x}
        return {ix[c]:sg} if c in ix else {}
    metric=[{j:int(G[i,j]) for j in range(8) if G[i,j]} for i in range(8)]
    metric += [{ix[tuple(-v)]:-1} for v in C]
    omega={}
    for i,j in combinations(range(248),2):
        vals=defaultdict(int)
        for k,z in br(i,j).items():
            for l,v in metric[k].items():vals[l]+=z*v
        for k,v in vals.items():
            if k>j and v:omega[i,j,k]=v
    assert len(omega)==2696
    def sg(a):return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
    # Exact invariance on generating simple-root raising/lowering matrices.
    for s in S:
        for sign in (-1,1):
            root=ix[tuple(map(int,M.inv()*sp.Matrix([sign*x for x in s])))]
            incoming=defaultdict(list)
            for i in range(248):
                for j,z in br(root,i).items():
                    if z:incoming[j].append((i,z))
            d=defaultdict(int)
            for k,v in omega.items():
                for j in range(3):
                    for i,z in incoming[k[j]]:
                        t=k[:j]+(i,)+k[j+1:]
                        if len(set(t))==3:d[tuple(sorted(t))]+=v*z*sg(t)
            assert not any(d.values())
    # Adjoint power traces on Cartan: p_m(h)=sum_alpha (alpha·h)^m.
    # Jacobian modular nonzero implies independence over Q. Degrees equal
    # fundamental degrees, so triangular graded generator change is invertible.
    deg=[2,8,12,14,18,20,24,30];h=[1,2,4,8,16,32,64,128]
    rows=[]
    for p in (1009,1013,10007):
        J=[[sum(m*pow(sum(a*b for a,b in zip(r,h))%p,m-1,p)*r[i] for r in R)%p for i in range(8)] for m in deg]
        det=int(sp.Matrix(J).det())%p
        assert det!=0,(p,det)
        rows.append(dict(prime=p,determinant=det))
    d=[2*m-1 for m in deg];states=[tuple(s) for k in range(9) for s in combinations(range(8),k) if sum(d[i] for i in s)==124]
    assert len(states)==8 and all(len(s)==4 for s in states)
    sets=[set(s) for s in states];pairs=[(i,7-i) for i in range(4)]
    assert all(d[i]+d[j]==62 for i,j in pairs)
    assert sum(all((i in s)==(j in s) for i,j in pairs) for s in sets)==6
    edges=[(i,j,sum(d[k] for k in sets[i]-sets[j])) for i,j in combinations(range(8),2)]
    thresholds=[]
    for t in sorted(set(v for _,_,v in edges)):
        graph=nx.Graph();graph.add_nodes_from(range(8));graph.add_edges_from((i,j) for i,j,v in edges if v<=t)
        thresholds.append(dict(threshold=t,components=sorted(map(len,nx.connected_components(graph)))))
    assert next(x['threshold'] for x in thresholds if x['components']==[8])==62
    # On abstract exterior basis, diagonal primitive occupancy projectors
    # and directed substitutions produce every matrix unit by connected paths.
    # This does not identify physical Hermitian contractions with abstract ones.
    occ=np.array([[int(i in s) for i in range(8)] for s in sets])
    assert len(set(tuple(v) for v in occ))==8
    graph=nx.Graph();graph.add_nodes_from(range(8));graph.add_weighted_edges_from(edges)
    tree=list(nx.minimum_spanning_tree(graph).edges(data=True));assert max(z['weight'] for _,_,z in tree)==62
    return dict(three_form=dict(nonzero=len(omega),root_triples=sum(i>=8 for i,j,k in omega),cartan_root_pairs=sum(i<8 for i,j,k in omega),
        sparse_entries=[[*k,v] for k,v in omega.items()],generator_invariance_checks=16,basis='8 simple coroots +240 root vectors, invariant metric G and -1 root pairs'),
        primitive_traces=dict(degrees=deg,transgression_degrees=d,cartan_point=h,modular_Jacobian=rows,
            recipe='Alt Tr_ad(ad_x1 ad_[x2,x3] ... ad_[x(2m-2),x(2m-1)]) with symmetric polarization of trace power; nonzero scalar conventional'),
        logical=dict(states=[[d[i] for i in s] for s in states],complement_pairs=[(i,j) for i,j in combinations(range(8),2) if not sets[i]&sets[j]],edges=edges,
            thresholds=thresholds,minimum_spanning_tree=[(i,j,z['weight']) for i,j,z in tree],
            scope='abstract primitive substitution algebra generates M8; physical Fock Gram and adjoints not computed, threshold not physical body-order lower bound or gate count'))
if __name__=='__main__':print(json.dumps(run(),indent=2))
