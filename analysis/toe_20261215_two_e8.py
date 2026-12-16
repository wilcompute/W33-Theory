"""Two surviving E8 frames and a dense real reflection group in dimension 12.

Each incidence flag gives orthogonal rank-six and rank-two subspaces.
Normalize by the measured Gram factors and use either discriminant gluing.
A root is represented as (a+b*sqrt(2))/72. No floating point arithmetic.
"""
from itertools import combinations,product
from collections import Counter
import json
from pathlib import Path
import numpy as np
import sympy as sp
from toe_20261215_spectral_w33 import graph,edges,iso,read
from toe_20261215_fermat_weights import construction
from toe_20261215_spectral_channel_bridge import rr,p
P=Path(__file__).parent
N=72
rt=4419
assert rt**2%p==2

def lift(f,i,P24,D,R):
    supp=[t-40 for t in f[53:]]
    triple=[v-40 for v in f[41+3*i:44+3*i]]
    x=np.zeros((240,40),np.int64)
    y=np.zeros_like(x)
    x[:72,supp]=24*R
    A=P24[triple,:]
    y[72:78]=np.array([3*(A[u]-A[v]) for u,v in product(range(3),repeat=2) if u!=v])
    x[78:159,supp]=24*np.repeat(D,3,axis=0)
    y[78:159]=np.tile(3*A-A.sum(0),(27,1))
    x[159:]=-x[78:159];y[159:]=-y[78:159]
    return x,y,triple

def check(x,y):
    assert not np.any(x@y.T)
    num=x@x.T+2*y@y.T
    assert not np.any(num%N**2)
    B=num//N**2
    assert np.all(np.diag(B)==2) and np.array_equal(B@B,60*B)
    hist=Counter({-2:1,-1:56,0:126,1:56,2:1})
    assert all(Counter(r)==hist for r in B)
    # Exact irreducible simply laced Cartan matrix and reflection closure.
    # Order roots lexicographically in their rational-pair representation.
    root=np.c_[x,y]
    ix={tuple(row):j for j,row in enumerate(root)}
    assert len(ix)==240
    positive=[j for j,q in enumerate(root) if q[np.flatnonzero(q)[0]]>0]
    assert len(positive)==120
    pos=set(positive);simple=[]
    for j in positive:
        if not any(B[j,k]==1 and ix[tuple(root[j]-root[k])] in pos for k in positive):
            simple.append(j)
    assert len(simple)==8
    G=B[np.ix_(simple,simple)]
    assert sp.Matrix(G).det()==1 and set(G.ravel())=={2,0,-1}
    deg=list(np.sum(G==-1,axis=1))
    assert sorted(deg)==[1,1,1,2,2,2,2,3]
    for j in simple:
        assert all(tuple(r) in ix for r in root-np.outer(B[:,j],root[j]))
    return simple,G

