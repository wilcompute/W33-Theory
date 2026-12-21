"""Glide-averaged projected Fourier profiles in an ideal rectangular Landau level.
Gaussian form factors are stripped. All spans allow independent harmonic coefficients.
"""
from itertools import product
import json,numpy as np
from numpy.linalg import matrix_power as pw

z=np.exp(1j*np.pi/12)
j=np.arange(12)
X=np.roll(np.eye(12),1,axis=0)
Z=np.diag(z**(2*j))
P=(np.eye(12)-pw(X,6))@(np.eye(12)-pw(Z,6))/4
U=z**(2*np.outer(j,j)+j[None,:]**2)/np.sqrt(12)
J=np.eye(12)[:,(-j)%12]
Q=pw(Z,6)@pw(X,6)@J

def D(p,q):
    return z**(p*q)*pw(X,q)@pw(Z,p)

def harmonic(p,q,transfer):
    # input and output in the +n_t representation. B sends (p,q) to (p,-q).
    if transfer:
        return (D(p,q)+(-1)**p*D(p,-q))@Q/2
    return (D(p,q)+(-1)**q*D(-p,q)+(-1)**p*D(p,-q)+(-1)**(p+q)*D(-p,-q))/4

def span(step,flip):
    # Frequencies modulo 12 (a wrap changes the overall sign at most).
    mats=[]
    labels=[]
    for p,q,h in product(range(-5 if step==1 else -3,7,step),range(-5 if step==1 else -3,7,step),range(1+flip)):
        M=harmonic(p,q,h)
        for name,G in [('cos',(M+M.conj().T)/2),('sin',(M-M.conj().T)/(2j))]:
            mats.append((G@P).ravel())
            labels.append([p,q,2*h,name])
    return np.stack(mats,axis=1),labels

def main():
    L=sum(pw(U,k)@pw(X,3)@pw(U,-k) for k in range(3))
    assert np.allclose(L,D(0,3)+D(3,-3)+D(-3,0))
    Y=(L-L.conj().T)@P/(2j*np.sqrt(3))
    assert np.allclose(Y.conj().T@Y,P) and np.allclose(P@Y,0)
    out=[]
    for step,flip in product((3,1),(0,1)):
        M,labels=span(step,flip)
        y=Y.ravel()
        H=np.vstack((M.real,M.imag))
        target=np.array([np.r_[y.real,y.imag],np.r_[-y.imag,y.real]]).T
        R=target-H@np.linalg.lstsq(H,target,rcond=1e-9)[0]
        low,high=np.linalg.eigvalsh(R.T@R)
        coeff=np.linalg.lstsq(M,y,rcond=1e-9)[0]
        err=np.linalg.norm(y-M@coeff)**2
        assert low>0.37 and ((err<1e-12)==(step==1 and flip==1))
        out.append(dict(period_step=step,allow_u_transfer=bool(flip),
            real_rank=int(np.linalg.matrix_rank(H,tol=1e-8)),
            min_real_sq_error_over_phase=low,complex_sq_error=err))
    # Last case is a formal complex solution only. Report every nonzero amplitude.
    witness=[[labels[i],float(a.real),float(a.imag)] for i,a in enumerate(coeff) if abs(a)>1e-10]
    assert np.allclose(sum(complex(a,b)*M[:,labels.index(k)] for k,a,b in witness),y)
    print(json.dumps(dict(target_squared_norm=3,results=out,projected_coefficients=witness)))
if __name__=='__main__':main()
