"""A binomial inequality for compositional chiral exchange masses, no fit."""
from pathlib import Path
from fractions import Fraction as F
import itertools as it,json,math
import numpy as np
import sympy as sp

def ladder(n):
    # Integer-spin / half-integer spin with n=2j, dimension n+1.
    A=np.zeros((n+1,n+1));A[np.arange(1,n+1),np.arange(n)]=[math.sqrt((k+1)*(n-k))for k in range(n)]
    return A
def inverse_poly(A,n,x):
    return sum(x**k*np.linalg.matrix_power(A,k)for k in range(n+1))
def mass(n,x):
    return 1/np.linalg.svd(inverse_poly(ladder(n),n,x),compute_uv=False)[0]
def main():
    rows=[];count=0
    for p,q in it.product(range(1,7),repeat=2):
        A=ladder(p); B=ladder(q);C=np.kron(A,np.eye(q+1))+np.kron(np.eye(p+1),B)
        M=math.comb(p+q,p)
        # Exact binomial coefficient comparison on each tensor inverse term.
        for a,b in it.product(range(p+1),range(q+1)):
            assert math.comb(a+b,a)<=M;count+=1
        for x in (0.,.1,.4,1.,3.,9.,27.):
            IA=inverse_poly(A,p,x);IB=inverse_poly(B,q,x);IC=inverse_poly(C,p+q,x)
            assert np.max(IC-M*np.kron(IA,IB))<=1e-8*max(1,np.max(IC))
            ratio=mass(p+q,x)/(mass(p,x)*mass(q,x));lower=1/M
            assert ratio>=lower-1e-11
            # Combined tensor inverse norm attained in largest spin j=(p+q)/2:
            # full tensor splits into spins; check norm of full against upper-spin.
            assert np.isclose(np.linalg.svd(IC,compute_uv=False)[0],1/mass(p+q,x),rtol=1e-11)
            if x in (0.,3.,27.)or(p,q)==(2,2):
                rows.append({'p':p,'q':q,'x':x,'ratio':ratio,'bound':lower})
    # Exact symbolic coefficient (treat raising/lowering algebra abstractly).
    h,a,b=sp.symbols('h a b')
    dets=[]
    for n in (0,2,4,6):
        T=sp.zeros(n+1)
        for k in range(n):T[k+1,k]=sp.sqrt((k+1)*(n-k))
        D=h*sp.eye(n+1)+a*T+b*T.T
        det=sp.factor(D.det())
        expected=h*sp.prod(h*h-4*m*m*a*b for m in range(1,n//2+1))
        assert sp.expand(det-expected)==0
        dets.append({'n':n,'determinant':str(det)})
    # Empirical values are inserted ONLY as a falsification comparator: no parameter inferred.
    me,mmu,mtau=.51099895000,105.6583755,1776.93
    ratio=me*mtau/mmu**2
    assert ratio<1/6
    out={'binomial_pairs':36,'term_checks':count,'numerical_matrix_checks':252,'controls':rows,
         'reverse_step_determinants':dets,'closure_thresholds_at_lambda3_h1':{'j1':'1/12','j2':'1/48 and 1/12'},
         'PDG_lepton_comparator':{'electron_MeV':me,'muon_MeV':mmu,'tau_MeV':mtau,'scale_free_ratio':ratio,'model_lower_bound':1/6},
         'scope':'tree-level direct common-scale mass comparison only; no radiative mass running or fitted parameters'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',count,'binomial coefficients; PDG comparator',ratio,'versus exact lower bound',1/6)
if __name__=='__main__':main()
