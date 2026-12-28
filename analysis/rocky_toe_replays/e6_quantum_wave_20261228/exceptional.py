"""Root-channel checks and the two different actions on Hesse data."""
import itertools as it
import json
import numpy as np


def e7():
    # (2 * D5 components, 2 * sixth component, sqrt(2) * seventh)
    unit=np.eye(7,dtype=int)
    R={tuple(2*(a*unit[i]+b*unit[j])) for i,j in it.combinations(range(6),2)
       for a,b in it.product([-1,1],repeat=2)}
    R.update(tuple(i*unit[6]) for i in [-2,2])
    R.update(v for v in it.product([-1,1],repeat=7) if np.prod(v[:6])==1)
    mat=np.array(sorted(R))
    assert len(R)==126
    gram=(mat@np.diag([1]*6+[2])@mat.T)
    assert (gram%4==0).all() and (gram.diagonal()==8).all()
    for a,row in zip(mat,gram//4):
        assert all(tuple(z) in R for z in mat-row[:,None]*a)
    # D5 lepton and antilepton weights, with matching weak signs in each pair.
    Nbar=-2*unit[6]
    rows=[]
    for i,j in it.product([0,1],repeat=2):
        count=0
        for color,L,Rw in it.product(range(3),[-1,1],[-1,1]):
            c=[-1]*3
            c[color]=1
            q=np.array(c+[L,L,1,1])
            qc=np.array([-x for x in c]+[Rw,-Rw,1,1])
            h=-np.array([1]*3+[L,L,1,1-2*i])
            hc=-np.array([-1]*3+[Rw,-Rw,1,1-2*j])
            assert all(tuple(z) in R for z in [q,qc,h,hc,Nbar,q+i*Nbar,qc+j*Nbar])
            a,b=q+i*Nbar+h,qc+j*Nbar+hc
            assert tuple(a) in R and np.array_equal(a,-b)
            assert np.array_equal(q+qc+h+hc,-(i+j)*Nbar)
            count+=1
        rows.append(dict(left_prime=i,right_prime=j,Nbar=i+j,components=count))
    return rows


def hesse():
    w=np.exp(2j*np.pi/3)
    X=np.roll(np.eye(3),1,axis=0)
    Z=np.diag(w**np.arange(3))
    H=[w**k*np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j)
       for i,j,k in it.product(range(3),repeat=3)]
    f=np.array([0,1,-1])/np.sqrt(2)
    V=np.array([u@f for u in H[::3]])
    assert np.allclose(abs(V@V.conj().T)**2,.25+.75*np.eye(9))
    P=np.array([np.outer(v,v.conj()) for v in V])
    assert np.linalg.matrix_rank(P.reshape(9,9))==9
    areas=[abs(np.linalg.det(V[list(t)]))**2 for t in it.combinations(range(9),3)]
    assert np.allclose(sorted(areas),[0]*12+[3/8]*72)
    rng=np.random.default_rng(345)
    A,B,C=rng.normal(size=(3,3,3))+1j*rng.normal(size=(3,3,3))
    def norm(a,b,c):
        return sum(np.linalg.det(m) for m in (a,b,c))-np.trace(a@b@c)
    def pack(a,b,c):
        # rows index carrier, columns index multiplicity
        t=np.zeros_like(a)
        for i,j in it.product(range(3),repeat=2):
            t[(-i-j)%3,(i-j)%3]=a[i,j]
        return np.hstack((t,b,c.T))
    err=0.
    for u in H:
        blocks=u@A@u.T,u.conj()@B,C@u.conj().T
        err=max(err,abs(norm(*blocks)-norm(A,B,C)),
                np.max(abs(pack(*blocks)-u.conj()@pack(A,B,C))))
    assert err<1e-11
    # Three distinct projectors in one block give the polarized determinant.
    return dict(group=len(H),error=float(err),zero_triples=12,nonzero_triples=72)


if __name__=='__main__':
    print(json.dumps(dict(E7=e7(),H27=hesse()),indent=2))
