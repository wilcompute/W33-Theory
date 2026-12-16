"""Reconstruct E6 and its dual from the 36 by 27 incidence block.

All scalar products in the 27 component coordinates are divided by nine.
There is an S4 sign in the map to the actual Fermat lines. The usual
incidence matrix and the signed matrix have different images.
"""
from collections import Counter
from itertools import product, combinations, permutations
import math,json
from pathlib import Path
import numpy as np
import sympy as sp
from toe_20261215_spectral_w33 import A,fiber,I,F,orbit,act,generated,read
P=Path(__file__).parent
parts=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
axes=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]],int)
C=np.array(A)@axes.T%3
assert len(set(map(tuple,C)))==27
assert np.array_equal((C@axes)%3,np.array(A))
lines=list(product(F,repeat=3)) # partition index and two phases
def sign(q):
    return (-1)**sum(q[i]>q[j] for i,j in combinations(range(len(q)),2))
def construction():
    N=np.array([[int((v[i]-v[j])%3==r and (v[k]-v[l])%3==s) for v in A]
                for t,r,s in lines for (i,j),(k,l) in [parts[t]]])
    W=np.array([[int(orbit(i,b)==a) for b in A] for i,a in fiber])
    assert np.all(N.sum(0)==3) and np.all(N.sum(1)==3)
    assert np.all(W.sum(0)==4) and np.all(W.sum(1)==3)
    D=[]
    for h,(t,r,s) in enumerate(lines):
        v=C[N[h]>0]
        assert all(len(set(v[:,j]))==(3 if j==t else 1) for j in F)
        i,j=(t+1)%3,(t+2)%3
        D.append((C[:,i]==v[0,i]).astype(int)-(C[:,j]==v[0,j]).astype(int))
    D=np.array(D)
    y=[(C[:,i]==a).astype(int) for i,a in product(F,repeat=2)]
    B=np.array([y[3*i+j]-y[3*i+(j+1)%3] for i in F for j in range(2)])
    # Roots of the dual of the current lattice. Axis differences and
    # the diagonal glue coset with its negation.
    R1=np.array([y[3*i+j]-y[3*i+(j+1)%3] for i,j in product(F,repeat=2)])
    R2=np.array([y[i]+y[3+j]+y[6+k]-1 for i,j,k in product(F,repeat=3)])
    roots=np.vstack([R1,-R1,R2,-R2])
    return N,W,D,B,roots

