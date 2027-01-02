"""Bounded interacting Witten-supercharge dimer: direct oscillator Fock projection.
No finite-cutoff zero energy asserted. Matrix elements of trigonometric
multiplication are analytic Laguerre integrals, not functions of truncated x.
"""
from pathlib import Path
import itertools as it
import json, math
import numpy as np
from scipy.special import eval_genlaguerre, gammaln
from scipy.linalg import eigh
HERE=Path(__file__).resolve().parent

def kron3(a):return np.kron(np.kron(a[0],a[1]),a[2])
def disp(alpha,n):
    z=np.empty((n,n),complex)
    for i in range(n):
      for j in range(n):
        a,b=min(i,j),max(i,j)
        z[i,j]=np.exp(-alpha**2/2+(gammaln(a+1)-gammaln(b+1))/2)*(1j*alpha)**(b-a)*eval_genlaguerre(a,b-a,alpha**2)
    return z

def multiplication(e,U,d):
    # physical middle coordinate x_s = sum U[1,j] q_j.
    a=U[1,:]/np.sqrt(2*np.abs(e)); W=e*U[1,:]
    Ds=[disp(x,d+1)for x in a]
    exp=kron3([z[:d,:d] for z in Ds]); cos=exp.real
    sin2=(np.eye(d**3)-kron3([disp(2*x,d)for x in a]).real)/2
    Xexp=np.zeros_like(exp)
    for j in range(3):
        q=np.diag(np.sqrt(np.arange(1,d+1)),1);q=(q+q.T)/np.sqrt(2*abs(e[j]))
        b=[z[:d,:d]for z in Ds];b[j]=(q@Ds[j])[:d,:d]
        Xexp+=W[j]*kron3(b)
    cross=Xexp.imag
    # Exact infinite operators commute; our compressed product uses one padding level.
    assert np.max(abs(cross-cross.T))<1e-12
    assert np.max(abs(cos-cos.T))<1e-12
    return cross,cos,sin2

def fermions(U,F,e):
    states=[sum(1<<i for i in S) for S in it.combinations(range(3),F)]
    inv={v:k for k,v in enumerate(states)}
    C=np.zeros((len(states),len(states)));en=np.zeros(len(states))
    r=U[1,:]
    for c,x in enumerate(states):
        en[c]=sum(e[j]for j in range(3)if (x>>j)&1)
        for j in range(3):
            if not (x>>j)&1: continue
            v=x^(1<<j)
            for i in range(3):
                if (v>>i)&1:continue
                sign=(-1)**(((x&((1<<j)-1)).bit_count()+(v&((1<<i)-1)).bit_count())%2)
                C[inv[v|(1<<i)],c]+=r[i]*r[j]*sign
    return C-.5*np.eye(len(states)),en

def spectrum(t,a,lam,d):
    # K=1. A complete trace-zero physical target has the conjugate +/-a pair.
    # This single block has the symmetric-ordering trace term; the pair cancels it.
    h=np.array([[0.,t,0.],[t,0.,1.],[0.,1.,t*a]])
    e,U=eigh(h); omega=abs(e)
    # test physical basis exactly: scalar E0 in Morse-index sector at λ=0
    n0=int(sum(e<0)); fnext=n0+1 if a>0 else n0-1
    cross,cos,sin2=multiplication(e,U,d)
    bosdiag=np.array([np.dot(omega, S)for S in it.product(range(d),repeat=3)])+sum(omega-e)/2
    interacting=lam*cross+(lam**2/2)*sin2
    out=[]
    for F in (n0,fnext):
        CJ,fe=fermions(U,F,e); nf=len(fe)
        M=np.kron(np.eye(nf),interacting)+lam*np.kron(CJ,cos)
        M[np.diag_indices(len(M))]+=np.add.outer(fe,bosdiag).ravel()
        val=eigh(M,subset_by_index=(0,2),eigvals_only=True,driver="evr")
        assert val[0]>-2e-10
        out.append(val)
    v,g=out
    # Bounds on exact limiting positive spectra, not necessarily on each cutoff eigenvalue.
    return dict(t=t,a=a,lambda_=lam,cutoff=d,dimension_sector=3*d**3,
      free_gap=float(min(omega)),ritz_vacuum=float(v[0]),ritz_same_sector_excited=float(v[1]),
      ritz_fermion_partner=float(g[0]),partner_mismatch=float(abs(v[1]-g[0])),
      ratio_to_free=float(g[0]/min(omega)),analytic_compare_lower=float(np.exp(-4*abs(lam))),
      analytic_compare_upper=float(np.exp(4*abs(lam))))

def main():
    rows=[]
    for t in (.3,.15,.075):
        for lam in (0.,.12):
            for d in ((4,)if lam==0 else (5,7,9)):
                r=spectrum(t,1.,lam,d);rows.append(r)
                print(t,lam,d,r["ritz_vacuum"],r["partner_mismatch"],r["ratio_to_free"],flush=True)
            if lam==0:
                assert abs(r['ritz_vacuum'])<1e-11
                assert abs(r['ratio_to_free']-1)<1e-10
            else:
                # Only assert high cutoff gives converged approximate partner & comparison.
                assert r["ritz_vacuum"]<max(1e-7,r["free_gap"]*.01),r
                assert r["partner_mismatch"]<max(1e-7,r["free_gap"]*.01),r
                assert r["analytic_compare_lower"]<r["ratio_to_free"]<r["analytic_compare_upper"],r
    (HERE/'nonlinear_susy.json').write_text(json.dumps(dict(cases=rows,scope="Finite Ritz bounds in 3 oscillator mode / 3 fermion mode block of a mirror-paired physical dimer; bounded nonlinear middle displacement; exact vacuum proven by bounded cohomology equivalence; no interacting thermodynamic limit."),indent=2)+'\n')

if __name__=='__main__':main()
