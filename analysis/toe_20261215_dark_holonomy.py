"""Forty rational six-spaces from the original W33 incidence.

The transport on adjacent lines is normalized orthogonal projection.
Checks use integer matrices, with explicit scale factors. The closure
argument uses simple rotations and the Lie algebra of their circle groups.
"""
from pathlib import Path
from collections import Counter
from itertools import combinations
from functools import lru_cache
from math import isqrt
import json
import numpy as np
import sympy as sp
from toe_20261215_spectral_w33 import graph,edges,adjacency,iso
from toe_20261215_fermat_weights import construction
from toe_20261215_spectral_channel_bridge import rr
P=Path(__file__).parent
eye=np.eye(6,dtype=int)
g=np.kron(np.eye(3,dtype=int),[[2,-1],[-1,2]])
gi=np.kron(np.eye(3,dtype=int),[[2,1],[1,2]])
assert np.array_equal(g@gi,3*eye)
def span_mod(v):
    return len(rr(np.array(v,dtype=int).reshape(len(v),-1))[1])
def adj_num(H):
    d=gi@H.T@g
    assert not np.any(d%3)
    return d//3
def lie(v):
    B=list(v)
    while True:
        piv=rr(np.array(B).reshape(len(B),-1).T)[1]
        B=[B[i] for i in piv]
        if len(B)==15:return 15
        D=B+[(a@b-b@a)%10009 for a,b in combinations(B,2)]
        if span_mod(D)==len(B):return len(B)
        B=D

def build():
    E,mark,_,_=graph();adj=adjacency(E)
    M=np.zeros((40,40),int)
    for a,b in E:M[a,b-40]=1
    MM=M.copy()
    for i in mark:a,b=E[i];MM[a,b-40]=0
    N,W,D,B,R=construction()
    T=[];frames=[];mass=Counter();roots=Counter()
    for l in range(40,80):
        f=iso(edges(),E,l)
        supp=[j-40 for j in f[53:]]
        X=np.zeros((6,40),int);X[:,supp]=B
        assert not np.any(M@X.T)
        assert np.array_equal(X@X.T,9*g)
        # Identification independent of the isomorphism: dimension six
        # for the kernel with zeros on the base and all meeting lines.
        assert set(supp)=={j for j in range(40) if not set(adj[l])&set(adj[j+40])}
        assert len(rr(M[:,supp])[1])==21
        T.append(X);frames.append(f)
        v=np.zeros((54,40),int);v[:,supp]=np.vstack([D,-D])
        z=np.zeros((72,40),int);z[:,supp]=R
        mass.update(map(tuple,v));roots.update(map(tuple,z))
    return E,mark,M,MM,np.array(T),frames,mass,roots

