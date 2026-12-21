"""Harmonic cycle-coordinate embedding and a coin made of two opposite braid phases."""
from itertools import permutations,product
import numpy as np,json
import sympy as sp
from collections import Counter

def steps():
    V=np.array([p for p in product((-1,1),repeat=3) if np.prod(p)==1])
    L=np.zeros((4,4,3),int)
    for p in permutations(range(4)):
        if sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2==0:
            i,j,k,l=p
            L[l,k]=(V[j]-V[i])//2
    return L

def matrices(q,L):
    E=list(permutations(range(4),2))
    A=np.zeros((12,4))
    S=np.zeros((12,12),complex)
    for a,(i,j) in enumerate(E):
        A[a,i]=1/np.sqrt(3)
        S[E.index((j,i)),a]=np.exp(1j*q@L[i,j])
    P=A@A.T
    w=np.exp(2j*np.pi/3)
    C=np.eye(12)+(w-1)*P
    U=S@C.conj().T@S@C
    D=A.T@S@A
    assert np.allclose(U@U.conj().T,np.eye(12))
    assert np.allclose(A.T@(2*np.eye(12)-U-U.conj().T)@A,3*(np.eye(4)-D@D))
    return D,U,S@C

def main():
    L=steps()
    assert (L==-L.transpose(1,0,2)).all() and not L.sum(1).any()
    F=L.reshape(-1,3)
    assert np.array_equal(F.T@F,8*np.eye(3))
    loops=np.array([L[0,i]+L[i,j]+L[j,0] for i,j in [(1,2),(2,3),(3,1)]])
    assert abs(round(np.linalg.det(loops)))==32
    # Non-backtracking first return to the same vertex in the abelian cover.
    paths=[(-1,0,np.zeros(3,int))]
    for n in range(1,11):
        paths=[(i,j,x+L[i,j]) for a,i,x in paths for j in range(4) if j not in (a,i)]
        closed=sum(j==0 and not x.any() for i,j,x in paths)
        if closed:break
    assert n==10
    # Characteristic polynomial following from the four vertex determinant.
    t=sp.Symbol("t")
    r=sp.Matrix([[int(i!=j) for j in range(4)] for i in range(4)])
    weights=[1,2,3,4]
    cov=sum((w*(a.T@a) for w,a in zip(weights,L)),np.zeros((3,3),int))/30
    tests=[]
    for q in np.random.default_rng(32).uniform(-np.pi,np.pi,(40,3)):
        D,U,Z=matrices(q,L)
        det=30-24*np.prod(np.cos(2*q))-2*sum(np.cos(4*q))
        assert abs(np.linalg.det(3*(np.eye(4)-D))-det)<1e-10
        vals=np.linalg.eigvalsh(D)
        expected=[1]*4
        for x in vals:
            a=np.arccos((3*x*x-1)/2)
            expected.extend([np.exp(1j*a),np.exp(-1j*a)])
        assert np.allclose(np.poly(U),np.poly(expected))
    for s in [.1,.01,.001]:
        D,U,Z=matrices(np.array([s,0.,0.]),L)
        x=max(np.linalg.eigvalsh(D))
        theta=np.arccos((3*x*x-1)/2)
        w=np.exp(2j*np.pi/3)
        e=min(np.roots([1,-(w-1)*x,-w]),key=lambda z:abs(z-w))
        tests.append([s,float(theta/s),float(abs(np.angle(e/w))/s**2)])
    print(json.dumps(dict(directions=L.tolist(),loop_basis=loops.tolist(),girth=n,
        directed_returns=closed,cell_volume=32,opposite_speed_single_curvature=tests,
        vertex_spectrum=str(r.charpoly(t).as_expr().factor()),unequal_vertex_covariance=cov.tolist())))
if __name__=='__main__':main()
