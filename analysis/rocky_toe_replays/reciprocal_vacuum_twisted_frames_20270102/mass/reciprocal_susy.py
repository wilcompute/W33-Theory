"""Ordinary electric link dynamics destroys exact instantaneous SUSY vacuum.
Exact matter Gaussian + filled Slater overlaps; projection lower bound and
gauge-invariant variational upper bounds for true joint infinite oscillator model.
No full reciprocal eigenvalue diagonalization or gauge-supercharge supplied.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh
HERE=Path(__file__).resolve().parent

def real(A):
    return np.block([[A.real,-A.imag],[A.imag,A.real]])
def model(t):
    T=t*np.eye(2);D=np.eye(2);Z=np.zeros((2,2));A=t*np.array([[0.,1.],[1.,0.]])
    return real(np.block([[Z,T,Z],[T,Z,D],[Z,D,A]]))

def overlap(Ki,Kj,Vi,Vj):
    n=len(Ki)
    cov=np.linalg.inv(Ki+Kj)
    log=(n/2)*np.log(2)+.25*(np.linalg.slogdet(Ki)[1]+np.linalg.slogdet(Kj)[1])-.5*np.linalg.slogdet(Ki+Kj)[1]
    b=np.exp(log); O=Vi.T@Vj; f=np.linalg.det(O)
    return b*f,cov,O,b,f

def evaluate(t,electric):
    H0=model(t);w,U=eigh(H0);V0=U[:,w<0];K0=(U*abs(w))@U.T
    gap=float(min(abs(w))); R=[]
    for l in (0,1,2):
        phase=np.exp(2j*np.pi*l/3); r=real(np.diag([phase,1]*3));R.append(r)
    H=[r@H0@r.T for r in R];K=[r@K0@r.T for r in R];V=[r@V0 for r in R]
    Gram=np.empty((3,3));matter=np.empty((3,3)); bos=np.empty((3,3));ferm=np.empty((3,3))
    for i in range(3):
      for j in range(3):
        g,X,O,b,f=overlap(K[i],K[j],V[i],V[j]);Gram[i,j]=g;bos[i,j]=b;ferm[i,j]=f
        # Transition matrix element of H_matter on phi_i F_i, phi_j F_j.
        # H0 is arbitrary here; by gauge invariance product matter state has
        # same expectation in each link configuration.
        P=K[j]@X@K[i]
        fb=.5*np.trace(P+(H0@H0)@X)
        ff=np.trace(H0@V[j]@np.linalg.solve(O,V[i].T))-.5*np.trace(H0)
        matter[i,j]=g*(fb+ff)
    assert max(abs(np.diag(Gram)-1))<1e-9
    assert abs(matter[0,0])<1e-9
    assert np.max(abs(matter-matter.T))<1e-9
    assert np.max(abs(Gram-np.roll(np.roll(Gram,1,axis=0),1,axis=1)))<1e-9
    r2=float(eigh(Gram,eigvals_only=True)[-1]/3)
    assert r2<1-1e-6
    # Stable quadratic root of two-projector comparison, avoids cancellation as t->0.
    lower=2*gap*electric*(1-r2)/(gap+electric+np.sqrt((gap-electric)**2+4*gap*electric*r2))
    # state sum_A |A> Ω_A /sqrt(3), gauge invariant and zero matter cost
    upper1=electric*(1-float(sum(Gram.ravel())/9))
    # product |+>⊗ normalized sum_A Ω_A, invariant under gauge since global
    # rotation leaves vacuum and local rotation permutes the triplet.
    upper2=float(sum(matter.ravel())/sum(Gram.ravel()))
    assert lower<=upper1+1e-9 and lower<=upper2+1e-9 and upper2>0
    return dict(t=t,electric=electric,dimer_gap=gap,Gram=Gram.tolist(),boson_overlap=bos[0,1],
         fermion_overlap=ferm[0,1],r_squared=r2,lower_bound=lower,
         lower_relative_to_gap=lower/gap,upper_dressed=upper1,upper_zero_electric=upper2,
         best_upper=min(upper1,upper2),upper_zero_electric_scaled_t2=upper2/t**2)

def main():
    rows=[evaluate(t,e)for t in (.2,.1,.05,.02) for e in (.05,.2,1.)]
    (HERE/'reciprocal_susy.json').write_text(json.dumps(dict(cases=rows,scope="A single dynamical Z3 link, two target sites, two conjugate dimer copies and real oscillator partners. Exact lower/variational upper bounds; no exact reciprocal many-body diagonalization or continuum result."),indent=2)+'\n')
    for r in rows:
        if r["electric"]==.2:print(r["t"],r["r_squared"],r["lower_bound"],r["best_upper"],r["lower_relative_to_gap"],r["upper_zero_electric_scaled_t2"])
if __name__=='__main__':main()
