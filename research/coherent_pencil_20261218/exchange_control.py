"""Finite checks for the chiral Hurwitz Hamiltonian and its affine sectors."""
from itertools import product
import numpy as np
import json

def moves(d):
    # Last odd-numbered difference is determined by alternating charge h=1.
    eye=np.eye(d+1,dtype=int)
    for i in range(d+1):
        r=eye.copy()
        v=eye[i] if i<d else eye[d]-eye[:d:2].sum(0)
        if i>0:r[i-1]-=v
        if i+1<d:r[i+1]+=v
        yield r%3

def orbit(d):
    g=list(moves(d))
    e=np.eye(d,dtype=int)
    P=(np.eye(d,k=-1,dtype=int)-np.eye(d,k=1,dtype=int))%3
    # The first d directions are P e_i. The last is P(sum odd e_i).
    assert all(np.array_equal(a[:d,:d]@P@a[:d,:d].T%3,P) for a in g)
    assert all(not a[:d,d].any() for a in g[:-1]) and g[-1][d-1,d]==2
    assert np.array_equal(P@(e[::2].sum(0))%3,e[-1])
    # g_last differs from the transvection along e_last by a translation.
    assert np.array_equal(g[-1][:d,:d],(e+np.outer(e[-1],e[::2].sum(0)))%3)
    tag=3**np.arange(d)
    seen=np.zeros(3**d,bool)
    front=np.array([1])
    seen[front]=True
    while len(front):
        v=front[:,None]//tag%3
        batch=[]
        for a in g[:-1]:
            ids=(v@a[:d,:d].T%3)@tag
            new=ids[~seen[ids]]
            seen[new]=True
            batch.append(new)
        front=np.concatenate(batch)
    assert int(seen.sum())==3**d-1
    return [d+2,int(seen.sum()),(3**d-1)**2]

def four():
    # labels indexed 3*x+y
    u=np.array(list(product(range(3),repeat=2)))
    I=np.eye(9,dtype=int)
    A,B,C=[I[:,((u@g[:2,:2].T+g[:2,2])%3)@[3,1]] for g in moves(2)]
    w=np.exp(2j*np.pi/3)
    enc=np.stack([w**u[:,0]*(u[:,1]==y)/np.sqrt(3) for y in range(3)],axis=1)
    X=np.roll(np.eye(3),1,axis=0)
    Z=np.diag(w**np.arange(3))
    assert np.allclose(A@C.T@enc,enc@X)
    assert np.allclose(B@enc,enc@Z)
    H=[2*I-(1+1j)*g-(1-1j)*g.T for g in (A,B,C)]
    for h in H:
        assert np.allclose(h@h@h-6*h@h+6*h,0)
    assert np.allclose(H[1]@enc,enc@np.diag([0,3+np.sqrt(3),3-np.sqrt(3)]))
    # Rank lower bound by reduction of Gaussian integers mod 101, i -> 10.
    p=101
    todo=[2*I-11*g+9*g.T for g in (A,B,C)]
    basis={}
    for h in todo:
        z=h.ravel()%p
        for j,b in basis.items():
            if z[j]:z=(z-z[j]*b)%p
        if not z.any():continue
        i=np.flatnonzero(z)[0]
        basis[i]=z*pow(int(z[i]),-1,p)%p
        m=z.reshape(9,9)
        todo.extend([(m@a-a@m)%p for a in todo[:3]])
    assert len(basis)==64
    # Non-Clifford witness. A diagonal Clifford has adjacent phase ratios
    # differing only by cube roots of unity.
    phase=np.exp(-1j*np.pi/9*np.array([0,3+np.sqrt(3),3-np.sqrt(3)]))
    ratio=np.roll(phase,-1)/phase
    assert not np.allclose(ratio**3,ratio[0]**3)
    return dict(lie=len(basis),phase_witness=float(np.max(abs(ratio**3-ratio[0]**3))))

if __name__=='__main__':
    print(json.dumps(dict(four=four(),orbits=[orbit(i) for i in range(2,13,2)])))