def main():
    N,W,D,B,roots=construction()
    inv=np.eye(27,dtype=int);J=np.ones((27,27),dtype=int)
    dist=np.count_nonzero(C[:,None]!=C[None,:],axis=2)
    assert np.array_equal(N.T@N,3*inv+(dist==1))
    assert np.array_equal(W.T@W,4*inv+(dist==3))
    assert not np.any(W@D.T) and not np.any(W@roots.T)
    assert sp.Matrix(W).rank()==21 and sp.Matrix(D).rank()==6
    assert np.array_equal(D.T@D,6*(2-dist))
    # Actual lines in the Fermat surface meet in one point if they share
    # an equation in one partition or satisfy the cross-partition phase test.
    Q=np.array([[int(h==t and ((a==r)!=(b==s))) for t,r,s in lines] for h,a,b in lines])
    H=N@N.T-3*inv+Q
    # Independent projective intersection and tritangent containment
    # over Q(omega), using polynomial reduction in omega.
    z=sp.symbols('z')
    def eq(i,j,r):
        u=[0]*4;u[i]=1;u[j]=z**r
        return u
    L=[sp.Matrix([eq(i,j,r),eq(k,l,s)]) for t,r,s in lines for (i,j),(k,l) in [parts[t]]]
    def vanishes(t):return sp.rem(t,z*z+z+1,z)==0
    for i,j in combinations(range(27),2):
        assert int(vanishes(L[i].col_join(L[j]).det()))==H[i,j]
    for idx,(t,r,s) in enumerate(lines):
        (i,j),(k,l)=parts[t]
        for a,v in enumerate(A):
            h=[z**((-e)%3) for e in v]
            ok=vanishes(h[j]-h[i]*z**r) and vanishes(h[l]-h[k]*z**s)
            assert int(ok)==N[idx,a]
    assert np.array_equal(H@H,5*inv-4*H+5*J)
    assert np.array_equal(D@D.T,9*(inv-H)+3*J)
    assert not np.any((H+5*inv)@D) and not np.any(N.T@D)
    assert sp.Matrix(N).rank()==19
    # Independent lattice checks via the six-dimensional axis basis.
    basis=sp.Matrix(B)
    gram=basis*basis.T/9
    assert gram.det()==27
    weights=np.vstack([D,-D])
    def as_tuples(rows):return set(map(tuple,rows))
    assert len(as_tuples(weights))==54 and len(as_tuples(roots))==72
    assert np.all(np.diag(roots@roots.T)==18)
    assert np.all(np.diag(weights@weights.T)==12)
    assert not np.any(roots@roots.T%9) and not np.any(roots@weights.T%9)
    # Include the integer cocharacter lattice of all currents. Compute the
    # gcd of full minors via Smith form to check saturation.
    from sympy.matrices.normalforms import smith_normal_form
    def lattice_index(Y):
        d=smith_normal_form(sp.Matrix(Y),domain=sp.ZZ)
        return math.prod([abs(int(d[i,i])) for i in range(min(d.shape)) if d[i,i]])
    assert lattice_index(weights)==1 and lattice_index(roots)==3
    # Positive roots wrt an explicit regular functional.
    reg=sp.Matrix([2**i for i in range(27)])
    products=list(sp.Matrix(roots)*reg)
    assert all(products)
    pos=as_tuples([v for v,t in zip(roots,products) if t>0])
    decomposable={tuple(np.array(a)+b) for a in pos for b in pos}
    simple=np.array(sorted(pos-decomposable))
    assert simple.shape==(6,27)
    Cartan=simple@simple.T//9
    assert sp.Matrix(Cartan).det()==3
    assert set(Cartan.ravel())=={-1,0,2}
    assert sorted(np.sum(Cartan==-1,axis=1))==[1,1,1,2,2,3]
    # Independent Weyl group closure on the 27 positive-orientation weights.
    ix={tuple(row):j for j,row in enumerate(D)}
    refl=[]
    for v in roots:
        Y=D-np.outer(D@v//9,v)
        perm=[ix[tuple(t)] for t in Y]
        assert np.array_equal(H[np.ix_(perm,perm)],H)
        if tuple(v) in as_tuples(simple):refl.append(perm)
    assert len(generated(refl,27))==51840
    # Full spectral action, including the sign twist on the six-space.
    classes={};hist=Counter();hom=twisted=0
    for q in permutations(I):
        for h in A:
            action=act(q,h)
            sigma=[t-53 for t in action[53:]]
            target={tuple(a):j for j,a in enumerate(N[:,sigma])}
            tau=[target[tuple(a)] for a in N]
            assert np.array_equal(N[np.ix_(tau,sigma)],N)
            assert np.array_equal(D[np.ix_(tau,sigma)],sign(q)*D)
            assert np.array_equal(H[np.ix_(tau,tau)],H)
            # Ranks and traces via integer Gram numerators.
            tr0=sum((D.T@D)[i,sigma[i]] for i in range(27))
            tr1=sum((D@D.T)[i,tau[i]] for i in range(27))
            assert tr0%54==0 and tr1==sign(q)*tr0
            c=int((tr0//54)*(tr1//54))
            hom+=c;twisted+=sign(q)*c
            hist[sign(q)]+=1
            classes[tuple(tau)]=sigma
    assert len(classes)==648 and hom==0 and twisted==648
    print('W rank 21. Ordinary Hom',hom,'twisted Hom',twisted//648,'Cartan',Cartan.tolist(),flush=True)
    return dict(coordinates=C.tolist(),axes=axes.tolist(),partitions=parts,line_labels=lines,
                tritangent_incidence=N.tolist(),outside_incidence=W.tolist(),signed_map=D.tolist(),
                meeting_graph=H.tolist(),rank_outside=21,rank_tritangent=19,sign_map_rank=6,
                ordinary_hom=0,sign_twisted_hom=1,cartan=Cartan.tolist(),simple_roots=simple.tolist(),
                weight_norm_squared='4/3',dual_weight_count=54,weight_lattice_det='1/3',
                roots=roots.tolist(),root_norm_squared=2,root_lattice_det=3,
                root_index_in_saturated_kernel=3,weyl_generators=refl,weyl_order=51840,
                scope='All metrics use the ambient scalar product divided by nine. The monodromy action corresponds to the signed intertwiner and requires a choice of frame on the coordinate Fermat surface.')
if __name__=='__main__':
    (P/'toe_20261215_fermat_weights_results.json').write_text(json.dumps(main(),indent=2)+'\n')
