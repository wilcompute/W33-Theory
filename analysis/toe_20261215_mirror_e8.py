"""Two orientations of the incidence graph give dual E6 lattices after scaling.
Use a saturated nullspace at point zero and transport through the group.
Check all 320 chart supports, both selected left E8 gluings, and their closure.
"""
from pathlib import Path
from itertools import product
import numpy as np
import sympy as sp
import json
from toe_20261215_matching_law import G,E,M,Z,read
from toe_20261215_spectral_channel_bridge import rr
P=Path(__file__).parent

def local():
    supp=[j for j in range(40) if j and j not in Z[0]]
    H=sp.Matrix([[int(j in G[k]) for j in supp] for k in range(40,80)])
    B=sp.Matrix.hstack(*H.nullspace()).T
    # Free columns are the identity, hence an integral basis is saturated.
    free=sorted(set(range(27))-set(H.rref()[1]))
    assert B[:,free]==sp.eye(6) and all(v.q==1 for v in B)
    Q=B*B.T/6
    assert Q.det()==3 and Q.diagonal()==sp.ones(1,6)*2
    assert all(v.q==1 for v in Q)
    # Dual vectors are indexed by their integral pairings with the basis.
    # At squared norm 2 or less they are in {-1,0,1} except for +/- basis
    # roots themselves (equality case in Cauchy-Schwarz).
    L=np.array(list(product([-1,0,1],repeat=6)))
    U=np.array(3*Q.inv(),int)
    q=np.sum((L@U)*L,axis=1)
    assert min(q[q>0])==4
    V=L@U
    W=V[q==4]
    assert len(W)==54
    W=W[np.all((W-W[0])%3==0,axis=1)]
    assert len(W)==27
    assert np.all(V[q==6]%3==0)
    I=np.eye(6,dtype=int)
    R=np.vstack([V[q==6]//3,I,-I])
    R=R@np.array(B,int)
    W=W@np.array(B,int)
    assert len(set(map(tuple,R)))==72
    assert set((R@R.T).ravel())=={-12,-6,0,6,12}
    assert np.all(np.diag(W@W.T)==72)
    assert not np.any((R@W.T)%18)
    assert not np.any((W-W[0])%3)
    def ambient(X):
        A=np.zeros((len(X),40),int)
        A[:,supp]=X
        return A
    return ambient(R),ambient(W),np.array(Q,int),free

def paths():
    edges_at=[{i for i,e in enumerate(E) if a in e} for a in range(80)]
    generators=[]
    for f in read('matching_law')['generators']:
        p=[edges_at.index({f[j] for j in s}) for s in edges_at]
        assert {(p[a],p[b]) for a,b in E}==set(E)
        generators.append(p)
    out={0:np.arange(40)};queue=[0]
    for i in queue:
        for p in generators:
            if p[i] not in out:
                out[p[i]]=np.array(p)[out[i]]
                queue.append(p[i])
    assert len(out)==40
    return out

def roots(R,W,T):
    # Real coordinate (x + sqrt(3) y)/(72 sqrt(6)).
    x=np.zeros((240,40),np.int64)
    y=np.zeros_like(x)
    x[:72]=72*R
    y[72:78]=[6*(u-v) for i,u in enumerate(T) for j,v in enumerate(T) if i!=j]
    x[78:159]=24*np.repeat(W,3,axis=0)
    y[78:159]=np.tile(2*(3*T-T.sum(0)),(27,1))
    x[159:]=-x[78:159]
    y[159:]=-y[78:159]
    return x,y

def verify(x,y):
    D=6*72**2
    assert not np.any(x@y.T)
    B=x@x.T+3*y@y.T
    assert not np.any(B%D)
    B//=D
    assert np.all(np.diag(B)==2) and np.array_equal(B@B,60*B)
    A=np.column_stack([x,y])
    lookup={tuple(v):i for i,v in enumerate(A)}
    assert len(lookup)==240
    pos={i for i,v in enumerate(A) if v[np.flatnonzero(v)[0]]>0}
    simple=sorted(i for i in pos if not any(B[i,j]==1 and lookup[tuple(A[i]-A[j])] in pos for j in pos))
    gram=B[np.ix_(simple,simple)]
    assert len(simple)==8 and sp.Matrix(gram).det()==1
    assert set(gram.ravel())=={-1,0,2}
    for i in simple:
        assert all(tuple(z) in lookup for z in A-np.outer(B[:,i],A[i]))
    return simple,gram

def check_closure(charts):
    # Each mixed root shares the same E6 weight component with its mate
    # from the other frame. The A2 directions are orthogonal.
    p=10009
    t=next(i for i in range(p) if i*i%p==3)
    c=pow(6*72**2,-1,p)
    pair=[]
    for x,y,S in charts:pair.append((x+t*y)%p)
    a,b=pair[0][78],pair[1][78]
    assert (a@b*c*3-4)%p==0
    gens=np.vstack([L[S] for L,(_,_,S) in zip(pair,charts)])
    assert np.all(np.diag(gens@gens.T)*c%p==2)
    tri=np.triu_indices(40,1)
    pivot=[];basis=[];mats=[];tags=[]
    def ins(Q,tag):
        v=Q[tri].copy()%p
        for j,d in zip(pivot,basis):
            if v[j]:v=(v-v[j]*d)%p
        h=np.flatnonzero(v)
        if len(h):
            j=int(h[0])
            basis.append(v*pow(int(v[j]),-1,p)%p)
            pivot.append(j);mats.append(Q);tags.append(tag)
    ins((np.outer(a,b)-np.outer(b,a))%p,[-1,-1])
    for i,H in enumerate(mats):
        for j,r in enumerate(gens):
            q=H@r%p
            ins((H+c*(np.outer(r,q)-np.outer(q,r)))%p,[i,j])
            if len(mats)==45:break
        if len(mats)==45:break
    assert len(mats)==45
    return dict(prime=p,sqrt_three=t,inner_product='4/3',cosine='-1/9',
                span=len(mats),parent_generator=tags)

def main():
    R0,W0,Q,free=local()
    H=np.zeros((40,40),int)
    for a,b in E:H[a,b-40]=1
    maps=paths()
    marked=H.copy()
    for i in M:a,b=E[i];marked[a,b-40]=0
    archived=read('dark_holonomy')['local_basis_rows']
    results=[];chosen=[];rows=[]
    for side,J in enumerate([H.T,H]):
        P24=24*np.eye(40,dtype=int)-4*J.T@J+np.ones((40,40),int)
        assert not np.any(J@P24) and np.array_equal(P24@P24,24*P24)
        for center in range(40*side,40*side+40):
            if not side:
                perm=np.argsort(maps[center])
                R,W=R0[:,perm],W0[:,perm]
                B=R
            else:B=np.array(archived[center-40])
            assert not np.any(J@B.T)
            for anchor in G[center]:
                pencil=[v for v in G[anchor] if v!=center]
                T=P24[np.array(pencil)-40*side]
                Y=T[1:]-T[:1]
                assert not np.any(B@Y.T)
                support=set((np.flatnonzero(np.any(np.vstack([B,Y]),axis=0))+40*side).tolist())
                zeros=set(range(40*side,40*side+40))-support
                expected=({center}|set(Z[center]))-set(pencil)
                assert zeros==expected and len(zeros)==10
                removed={E[i][side] for i in M}
                if not removed<=zeros:continue
                results.append([center,anchor])
                if not side:
                    x,y=roots(R,W,T)
                    assert not np.any(marked.T@x.T) and not np.any(marked.T@y.T)
                    S,C=verify(x,y)
                    chosen.append((x,y,S))
                    rows.append(dict(center=center,anchor=anchor,pencil=pencil,
                       simple_indices=S,cartan=C.tolist(),simple_x=x[S].tolist(),simple_y=y[S].tolist()))
    assert sorted(results)==[[9,52],[9,69],[70,21],[79,33]]
    assert np.array_equal(chosen[0][0],chosen[1][0])
    assert not np.any(chosen[0][1]@chosen[1][1].T)
    assert len(rr(np.vstack([chosen[0][0],chosen[0][1],chosen[1][1]]))[1])==10
    proof=check_closure(chosen)
    return dict(left_metric_divisor=6,left_gram=Q.tolist(),free_indices_on_support=free,
               determinant=3,root_count=72,weight_count=54,root_frame=R0.tolist(),
               weight_orbit_times_three=W0.tolist(),charted_flags=320,
               survivors=results,left_frames=rows,encoding='(x + sqrt(3) y)/(72 sqrt(6))',
               shared_roots=72,intersection=6,span=10,closure=proof,
               scope='Root and dual metrics use different scale factors. The selected left frames share E6. Their reflection closure acts on ten of the twelve left zero modes.')
if __name__=='__main__':
    data=main()
    (P/'toe_20261215_mirror_e8_results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data['survivors'],data['closure']['span'])
