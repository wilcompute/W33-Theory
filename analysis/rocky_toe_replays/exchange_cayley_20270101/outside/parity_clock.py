"""Exact collective parity-field protection and finite penalty counterexamples.
Replay: python parity_clock.py > parity_clock.json
Imports optical_codes.py in the same directory. NumPy for independent 128D ED.
"""
from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb
import numpy as np,json
import optical_codes as q

def kraw(k,j):
    return sum((-1)**u*comb(j,u)*comb(8-j,k-u)for u in range(max(0,k-(8-j)),min(k,j)+1))
def zmon(m):
    z=m.bit_count();return m|(m<<8),(1j**z)*((-1)**(z*(z-1)//2))
def quartets(forms,GOOD):
    by=defaultdict(list);torsion=set(forms[0])|set(forms[1])
    for S in combinations(range(8),4):
        m=q.mask(S);s=q.synd(m|(m<<8))
        if S in torsion:
            a,b=q.desyn(s);assert (a==0)^(b==0) and s not in GOOD
        else:
            assert s in GOOD
            by[s].append(m)
    assert len(by)==21 and all(len(v)==2 and v[0]^v[1]==255 for v in by.values())
    return by

def exact_clock(C,signs,U):
    r=1 if len(U)==1 else 2;W={0,*U}
    R={c for c in C if all(q.dot(s,q.coeff_vector(c))==0 for s in U)}
    Q={x:signs[x]for x in R}
    checks=0
    for k in range(9):
        # 256*P E_k P in Clifford basis, after multiplying by |R|.
        # Non-centralizing monomials vanish; centralizing ones commute and
        # Q X Q = |R| X Q. All Gaussian integer arithmetic exact.
        result={}
        for m in range(256):
            x,phase=zmon(m)
            if q.synd(x) not in W:continue
            val=kraw(k,m.bit_count())*phase
            if val:
                result=q.cliff_add(result,q.scale(q.cliff_mul({x:1},Q),val))
        assert result==q.scale(Q,2*comb(8,k)if k%2 else 0)
        checks+=1
    # Minimal cell basis of supplied ordinary stabilizer-penalty parent:
    # fourth-order paths of V=ΣZ_i have rational coefficients.
    basis,_=q.light_basis(R)
    def cost(m):
        x,_=zmon(m);return sum(q.dot(x,c)for c in basis)
    paths={}
    for S in combinations(range(8),4):
        m=q.mask(S);s=q.synd(m|(m<<8))
        if s not in W:continue
        a=F(0)
        for P in permutations(S):
            costs=[cost(q.mask(P[:j]))for j in [1,2,3]]
            assert min(costs)>0
            a+=F(1,costs[0]*costs[1]*costs[2])
        paths[m]=a
    diff={str(m):str(v-paths[m^255])for m,v in paths.items()if m<m^255}
    return dict(omission=list(U),encoded=r,compressed_projectors=checks,
       weight4_path_differences=diff,all_fourth_order_uniform_coefficients_cancel=all(F(v)==0 for v in diff.values()))

# Effective Hilbert-space independent ED on physical odd total parity.
# Standard Jordan-Wigner X_i and Y_i, with ζ indices before η indices.
def mon_action(x,state):
    phase=1+0j
    for j in reversed(q.supp(x)):
        i=j%8
        phase*=(-1)**((state&((1<<i)-1)).bit_count())
        if j>=8:phase*=1j*(-1)**((state>>i)&1)
        state^=1<<i
    return state,phase

def matrices(C,signs,U):
    R={c for c in C if all(q.dot(s,q.coeff_vector(c))==0 for s in U)}
    states=[i for i in range(256)if i.bit_count()%2]
    pos={x:i for i,x in enumerate(states)}
    def M(x):
        A=np.zeros((128,128),dtype=complex)
        for j,state in enumerate(states):
            t,p=mon_action(x,state);A[pos[t],j]=p
        return A
    P=sum(signs[c]*M(c)for c in R)/len(R)
    assert np.linalg.norm(P@P-P)<1e-12
    assert np.linalg.norm(P-P.conj().T)<1e-12
    assert abs(np.trace(P)-256/len(R))<1e-12
    V=np.array([2*s.bit_count()-8 for s in states])
    # exact code compression independently tested in matrix basis
    for k in [1,3,5,7]:
        target=F(comb(8,k),128);E=(V==2*k-8)
        assert np.linalg.norm(P@np.diag(E)@P-float(target)*P)<1e-12
    basis,_=q.light_basis(R)
    Ck=sum((np.eye(128)-signs[c]*M(c))/2 for c in basis)
    return P,V,Ck

def ed(C,signs,U):
    P,V,Ck=matrices(C,signs,U);d=round(np.trace(P).real)
    w=np.sqrt(np.array([1,7,7,1])/16.)
    delta=1.;results=[]
    for h in [0.,.01,.025,.05,.1,.4,1.,4.,-4.]:
        small=delta*(np.eye(4)-np.outer(w,w))-h*np.diag([-6,-2,2,6])
        gold=np.linalg.eigvalsh(small)
        actual=np.linalg.eigvalsh(delta*(np.eye(128)-P)-h*np.diag(V))
        assert np.max(np.abs(actual[:d]-gold[0]))<1e-11
        assert actual[d]>gold[0]+1e-12
        assert gold[0]<delta-6*abs(h)-1e-12
        for en in gold:
            assert sum(abs(e-en)<1e-8 for e in actual)>=d
        nonflat=np.linalg.eigvalsh(Ck-h*np.diag(V))
        results.append(dict(field=h,flat_splitting=float(actual[d-1]-actual[0]),lowest=float(actual[0]),
             radical_matrix_residual=float(max(abs(actual[:d]-gold[0]))),gap=float(actual[d]-actual[d-1]),
             ordinary_check_parent_lowest_d_energy_spread=float(nonflat[d-1]-nonflat[0])))
    return results

if __name__=='__main__':
    forms,CA,CB,LL,PL,missing,opt,g=q.stabilizer_geometry()
    C={x|(y<<8)for x,y in product(CA,CB)}
    signsA={0:1,255:-1,**{q.mask(S):-v for S,v in forms[0].items()}}
    signsB={0:1,255:1,**{q.mask(S):-v for S,v in forms[1].items()}}
    signs={a|(b<<8):sa*sb for (a,sa),(b,sb)in product(signsA.items(),signsB.items())}
    GOOD={q.syn_pair(a,b)for a,b in missing}
    W2=sorted({tuple(sorted((x,y,x^y)))for x,y in combinations(GOOD,2)if x^y in GOOD})
    BY=quartets(forms,GOOD)
    rows=[exact_clock(C,signs,U)for U in [(x,)for x in sorted(GOOD)]+W2]
    controls=[]
    # Include strongest nonzero penalty splitting representative for each rank if present.
    for r in [1,2]:
        cases=[v for v in rows if v['encoded']==r]
        sample=max(cases,key=lambda v:max(abs(F(a))for a in v['weight4_path_differences'].values()))
        controls.append(dict(encoded=r,example=sample['omission'],checks=ed(C,signs,sample['omission'])))
    out=dict(free_quartet_to_flag_pairs={str(q.desyn(s)):list(map(q.supp,m))for s,m in sorted(BY.items())},
       torsion_quartets=28,free_quartets=42,exact_spectral_projector_compressions=sum(v['compressed_projectors']for v in rows),
       exact_weights=['1/16','7/16','7/16','1/16'],field_eigenvalues=[-6,-2,2,6],
       full_cyclic_subspace_dims=[8,16],supplied_flat_projector_code_counts=49,ordinary_check_parent_rows=rows,
       ordinary_check_parent_all_order_four_cancel_count={str(r):sum(v['all_fourth_order_uniform_coefficients_cancel']for v in rows if v['encoded']==r)for r in [1,2]},
       numerical_fixed_odd_parity_full_128D_controls=controls)
    print(json.dumps(out,indent=2))
