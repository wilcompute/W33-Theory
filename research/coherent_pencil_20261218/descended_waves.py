"""Independent wavefunction test of the degree-12 to degree-3 pullback in all four sectors."""
from pin_triplet import modes
from level_twelve import X,Z
import numpy as np,json,itertools
def run():
    q=np.arange(72)/72
    x,y=np.meshgrid(q,q,indexing='ij');x=x.ravel();y=y.ravel()
    P=np.array([modes(a,b) for a,b in zip(x,y)])
    R=np.eye(12)[:,[(9*a+4*b)%12 for a,b in itertools.product(range(4),range(3))]]
    out=[]
    for r,s in itertools.product(range(2),repeat=2):
        b=(np.eye(4)[r]+(-1)**s*np.eye(4)[r+2])/np.sqrt(2)
        # parity reversal on the three-factor
        D=R@np.kron(b[:,None],np.eye(3)[:,[0,2,1]])
        A=P@D
        tested=leak=err=0
        for i,j in itertools.product(range(-8,9),repeat=2):
            z=np.exp(2j*np.pi*(i*x+j*y))
            actual=A.conj().T@(z[:,None]*A)/len(z)
            if i%2 or j%2:
                leak=max(leak,float(abs(actual).max()));continue
            a=i//2;c=j//2
            W=np.exp(-np.pi*(a*a+c*c)/6+1j*np.pi*a*c/3)*np.linalg.matrix_power(Z(3),-c)@np.linalg.matrix_power(X(3),a)
            err=max(err,float(abs(actual-(-1)**(a*s+c*r)*W).max()))
            tested+=1
        assert max(err,leak)<1e-12
        # Determine the plane cubic by taking the null vector of cubic evaluation.
        exps=[u for u in itertools.product(range(4),repeat=3) if sum(u)==3]
        V=np.column_stack([np.prod(A**u,axis=1) for u in exps])
        _,d,Y=np.linalg.svd(V,full_matrices=False)
        assert d[-2]>1 and d[-1]<1e-10
        coeff=Y[-1].conj()/Y[-1,exps.index((3,0,0))].conj()
        out.append(dict(r=r,s=s,even_modes=tested,odd_modes=289-tested,max_error=err,leak=leak,
            cubic={str(k):[round(v.real,9),round(v.imag,9)] for k,v in zip(exps,coeff) if abs(v)>1.e-8}))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
