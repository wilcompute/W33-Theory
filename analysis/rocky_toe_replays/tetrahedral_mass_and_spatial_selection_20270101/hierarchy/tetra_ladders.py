"""Native tetrahedral edge record, two ternary ladders, and discrete Fano amplification."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import itertools as it,json,math
import numpy as np
import sympy as sp

def bit(v,i):return (v>>i)&1
def permutation(v,p):return sum(bit(v,i)<<p[i]for i in range(4))
def edges():return list(it.combinations(range(4),2))
def world():
    E=edges();states=list(it.product(range(16),range(6)));idx={s:i for i,s in enumerate(states)}
    Up=np.zeros((96,96),int);C=np.zeros((96,9),int)
    perm=[]
    for i,j in it.combinations(range(4),2):
        p=list(range(4));p[i],p[j]=p[j],p[i]
        T=np.zeros((96,96),int)
        for k,(v,e) in enumerate(states):
            s=tuple(sorted(p[x]for x in E[e]))
            T[idx[permutation(v,p),E.index(s)],k]=1
        perm.append(T)
    for k,(v,e) in enumerate(states):
        a=sum(bit(v,j)for j in E[e]);b=v.bit_count()-a
        C[k,3*a+b]=1
        for i in range(4):
            if not bit(v,i):Up[idx[v|1<<i,e],k]=1
    sizes=np.diag(C.T@C)
    assert np.array_equal(sizes,[6*math.comb(2,a)*math.comb(2,b)for a,b in it.product(range(3),repeat=2)])
    # Exact commuting generator and common invariant kernel.
    L=sum(np.eye(96,dtype=int)-T for T in perm)
    for T in perm:
        assert np.array_equal(T@C,C) and np.array_equal(T@Up,Up@T)
    assert not np.any(L@C)
    assert np.linalg.matrix_rank(L)==87
    # integer orbit compression in unnormalized orbit-sum basis
    Z=C.T@Up@C
    R=Z//sizes[:,None];assert np.array_equal(Z,sizes[:,None]*R)
    assert np.array_equal(Up@C,C@R)
    # normalized quotient gives two spin-1 qutrit ladders
    Rnorm=np.sqrt(sizes[:,None]/sizes[None,:])*R
    J=np.zeros((3,3));J[1,0]=J[2,1]=math.sqrt(2)
    assert np.max(abs(Rnorm-np.kron(J,np.eye(3))-np.kron(np.eye(3),J)))<1e-12
    return Up,C,Rnorm,L
def spinj(j):
    d=2*j+1;M=np.zeros((d,d))
    for k in range(d-1):M[k+1,k]=math.sqrt((k+1)*(2*j-k))
    return M
def fano():
    P=list(range(1,8))
    B=np.array([[int((a&b).bit_count()%2==0)for b in P]for a in P])
    assert np.array_equal(B@B,2*np.eye(7,dtype=int)+np.ones((7,7),int))
    assert np.array_equal(B.sum(axis=0),3*np.ones(7,int))
    return B
def mass_rows(lam,h=1):
    out=[]
    for j in (0,1,2):
        D=h*np.eye(2*j+1)+lam*spinj(j)
        sv=np.linalg.svd(D,compute_uv=False)
        # The tiny singular value suffers absolute roundoff for large integer fibres.
        # Exact nilpotent inverse polynomial gives a relative-stable reciprocal norm.
        T=spinj(j); inv=sum(((-lam/h)**k/h)*np.linalg.matrix_power(T,k) for k in range(2*j+1))
        sv[-1]=1/np.linalg.svd(inv,compute_uv=False)[0]
        assert abs(np.prod(sv)-h**len(sv))<1e-8*max(1,h**len(sv))
        out.append({'j':j,'dimension':len(sv),'singular_values':list(map(float,sv)),
                    'least':float(sv[-1]),'asymptotic':float(h**(2*j+1)/(math.factorial(2*j)*abs(lam)**(2*j))) if lam else None})
    return out
def main():
    Up,C,R,L=world()
    e=np.linalg.eigvalsh(L)
    # Given label record has exact simultaneous exchange parent with positive gap.
    assert np.count_nonzero(abs(e)<1e-9)==9 and min(e[e>1e-8])>0
    # Casimir calculated in 9D invariant orbit, identifies one each j=0,1,2.
    Z=np.diag([a+b-2 for a,b in it.product(range(3),repeat=2)])
    Cas=Z@Z+(R@R.T+R.T@R)/2
    w,U=np.linalg.eigh(Cas)
    assert np.allclose(w,[0]+[2]*3+[6]*5)
    assert np.max(abs(Cas@R-R@Cas))<1e-12
    B=fano()
    # Actual binary unit-strength graph: opposite flags indexed by subset/edge/Fano.
    # 2 * 96 * 7 = 1344 orbitals. Offdiagonal D carries matching and one-bit Fano hops.
    D=np.eye(96*7,dtype=int)+np.kron(Up,B)
    assert set(np.unique(D))=={0,1}
    # Exact compression on simultaneous label invariants and balanced Fano.
    Bsum=np.ones((7,1));Ctot=np.kron(C,Bsum)
    assert np.array_equal(D@Ctot,Ctot+3*np.kron(Up@C,Bsum))
    assert np.count_nonzero(D)==D.sum()
    # On this exact quotient, no continuous fitted ratio: 1 and 3 are incidence degrees.
    D9=np.eye(9)+3*R;sv=np.linalg.svd(D9,compute_uv=False)
    rows=mass_rows(3)
    union=sorted([x for r in rows for x in r['singular_values']],reverse=True)
    assert np.max(abs(sv-union))<1e-12
    # Projected representation j-specific full SVD controls, integer fibres B^tensor m.
    hier=[{'fiber_depth':m,'matched_amplification':3**m,'rows':mass_rows(3**m)}for m in range(5)]
    # All nonuniform Fano sectors. Eigenvalues ±sqrt2 have the same singular spectra.
    wB=np.linalg.eigvalsh(B);fiber=[{'lambda':float(w),'multiplicity':int(np.sum(np.isclose(wB,w))),
        'rows':mass_rows(float(w))}for w in (-np.sqrt(2),np.sqrt(2),3)]
    # Full 96 record representation multiplicities: spin j=0(2),1(3),2(1), multiplied by 6 edge states.
    sz=np.diag([v.bit_count()-2 for v in range(16)for _ in range(6)])
    fullC=sz@sz+(Up@Up.T+Up.T@Up)/2
    cw=np.linalg.eigvalsh(fullC);counts=[int(np.sum(np.isclose(cw,j*(j+1))))for j in range(3)]
    assert counts==[12,54,30]
    # Discrete-rank certificate: hI+lambda S_+ is nilpotent triangular deformation (characteristic h^d),
    # singular product exact for every real lambda and h, and heavy product at small h is (2j)! lambda^(2j).
    # Integer characteristic polynomial for squared singular values (in symbolic lambda,h).
    h,l=sp.symbols('h l',real=True);z=sp.symbols('z')
    polynomials={}
    for j in range(3):
        T=sp.zeros(2*j+1)
        for k in range(2*j):T[k+1,k]=sp.sqrt((k+1)*(2*j-k))
        M=h*sp.eye(2*j+1)+l*T
        P=sp.factor((M.T*M).charpoly(z).as_expr())
        assert sp.expand(P.subs(z,0)-(-1)**(2*j+1)*h**(4*j+2))==0
        polynomials[str(j)]=str(P)
    # Unit-amplitude crossing of A5 and this construction: invariant gap ratio asymptotes differ.
    asym=[]
    for l0 in (3,9,27,81):
        r=mass_rows(l0);a,b,c=[x['least']for x in r]
        asym.append({'amplification':l0,'ratio_light_heavy_over_middle_squared':c*a/b**2})
    out={'physical_orbitals':1344,'unit_hops':int(np.count_nonzero(D)),'label_states':96,
         'orbit_sizes':list(map(int,np.diag(C.T@C))),'label_constraint_gap':float(min(e[e>1e-8])),
         'joint_S4_invariant_dimension':9,'spin_multiplicities_before':[12,18,6],'spin_multiplicities_after':[1,1,1],
         'Fano_eigenvalues':list(map(float,wB)),'native_uniform_fiber':rows,'fiber_levels':fiber,'hierarchy':hier,
         'squared_mass_polynomials':polynomials,'ratio_controls':asym,'asymptotic_ratio':'1/6'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS native 9D invariant ladder sectors, unit graph',np.count_nonzero(D),rows,asym)
if __name__=='__main__':main()