def algebra_rank(a,b,s,t):
    # Reduction of the exact field Q(sqrt(2)) in a good residue field.
    # Work with bivectors in the 40-dimensional space. Keep only upper
    # triangle since all are skew. Conjugate the initial circle by simple
    # reflections of both E8 systems, closing its linear span.
    X,Y,S=a;U,V,T=b
    X1=(X+s*rt*Y)%p*pow(N,-1,p)%p
    X2=(U+t*rt*V)%p*pow(N,-1,p)%p
    assert np.all(np.diag(X1@X1.T)%p==2) and np.all(np.diag(X2@X2.T)%p==2)
    i,j=map(int,np.argwhere(np.abs(X[:72]@U[:72].T)==N**2//3)[0])
    v,w=X1[i],X2[j]
    assert not np.any(Y[i]) and not np.any(V[j])
    h=int(X[i]@U[j])
    assert abs(3*h)==N**2
    gens=np.vstack([X1[S],X2[T]])
    assert not np.any(np.diag(gens@gens.T)%p-2)
    tri=np.triu_indices(40,1)
    basis=[];mats=[];piv=[];step=[]
    def append(z,tag):
        y=z[tri].copy()%p
        for k,c in zip(piv,basis):
            if y[k]:y=(y-y[k]*c)%p
        lead=np.flatnonzero(y)
        if len(lead):
            k=int(lead[0]);basis.append(y*pow(int(y[k]),-1,p)%p)
            piv.append(k);mats.append(z);step.append(tag)
    append((np.outer(v,w)-np.outer(w,v))%p,[-1,-1])
    for n,z in enumerate(mats):
        for g,r in enumerate(gens):
            q=z@r%p
            assert not int(r@q)%p
            append((z+np.outer(r,q)-np.outer(q,r))%p,[n,g])
            if len(mats)==66:break
        if len(mats)==66:break
    assert len(mats)==66
    return dict(glue_signs=[s,t],initial_pair=[i,j],inner_product=str(sp.Rational(h,N**2)),
                conjugate_span=len(mats),basis_parent_generator=step)

def main():
    E,marks,_,_=graph()
    H=np.zeros((40,40),int)
    for a,b in E:H[a,b-40]=1
    A=H.copy()
    for i in marks:
        a,b=E[i];A[a,b-40]=0
    P24=24*np.eye(40,dtype=int)-4*H.T@H+np.ones((40,40),int)
    assert np.array_equal(P24@P24,24*P24) and not np.any(H@P24)
    assert np.trace(P24)==24*15
    d=read('dark_holonomy')
    B=np.array(d['local_basis_rows'])
    _,_,D,_,R=construction()
    witnesses=[];charts=[];hist=Counter()
    for base in range(40,80):
        f=iso(edges(),E,base)
        total=[B[base-40],P24[base-40:base-39]]
        for i in range(4):
            x,y,triple=lift(f,i,P24,D,R)
            assert not np.any(H@x.T) and not np.any(H@y.T)
            assert not np.any(x@y.T)
            assert not np.any((x@x.T+2*y@y.T)%N**2)
            assert np.all(np.sum(x*x+2*y*y,axis=1)==2*N**2)
            T=y[72:74]
            assert np.array_equal(T@T.T,N*N//2*np.array([[2,1],[1,2]]))
            assert all(not np.any(t@T.T) for t in total)
            total.append(T)
            obs=A@np.vstack([B[base-40],T]).T
            r=len(rr(obs)[1])
            hist[8-r]+=1
            if not np.any(obs):
                assert not np.any(A@x.T) and not np.any(A@y.T)
                S,G=check(x,y)
                witnesses.append(dict(line=base,point=f[i],pencil=[a+40 for a in triple],
                         simple_indices=S,cartan=G.tolist(),simple_rational_numerators=x[S].tolist(),
                         simple_radical_numerators=y[S].tolist(),root_count=240))
                charts.append((x,y,S))
        assert len(rr(np.vstack(total))[1])==15
    assert [(r['line'],r['point']) for r in witnesses]==[(70,21),(79,33)]
    def material(f):
        x,y,S=f
        return sp.Matrix(np.vstack([x[:72],y[72:78]])).T.columnspace()
    L,R=[sp.Matrix.hstack(*material(z)).T for z in charts]
    assert L.rows==R.rows==8 and L.col_join(R).rank()==12
    Q=(L*L.T).inv()*(L*R.T)*(R*R.T).inv()*(R*L.T)
    spectrum={str(k):int(v) for k,v in Q.eigenvals().items()}
    assert spectrum=={'1':4,'4/9':1,'4/81':1,'1/9':2}
    results=[algebra_rank(*charts,s,t) for s,t in product([1,-1],repeat=2)]
    return dict(removed_edges=sorted(marks),surviving_ranks_by_flag=dict(hist),
                root_encoding='(rational_numerators + sqrt(2)*radical_numerators)/72',
                surviving_charts=witnesses,span_rank=12,intersection_rank=4,
                principal_cosines_squared=spectrum,residue_prime=p,sqrt_two=rt,
                reflection_tests=results,closed_reflection_group='O(12)',
                even_word_closure='SO(12)',scope='Lie closure of the two constructed root reflection groups. The lifts use a metric normalization and a choice of gluing sign per frame. Reflection operations are extra controls. The graph Hamiltonian alone does not implement these operations.')
if __name__=='__main__':
    r=main()
    (P/'toe_20261215_two_e8_results.json').write_text(json.dumps(r,indent=2)+'\n')
    print(r['surviving_ranks_by_flag'],r['principal_cosines_squared'],[q['conjugate_span'] for q in r['reflection_tests']])
