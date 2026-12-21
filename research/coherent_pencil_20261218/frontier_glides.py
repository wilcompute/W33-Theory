"""Neutral scalar covering-mode test of arXiv:2612.30255v1 (2.13)-(2.18).
No gauge, spin or orientifold intrinsic parity. This is not a particle spectrum.
"""
from itertools import product
import numpy as np,json

def sector(u,v,s,z):
    # n_z=2z even standing wave cos(4 pi z_coord z), P-even.
    def signs(m):return [-m,m] if m else [0]
    F=list(product((-3,3),signs(u),signs(v),signs(s)))
    dim=12*len(F)
    A,B,O=[np.zeros((dim,dim),int) for _ in range(3)]
    for i,(t,a,b,c) in enumerate(F):
        for j in range(12):
            h=i*12+j
            A[12*F.index((-t,-a,b,-c))+j,h]=1-2*((j+c)%2)
            B[12*F.index((-t,a,-b,-c))+(2*t-j)%12,h]=1
            O[h,h]=1-2*((t+a+b+c+z)%2)
    I=np.eye(dim,dtype=int)
    for g in (A,B,O):
        assert np.array_equal(g@g,I)
        for h in (A,B,O):assert np.array_equal(g@h,h@g)
    P=(I+A)@(I+B)@(I+O)/8
    X=np.roll(np.eye(12),1,axis=0)
    Z=np.diag(np.exp(2j*np.pi*np.arange(12)/12))
    X6=np.linalg.matrix_power(X,6)
    Z6=np.diag((-1)**np.arange(12))
    K=-X6-Z6+X6@Z6
    Kbig=np.kron(np.eye(len(F)),K)
    assert np.allclose(Kbig@P,P@Kbig)
    d=round(np.trace(P))
    a=round(np.trace((I+Kbig)@P)/4)
    result=dict(labels=[u,v,s,z],rank=d,K3=a,Kminus1=d-a)
    if u==1 and v==s==z==0:
        # The four distinct Fourier sign blocks form a free orbit.
        base=12*F.index((3,1,0,0))
        V=2*P[:,base:base+12]
        assert np.allclose(V.T@V,np.eye(12)) and np.allclose(Kbig@V,V@K)
        # Explicit equivariant extension by conjugation, no group averaging of the payload.
        def dress(T):
            S=np.zeros((dim,dim),complex)
            S[base:base+12,base:base+12]=T
            return sum(g@S@g.T for g in (I,A,B,A@B))
        Y,H=dress(X),dress(Z)
        assert np.allclose(H@Y,np.exp(2j*np.pi/12)*Y@H)
        for T in [X,Z]:
            D=dress(T)
            assert np.allclose(D@V,V@T)
            for g in (A,B,O):assert np.allclose(g@D,D@g)
        result['bare_shift_leakage_sq']=float(np.linalg.norm((I-P)@np.kron(np.eye(len(F)),X)@V)**2)
        result['dressed_shift_leakage_sq']=float(np.linalg.norm((I-P)@Y@V)**2)
    return result

def main():
    cases=[(0,0,0,0),(0,0,1,0),(0,0,0,1),(1,0,0,0),(0,1,0,0),(1,1,0,0)]
    out=[sector(*c) for c in cases]
    assert out[0]['rank']==0 and out[3]['rank']==12
    print(json.dumps(out))
if __name__=='__main__':main()
