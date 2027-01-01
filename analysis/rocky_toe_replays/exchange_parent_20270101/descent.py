"""Normalized Klein matrices reduced at 3 and linked to the E6 turn census."""
import numpy as np
from itertools import product
from turns import data

def mod(A):
    return (A.real.astype(int)%3)+1j*(A.imag.astype(int)%3)

def orthogonal(G):
    vec=np.array(list(product(range(3),repeat=5)))
    out=[]
    for _ in range(5):
        w=next((v for v in vec if v@G@v%3==1 and all(v@G@x%3==0 for x in out)),None)
        assert w is not None
        out.append(w)
    T=np.array(out)
    assert np.array_equal(T@G@T.T%3,np.eye(5))
    return T

def test():
    I=np.eye(2,dtype=int)
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    Y=np.array([[0,-1j],[1j,0]])
    G=np.array([np.kron(X,I),-np.kron(Z,Z),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)])
    A=np.diag([1,-1,1,-1])[:,::-1]
    assert np.all(A@G.conj()@A.T==G)
    # descent under (1+i)A Frobenius, whose square is +1 in characteristic 3
    a=np.array([1,1j,0,0])
    b=np.array([0,0,1,1j])
    C=np.array([a,b,(1+1j)*b.conj(),-(1+1j)*a.conj()])
    assert not mod((1+1j)*A@C.conj()-C).any()
    P=mod(C.T@A@C)
    J=np.block([[0*I,I],[-I,0*I]])
    F=mod(a[0]*P)
    J=F.real.astype(int)
    assert not mod(F-F[0,1]*J).any() and round(np.linalg.det(J))%3!=0
    # Recover the descended columns by their top two Gaussian entries.
    H=G@C
    D=np.stack([H[:,0].real,H[:,0].imag,H[:,1].real,H[:,1].imag],axis=1).astype(int)%3
    assert not mod(C@D-H).any()
    assert not ((J@D-D.transpose(0,2,1)@J)%3).any()
    Cart=2*np.eye(6,dtype=int)
    for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:
        Cart[i,j]=Cart[j,i]=-1
    T=orthogonal(Cart[1:,1:])
    R,W,V,fix,_=data()
    rad=np.array([1,2,0,1,2,0])
    assert not (Cart@rad%3).any()
    X0=(V-V[:,0,None]*rad)[:,1:]@Cart[1:,1:]@T.T%3
    norms=(X0*X0).sum(1)%3
    assert np.array_equal(norms,((V@Cart)*V).sum(1)%3)
    assert np.array_equal(fix,np.where(norms==1,30,np.where(norms==2,36,np.where(X0.any(1),24,78))))
    reps=np.unique(X0[fix==24],axis=0)
    pts=np.array([v for v in product(range(3),repeat=4) if v<tuple(-a%3 for a in v)])
    lines={}
    for x in reps:
        y=np.einsum('i,ijk->jk',x,D)%3
        assert not (y@y%3).any()
        ids=tuple(np.flatnonzero(~(pts@y.T%3).any(axis=1)))
        assert len(ids)==4
        B=pts[list(ids)]
        assert not (B@J@B.T%3).any()
        lines.setdefault(ids,[]).append(x)
    assert len(lines)==40 and all(len(v)==2 for v in lines.values())
    L=np.array([pts[list(k)[:2]] for k in lines])
    vec=np.array([v[0] for v in lines.values()])
    pair=L[:,None]@J@L.transpose(0,2,1)[None,:]
    det=(pair[:,:,0,0]*pair[:,:,1,1]-pair[:,:,0,1]*pair[:,:,1,0])%3
    signed=(-vec@vec.T)%3
    assert np.array_equal(det==0,signed==0)
    ratio=(det*signed)%3
    switch=np.zeros(40,int)
    switch[0]=1
    for _ in range(3):
        for i,j in zip(*np.nonzero(ratio)):
            if switch[i]: switch[j]=switch[i]*ratio[i,j]%3
    assert np.array_equal(det*switch[:,None]*switch[None,:]%3,signed)
    generators=[]
    for i in range(6):
        e=np.eye(6,dtype=int)[i]
        r=(e-e[0]*rad)[1:]@Cart[1:,1:]@T.T%3
        lift=np.einsum('i,ijk->jk',r,D)%3
        assert np.array_equal(lift@lift%3,2*np.eye(4,dtype=int))
        assert not ((lift.T@J@lift+J)%3).any()
        # All turn images, not just a count of lines.
        reflected=(V-(V@Cart[:,i,None])*e)%3
        ids=reflected@3**np.arange(5,-1,-1)
        assert np.array_equal(X0[ids],(X0-(X0@r[:,None])*r)%3)
        spin=np.einsum('ki,ijl->kjl',X0,D)
        assert not ((lift@spin@lift+2*spin[ids])%3).any()
        generators.append(lift)
    # Enumerate projectively, while tracking the multiplier from word parity.
    table={np.eye(4,dtype=np.int8).tobytes():1}
    pending=[np.eye(4,dtype=np.int8)]
    steps=np.array(generators,dtype=np.int8)
    while pending:
        g=pending.pop()
        phase=-table[g.tobytes()]
        for u in steps@g%3:
            key=min(u.tobytes(),((-u)%3).tobytes())
            if key not in table:
                table[key]=phase
                pending.append(np.frombuffer(key,dtype=np.int8).reshape(4,4))
            else:
                assert table[key]==phase
    assert len(table)==51840 and sum(table.values())==0
    from pathlib import Path
    import json
    src=Path(__file__).resolve().parents[1]/'genus_six_constraint_20270101/klein/results.json'
    if src.exists():
        raw=json.loads(src.read_text(encoding='utf-8-sig'))['map_matrix']
        prior=np.array([[complex(x.replace('I','j')) for x in row] for row in raw])
        tri=np.triu_indices(4,1)
        assert np.array_equal(prior,np.stack([(g@A)[tri] for g in [np.eye(4),*G]],axis=1))
    return dict(projective_order=len(table),lifts=steps.tolist(),frame=T.tolist(),J=J.tolist(),lines=len(lines),switch=switch.tolist())
if __name__=='__main__':
    print(test())
