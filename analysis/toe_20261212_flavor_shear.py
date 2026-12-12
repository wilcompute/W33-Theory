"""Class-B shared shear obstruction and exact neutral-lepton kernel rank."""
import numpy as np
import sympy as sp
from itertools import permutations,product
from pathlib import Path
import json

def run():
    root=Path(__file__).resolve().parents[1]
    if not (root/'data').exists():root=Path('C:/Repos/Theory of Everything')
    z=json.loads((root/'data/explore_pass12897b_classB_mixing_texture_p10009.json').read_text())
    assert z['classB_cases']==36 and z['cases_with_new_offpattern']==36
    a,b,c,u,v=sp.symbols('a b c u v')
    E=lambda i,j:sp.eye(3)[:,i]*sp.eye(3)[j,:]
    D=sp.diag(a,b,c);I=sp.eye(3)
    # Reorder columns so tree monomial is diagonal. Both patterns exact
    # under shared Yukawas and common diagonal kinetic normalization.
    M1=D+v*a*E(0,1)+u*b*E(2,1)
    M2=D+v*c*E(2,0)+u*b*E(2,1)
    assert M1==(I+u*E(2,1))*D*(I+v*E(0,1))
    assert M2==(I+u*E(2,1))*D*(I+v*E(2,0))
    # First-order mixing bound for common shears; illustrative same-scale
    # hierarchy (not fit or prediction). Worst phases on right shear.
    mu=np.array([1.3e-5,.0073,1.]);md=np.array([.0011,.022,1.])
    ck=np.array([[0,.225,.0037],[.225,0,.041],[.0037,.041,0]])
    rows=[]
    for perm in permutations(range(3)):
        U=mu[list(perm)];V=md[list(perm)]
        def left(i,j):
            return abs(U[j]**2/(U[j]**2-U[i]**2)-V[j]**2/(V[j]**2-V[i]**2))
        def right(i,j):
            return abs(U[i]*U[j]/(U[j]**2-U[i]**2))+abs(V[i]*V[j]/(V[j]**2-V[i]**2))
        for i,j in ((0,1),(2,0)):
            x=left(2,1);y=right(i,j)
            rows.append(dict(family_mass_order=perm,pattern='M1' if i==0 else 'M2',
                left_coefficient=x,right_coefficient=y,
                needed_left_shear=float(ck[perm[2],perm[1]]/x),
                needed_right_shear=float(ck[perm[i],perm[j]]/y)))
    # Exact neutral cubic structure with two heavy VEVs, symbolic light VEVs.
    h=sp.symbols('h1:4');n,s=sp.symbols('n s',nonzero=True)
    def fam(w):return sp.Matrix([[0,w[2],w[1]],[w[2],0,w[0]],[w[1],w[0],0]])
    F=fam(h);A=fam([n,0,0]).row_join(-fam([0,s,0]))
    C=sp.zeros(6);C[:3,3:]=F;C[3:,:3]=-F
    # in order (Hd,nu) x (N,S), the mixed determinant has Hd*S - nu*N
    K=sp.Matrix.hstack(*A.nullspace());assert K.shape==(6,3) and A*K==sp.zeros(3)
    DD=K.T*C;assert sp.factor(C.det())==4*h[0]**2*h[1]**2*h[2]**2
    # Find nonzero symbolic 3x3 minor.
    from itertools import combinations
    minor=next((list(cols),str(sp.factor(DD[:,cols].det()))) for cols in combinations(range(6),3) if DD[:,cols].det()!=0)
    # Exact finite 15x15 rank and leading effective light block on heavy kernel.
    # Rank 3 offdiag implies 6 order-v singulars and 3 singlet kernel modes.
    # Numeric demonstration at several v, arbitrary supplied light VEVs.
    H=np.array(A.subs({n:1,s:.7}),float);J=np.array(C.subs(dict(zip(h,[.7,1.1,.9]))),float)
    _,sv,Vh=np.linalg.svd(H);K0=Vh[3:].T;B=K0.T@J;assert np.linalg.matrix_rank(B)==3
    M=B.T@np.linalg.inv(B@B.T)@B
    assert np.linalg.norm(M@M-M)<1e-12 and np.linalg.norm(B@M-B)<1e-12
    # Targeted rank3 Majorana on exactly coupled singlet space. Other
    # singlets spectators; this is a supplied operator, not generated E6 term.
    rows2=[]
    for scale in (.01,.001,.0001):
        A0=np.block([[np.zeros((3,3)),scale*B],[scale*B.T,M]])
        vals=np.linalg.eigvalsh(A0)
        expected=np.linalg.eigvalsh(-scale**2*B@B.T)
        assert np.linalg.norm(vals[:3]-expected)<50*scale**4
        rows2.append(dict(v_over_M=scale,light_eigenvalues=vals[:3].tolist(),leading=expected.tolist(),sterile_zeros=3))
    return dict(shared_shears={'M1':'(I+u E32)D(I+v E12)','M2':'(I+u E32)D(I+v E31)'},
        illustrative_mass_ratios={'up':mu.tolist(),'down':md.tolist()},ckm_first_order=rows,
        min_needed_left_shear=min(x['needed_left_shear'] for x in rows),min_needed_right_shear=min(x['needed_right_shear'] for x in rows),
        neutral=dict(heavy_rank=3,light_doublet_dim=3,light_singlet_dim=6,det_C=str(sp.factor(C.det())),nonzero_minor=minor,
            projected_dirac_rank=3,nonzero_h_rank_lower=1,rank3_majorana_scan=rows2),
        scope='single computed singlet channel and shared diagonal kinetic metrics; first-order coefficients and supplied illustrative mass ratios; no full flavor fit; Majorana operator supplied, not derived or proton-safe proof')
if __name__=='__main__':print(json.dumps(run(),indent=2))
