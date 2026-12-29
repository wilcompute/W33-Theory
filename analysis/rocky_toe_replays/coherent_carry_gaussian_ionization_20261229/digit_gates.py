"""Native cyclic Weyls after exact logical digit splitting; carry gate and one-bus phase fault."""
import numpy as np,json
from itertools import product
def test(n):
    m=n//3; z=np.exp(2j*np.pi/n);omega=np.exp(2j*np.pi/3);E=np.zeros((n,n),complex)
    for j,h,B in product(range(m),range(3),range(3)):
        x=j+m*B;E[x,3*j+h]=z**(-h*x)/np.sqrt(3)
    X=np.roll(np.eye(n),1,axis=0);Z=np.diag(z**np.arange(n))
    x=np.zeros((n,n),complex); zz=np.zeros_like(x)
    for j,h in product(range(m),range(3)):
        x[3*((j+1)%m)+h,3*j+h]=z**h
        zz[3*j+(h-1)%3,3*j+h]=(z**(3*j) if h==0 else 1)
    err=max(np.max(abs(E.conj().T@X@E-x)),np.max(abs(E.conj().T@Z@E-zz)))
    # One native Z_n creates a lower/upper entangled state from uniform product input.
    out=(zz@np.ones(n)/np.sqrt(n)).reshape(m,3)
    sq=np.linalg.svd(out,compute_uv=False)**2
    # One coherent bus copies h; phase fault Z at its most exposed point returns bus blank
    # while applying Z on the high logical qutrit.
    errbus=0
    for h in range(3):
        a=np.eye(3)[:,0];compute=np.roll(np.eye(3),h,axis=0)
        y=compute.T@np.diag(omega**np.arange(3))@compute@a
        errbus=max(errbus,np.linalg.norm(y-omega**h*a))
    assert err<1e-12 and errbus<1e-12 and np.max(abs(sq[:2]-[2/3,1/3]))<1e-12
    return dict(n=n,operator_error=float(err),squared_schmidt=list(sq),entropy_bits=float(-sum(x*np.log2(x) for x in sq if x>1e-15)),shared_bus_phase_fault_residual=float(errbus))
def clifford_hierarchy_check():
    # Diagonal cubic C(j,h)=omega^(j*(1-h^2)).
    f=lambda j,h:j*(1-h*h)%3
    differences=[]
    points=list(product(range(3),repeat=2))
    for a,b in points:
        vals=[(f((j+a)%3,(h+b)%3)-f(j,h))%3 for j,h in points]
        # Find unique total-degree <=2 phase polynomial, over F3.
        match=[]
        for c in product(range(3),repeat=6):
            if all((c[0]+c[1]*j+c[2]*h+c[3]*j*j+c[4]*j*h+c[5]*h*h)%3==v for (j,h),v in zip(points,vals)):match.append(c)
        assert len(match)==1
        differences.append(dict(shift=[a,b],quadratic=match[0]))
    all_quadratic=any(all((c[0]+c[1]*j+c[2]*h+c[3]*j*j+c[4]*j*h+c[5]*h*h)%3==f(j,h) for j,h in points) for c in product(range(3),repeat=6))
    assert not all_quadratic
    return dict(cubic_not_quadratic=True,all_nine_Pauli_shift_differences_quadratic=differences)
if __name__=='__main__':print(json.dumps(dict(tests=[test(n) for n in (9,27,81,243)],hierarchy=clifford_hierarchy_check()),indent=2))