def main():
    E,marks,M,MM,X,frames,mass,roots=build()
    Ps=X.transpose(0,2,1)@gi@X # 27 times projectors
    assert np.array_equal(Ps@Ps,27*Ps)
    assert len(rr(M)[1])==25
    S=Ps.sum(0)
    assert not np.any(M@S) and np.array_equal(S@S,432*S) and np.trace(S)==432*15
    A=M.T@M-4*np.eye(40,dtype=int)
    nb=[list(map(int,np.flatnonzero(row))) for row in A]
    assert all(len(row)==12 for row in nb)
    stats=Counter()
    for i,j in combinations(range(40),2):
        U=Ps[i]@Ps[j]@Ps[i]
        if A[i,j]:
            assert np.array_equal(U,243*Ps[i]);stats['meeting']+=1
        else:
            # On im P_i, P_i P_j P_i has eigenvalues 1 and 1/9.
            Q=gi@X[i]@Ps[j]@X[i].T
            assert not np.any((Q-729*eye)@(Q-81*eye)) and np.trace(Q)==2*729+4*81
            stats['skew']+=1
    @lru_cache(None)
    def hop(j,i):
        assert A[i,j]
        q=gi@X[j]@X[i].T
        assert not np.any(q%3)
        v=q//3 # divide by sqrt(27) in orthogonal frames
        assert np.array_equal(v.T@g@v,27*g)
        return v
    # Rational proof that an orientation can be chosen on the whole atlas.
    eps={0:1};queue=[0]
    for i in queue:
        for j in nb[i]:
            d=int(sp.Matrix(hop(j,i)).det(method='domain-ge'))
            assert abs(d)==27**3
            s=eps[i]*(1 if d>0 else -1)
            if j not in eps:eps[j]=s;queue.append(j)
            assert eps[j]==s
    assert len(eps)==40
    def word(path):
        H=eye
        for i,j in zip(path,path[1:]):H=hop(j,i)@H
        return H
    def matrix_key(m):return tuple(map(int,m.ravel()))
    def loops(i):
        tri=[];paths=[];sq=[]
        for j in nb[i]:
            for k in nb[j]:
                if k==i:continue
                if k in nb[i]:
                    t=word([i,j,k,i])
                    assert not np.any(t%81)
                    t=t//81 # J = t/sqrt(3)
                    assert np.array_equal(t@t,-3*eye)
                    tri.append(t);continue
                for l in nb[k]:
                    if l in nb[i] and l!=j:
                        path=[i,j,k,l,i]
                        q=word(path)
                        assert not np.any(q%81)
                        q=q//81 # R = q/9
                        d=q-9*eye
                        # Orthogonal, rank two off identity over Q. The
                        # polynomial is squarefree, its trace fixes multiplicities.
                        assert not np.any(d@(q@q+14*q+81*eye)) and np.trace(q)==22
                        assert np.array_equal(q.T@g@q,81*g)
                        sq.append(q);paths.append(path)
        assert len(tri)==24 and len(sq)==324
        assert len(set(map(matrix_key,tri)))==8
        assert all(not np.any(t@u-u@t) for t,u in combinations(tri,2))
        assert len(set(map(matrix_key,sq)))==324
        return tri,paths,sq
    tri,paths,sq=loops(0)
    axes=[q-adj_num(q) for q in sq]
    assert all(not np.any(x.T@g+g@x) for x in axes)
    ix=rr(np.array(axes).reshape(324,-1).T)[1]
    assert len(ix)==12
    # Upper bound from the three independent skew matrices of the
    # commuting triangles. The rank is independent of modular choices.
    assert sp.Matrix(np.array(tri).reshape(-1,36)).rank()==3
    assert all(np.trace(a@b)==0 for a in axes for b in tri)
    assert lie([axes[i] for i in ix])==15
    # Three rotation planes are necessary for all of R^6. Search a
    # short certificate for three loops with the full Lie closure.
    best=None
    for j,k in combinations(range(1,len(sq)),2):
        sel=[0,j,k]
        if len(rr(np.hstack([axes[t] for t in sel]))[1])<6:continue
        if lie([axes[t] for t in sel])==15:
            best=sel;break
    assert best is not None
    cut=[i for i in range(40) if not np.any(MM@X[i].T)]
    assert cut==[30,39]
    assert len(rr(np.vstack(X[cut]))[1])==10
    assert set(mass.values())=={4} and len(mass)==540
    assert len(roots)==2880 and set(roots.values())=={1}
    def survives(d):
        V=np.array(list(d))
        Y=V[~np.any(V@MM.T,axis=1)]
        assert len(rr(Y)[1])==12
        return len(Y)
    return dict(base_label=40,meeting_pairs=stats['meeting'],skew_pairs=stats['skew'],
                meeting_cosines_squared=['1/3']*6,skew_cosines_squared=['1','1']+['1/9']*4,
                sum_of_projectors_on_original_kernel=16,orientation=[eps[i] for i in range(40)],
                directed_triangles=len(tri),triangle_distinct=8,triangle_commuting_rank=3,
                directed_induced_squares=len(sq),square_distinct=324,cosine='-7/9',
                skew_axes_dimension=12,lie_closure_dimension=15,closed_holonomy_group='SO(6)',
                witness_paths=[[40+i for i in paths[t]] for t in best],
                witness_numerators_over_9=[sq[t].tolist() for t in best],
                gram_divided_by_9=g.tolist(),native_compatible_base_lines=[40+t for t in cut],
                compatible_sum_rank=10,compatible_intersection_rank=2,
                global_distinct_weights=len(mass),global_distinct_roots=len(roots),
                surviving_weights=survives(mass),surviving_roots=survives(roots),
                local_basis_rows=X.tolist(),scope='Normalized projection on the full incidence graph. A selected three-deletion graph preserves two complete fibers. No unit-success assumption for a projective measurement.')
if __name__=='__main__':
    r=main()
    (P/'toe_20261215_dark_holonomy_results.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
    print({k:v for k,v in r.items() if k not in ['local_basis_rows','witness_numerators_over_9']},flush=True)
