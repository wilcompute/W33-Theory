"""Clifford spherical pointers: exchange leakage and finite-copy midpoint obstruction.
Run OPENBLAS_NUM_THREADS=1 python midpoint.py.
"""
import json
import numpy as np
from numpy.linalg import eigvalsh,norm
import sympy as sy
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.])
I2=np.eye(2);I=np.eye(4)
G=np.array([np.kron(X,I2),np.kron(Y,I2),np.kron(Z,X),np.kron(Z,Y)])
rng=np.random.default_rng(13153)
def state(n):return (I+np.einsum('i,ijk->jk',n,G))/4
def unit(n):return n/norm(n)
def ptrace(M):return np.trace(M.reshape(4,4,4,4),axis1=1,axis2=3)
def getv(r):return np.array([np.trace(r@a).real for a in G])
S=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
def fidelity_ptr(r,u):
    P=2*state(u);e=eigvalsh(P@r@P/2)
    return np.sum(np.sqrt(np.maximum(e,0)))**2
def exact_tests():
    mx=0;pur=0;eig=0;ferr=0;merge=0;symerr=0;rejecterr=0
    examples=[]
    for k in range(128):
        n=unit(rng.normal(size=4));m=unit(rng.normal(size=4));d=n@m
        r,s=state(n),state(m);u=unit(n+m)
        assert abs(np.trace(r@(2*s)).real-(1+d)/2)<1e-12
        for t in [.01,.25,.5,.75,.99]:
            c=np.sqrt(1-t);b=np.sqrt(t)
            U=c*np.eye(16)+1j*b*S
            a=ptrace(U@np.kron(r,s)@U.conj().T)
            ref=(1-t)*r+t*s+1j*b*c*(s@r-r@s)
            mx=max(mx,float(np.max(abs(a-ref))))
            v=(1-t)*n+t*m
            purity=np.trace(a@a).real
            length2=1-2*t*(1-t)*(1-d)+t*(1-t)*(1-d*d)/4
            pur=max(pur,abs(purity-(1+length2)/4))
            e=np.sort(np.repeat([(1-np.sqrt(length2))/4,(1+np.sqrt(length2))/4],2))
            eig=max(eig,float(np.max(abs(eigvalsh(a)-e))))
            assert length2<1 and min(e)>0
            # geodesic midpoint support is optimally accessed by equal random keep/swap.
            assert norm(getv(a)-v)<1e-12
        a=(r+s)/2;bound=(1+np.sqrt((1+d)/2))/2
        # tiny negative numerical zero eigenvalues clipped; fidelity squared.
        ferr=max(ferr,abs(fidelity_ptr(a,u)-bound))
        merge=max(merge,abs(np.trace(2*state(u)@a).real-bound))
        P=(np.eye(16)+S)/2
        z=P@np.kron(r,s)@P
        prob=np.trace(z).real
        sr=ptrace(z)/prob
        sr_ref=(I+3*np.einsum('i,ijk->jk',n+m,G)/(5+d))/4
        symerr=max(symerr,float(np.max(abs(sr-sr_ref))),abs(prob-(5+d)/8))
        # symmetric block projection never restores the exact unit midpoint except coincide.
        assert norm(getv(sr))<1
        # chord acceptance on mixed outputs still measures a vector inner product but not pure arc.
        newp=1-np.trace(2*s@a).real
        rejecterr=max(rejecterr,abs(newp-(1-d)/4))
        if k<4:examples.append(dict(dot=float(d),best_one_copy_midpoint_fidelity=float(bound),sym_projection_probability=float(prob),sym_projection_radius=float(norm(getv(sr)))))
    assert max(mx,pur,eig,merge,symerr,rejecterr)<1e-12 and ferr<2e-7
    # Laurent-square check: expectation of exact midpoint along a great circle is sqrt((z+1)^2/(4z)).
    # Rational squares have even valuation at z=0. The target has valuation -1.
    z=sy.symbols('z');r=(z+1)**2/(4*z)
    num,den=sy.fraction(sy.cancel(r))
    assert num.subs(z,0)!=0 and sy.degree(den,z)==1
    return dict(cases=640,marginal_residual=mx,purity_residual=pur,spectrum_residual=eig,midpoint_bound_residual=merge,fidelity_residual=ferr,symmetrization_residual=symerr,chord_residual=rejecterr,laurent_valuation=-1,examples=examples)
def samples():
    # Geometry tomography is an escape provided copies and a classical controller are counted.
    out=[]
    n=np.array([1.,0,0,0])
    for delta in [1.2,.6,.3,.15]: # distance from antipode
        m=np.array([-np.cos(delta),np.sin(delta),0,0]);s=n+m;slen=norm(s);u=s/slen
        for k in [128,512,2048,8192]:
            r=2*rng.binomial(k,(1+n)/2,size=(1024,4))/k-1
            v=2*rng.binomial(k,(1+m)/2,size=(1024,4))/k-1
            a=r+v;ar=norm(a,axis=1)
            good=ar>0
            D=np.zeros(len(a));D[good]=norm(a[good]/ar[good,None]-u,axis=1)
            D[~good]=2
            # no false acceptance even near antipode: report failures as max error
            out.append(dict(angular_distance_to_antipode=delta,sum_norm=slen,copies_each=4*k,mean_direction_error=float(D.mean()),rms_direction_error=float(np.sqrt(np.mean(D*D))),failure_fraction=float(np.mean(~good)),local_qfi_lower_bound_copies=1/slen**2))
    return out
if __name__=='__main__':print(json.dumps(dict(analytic=exact_tests(),tomographic_escape=samples()),indent=2))
