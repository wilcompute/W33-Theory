"""Gaussian shape repair for quadratic constraint flow; cubic shape leakage."""
import json
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.linalg import expm
from math import factorial
from fractions import Fraction

def main():
    rng=np.random.default_rng(101); n=6
    J=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
    Hinv=np.eye(n); Hinv[:3,:3]-=.5 # orthonormal symmetric tensor coordinates, trace mode negative
    assert sum(np.linalg.eigvalsh(Hinv)<0)==1
    residual=0.; fidelity_error=0.
    for _ in range(150):
        F=rng.normal(size=(n,n)); C=F@F.T+np.eye(n)
        V=np.block([[C/2,np.zeros((n,n))],[np.zeros((n,n)),np.linalg.inv(C)/2]])
        t=rng.uniform(-2,2)
        S=np.block([[np.eye(n),t*Hinv],[np.zeros((n,n)),np.eye(n)]])
        U=S@V@S.T
        residual=max(residual,np.max(abs(S@J@S.T-J)),np.max(abs(U@J@U-J/4)))
        d=rng.normal(size=2*n)
        f0=np.exp(-d@np.linalg.solve(V,d)/4)
        d1=S@d
        f1=np.exp(-d1@np.linalg.solve(U,d1)/4)
        fidelity_error=max(fidelity_error,abs(f0-f1))
    # Cubic multiplication e^-it x^3 acting on a standard-normal probability state.
    x,w=roots_hermitenorm(160); w=w/np.sqrt(2*np.pi)
    h=x**3-3*x
    assert abs(w@(h*h)-6)<1e-12
    assert max(abs(w@(h*x**j)) for j in range(3))<1e-12
    rows=[]
    for t in [.05,.02,.01,.005,.002,.001,.0002]:
        f=abs(w@np.exp(-1j*t*h))**2
        rows.append(dict(t=t,fidelity=float(f),infidelity_over_t2=float((1-f)/t**2)))
    assert abs(rows[-1]['infidelity_over_t2']-6)<.0001
    # Formal symmetric q p² (ADM-like lowest nonlinear kinetic) on vacuum.
    d=14; a=np.diag(np.sqrt(np.arange(1,d)),1); q=(a+a.T)/np.sqrt(2); p=1j*(a.T-a)/np.sqrt(2)
    hqp=(q@p@p+p@p@q)/2
    v=hqp[:,0]; assert abs(abs(v[3])**2-.75)<1e-12
    assert np.linalg.norm(v[4:])<1e-12
    # Leading Weyl commutator coefficient: [q³,p³]/i leading=9q²p²,
    # then alternating q³ and p³ raises total degree by one each step.
    degree_rows=[]; a,b=3,0; c=1
    for j in range(1,16):
        # bracket with p³ when a>=b, q³ otherwise.
        if a>=b:
            c*=3*a; a,b=a-1,b+2
        else:
            c*=-3*b; a,b=a+2,b-1
        degree_rows.append(dict(step=j,q_degree=a,p_degree=b,total_degree=a+b,coefficient=c))
    assert [r['total_degree'] for r in degree_rows]==list(range(4,19))
    print(json.dumps(dict(quadratic_controls=150,max_symplectic_residual=residual,max_fidelity_error=fidelity_error,cubic_phase=rows,qp2_normal_leakage=float(abs(v[3])**2),weyl_leading_terms=degree_rows),indent=2))
if __name__=='__main__':main()
