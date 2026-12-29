"""Exact clean revival obstruction for a tripod and constructive pair of two-level buses."""
import numpy as np, scipy.linalg as la, json
from fractions import Fraction as F
from itertools import product
def main():
    # Dimensionless trace obstruction: phi/(2*pi) residues.
    cases=[]
    for a,b in product((F(0),F(1,3),F(2,3)),repeat=2):
        desired=(a+b)%1
        # From individual active cyclic 2x2: -Delta_i T/(2pi)=2phi_i/(2pi).
        # Full 3x3 cyclic trace says 3 phi12 = 2(phi1+phi2) mod 1.
        permitted=(3*desired-2*(a+b))%1==0
        assert permitted==(desired==0)
        cases.append(dict(a=str(a),b=str(b),additive_trace_compatible=permitted))
    # Two independent buses with same g, Delta each, exactly implement additive projector phases.
    g=1.; D=g/np.sqrt(2); T=2*np.pi/np.sqrt(D*D+4*g*g)
    w=np.exp(2j*np.pi/3)
    residual=0.
    for p,q in product(range(2),repeat=2):
        H1=np.array([[0,g*p],[g*p,D]])
        H2=np.array([[0,g*q],[g*q,D]])
        H=np.kron(H1,np.eye(2))+np.kron(np.eye(2),H2)
        y=la.expm(-1j*T*H)[:,0]
        target=np.array([w**(p+q),0,0,0])
        residual=max(residual,np.linalg.norm(y-target))
    assert residual<1e-12
    print(json.dumps(dict(trace_cases=cases,g=g,detuning=D,dwell=T,max_pair_return_error=residual),indent=2))
if __name__=='__main__':main()
