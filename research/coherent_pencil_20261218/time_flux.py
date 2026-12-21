"""An explicit cyclic clock subspace with the magnetic Weyl conventions of Passes 13037-38."""
from intrinsic_schedule import step,cycles
import numpy as np,json
from collections import Counter
power=np.linalg.matrix_power
def main():
    z=np.exp(1j*np.pi/12)
    t=np.arange(12)
    X=np.roll(np.eye(12),1,axis=0)
    Z=np.diag(z**(2*t))
    U=z**(2*np.outer(t,t)+t[None,:]**2)/np.sqrt(12)
    J=np.eye(12)[:,(-t)%12]
    assert np.allclose(U@X@U.conj().T,z**-1*X.T@Z)
    assert np.allclose(U@Z@U.conj().T,X.T)
    A=-power(X,6)
    B=-power(Z,6)
    K=A+B+A@B
    P=(K+np.eye(12))/4
    V=np.eye(12)[np.arange(72)%12]/np.sqrt(6)
    F=np.roll(np.eye(72),1,axis=0)
    assert np.allclose(F@V,V@X)
    hist=Counter()
    for C in cycles():
        labels=[tuple(map(int,x)) for x in C]
        qs=[step(x)[0][2]*sum(x)%3 for x in labels]
        assert all(step(x)[1]==y for x,y in zip(labels,labels[1:]+labels[:1]))
        q=np.roll(qs,-qs.index(0))
        assert np.allclose((z**(8*q))[:,None]*V,V@power(Z,4))
        count=np.bincount([step(x)[0][0] for x in labels],minlength=12)
        hist[tuple(map(int,count))]+=1
    D=sum(power(U,j)@power(X,3)@power(U,j).conj().T for j in range(3))
    odd=(D-D.conj().T)/(2j)
    even=(D+D.conj().T)/2
    for g in [U,power(X,4),power(Z,4)]:
        assert np.allclose(odd@g,g@odd)
    assert np.allclose(odd@J,-J@odd)
    assert np.allclose((np.eye(12)-P)@even@P,0)
    Y=odd@P
    r=np.trace(Y.conj().T@Y).real/3
    assert r>1e-8 and np.allclose(Y.conj().T@Y,r*P)
    T=Y/np.sqrt(r)
    assert np.allclose(K@T,-T)
    # Rephase by each of the four q-compatible origins within one quotient.
    choices=[power(X,k)@P@power(X,k).T for k in (0,3,6,9)]
    print(json.dumps(dict(rank=int(np.linalg.matrix_rank(P)),odd_squared_gain=float(r),
        intertwining_error=float(np.max(abs(T@U-U@T))),
        rephased_projector_overlaps=[round(float(np.trace(P@a).real)) for a in choices],
        site_counts={str(k):v for k,v in hist.items()})))
if __name__=='__main__':main()
