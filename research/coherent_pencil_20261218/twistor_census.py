"""Exhaust signed slot relabelings modulo the same quaternionic triple."""
from segre_curve import frame,geometry
import numpy as np,json,itertools
from collections import Counter

def orbit():
    _,_,_,C,chi=geometry()
    ix=np.where(chi.diagonal()==1)[0]
    A,B=[(C[0]@C[j])[np.ix_(ix,ix)] for j in [1,2]]
    T=np.array([A,B,A@B],dtype=np.int8)
    E=np.eye(8,dtype=np.int8)
    gens=[E*np.array([-1]+[1]*7,dtype=np.int8)]
    for i in range(7):
        g=E.copy();g[[i,i+1]]=g[[i+1,i]];gens.append(g)
    seen=set();order=[E]
    def key(P):
        W=P@T@P.T
        return tuple(sorted(min(M.tobytes(),(-M).tobytes()) for M in W))
    seen.add(key(E))
    for P in order:
        for g in gens:
            Q=g@P;k=key(Q)
            if k not in seen:
                seen.add(k);order.append(Q)
    return np.array(order)

def run():
    V=frame()
    P=orbit()
    assert len(P)==3360
    assert 10321920%len(P)==0
    Z=V.conj().T@P@V
    # Coefficients of determinant via unit-circle interpolation. Round Gaussian
    # integers then verify independently at an off-grid point.
    roots=np.exp(2j*np.pi*np.arange(5)/5)
    def f(x,y):
        return np.linalg.det(Z[:,4:,:4]+y*Z[:,4:,4:]-x*(Z[:,:4,:4]+y*Z[:,:4,4:]))
    M=np.fft.fft2(np.array([[f(x,y) for y in roots] for x in roots]),axes=(0,1))/25
    assert np.max(abs(M-np.round(M)))<1e-7
    M=np.round(M).transpose(2,0,1)
    assert np.max(abs(np.einsum('a,nab,b->n',(1+1j)**np.arange(5),M,(-1j)**np.arange(5))-f(1+1j,-1j)))<1e-7
    hist=Counter()
    for m in M:
        if not m.any():hist['all']+=1;continue
        a,b,c,d,e=m.T
        r=np.convolve(c,c)+12*np.convolve(a,e)-3*np.convolve(b,d)
        if not r.any():hist['zero_discriminant']+=1;continue
        j=int(np.flatnonzero(r)[0])
        assert j%2==0
        q=np.zeros(5,complex)
        h=j//2;q[h]=1
        for i in range(h+1,5):
            q[i]=(r[i+h]/r[j]-np.convolve(q,q)[i+h])/2
        assert np.allclose(np.convolve(q,q)*r[j],r)
        a,b,c,d,e=q
        I=12*a*e-3*b*d+c*c
        J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
        delta=4*I**3-J*J
        if abs(delta)<1e-8:hist['singular']+=1
        else:
            from fractions import Fraction
            v=6912*I**3/delta
            rat=Fraction(float(v.real)).limit_denominator(1000)
            assert abs(v-float(rat))<1e-7
            hist[str(rat)]+=1
    return dict(orbit=len(P),stabilizer=10321920//len(P),census=dict(hist))
if __name__=='__main__':print(json.dumps(run(),indent=2))