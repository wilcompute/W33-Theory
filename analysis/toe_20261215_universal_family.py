"""Compute the characteristic-zero linear map from all 24 symmetric
extensions to ternary cubics modulo lift changes, including its kernel."""
from pathlib import Path
import json,math
import sympy as sp
import numpy as np
from toe_20261215_exact_intrinsic_cech import K,w,eye,zz,ar,ser,zero,rr,mons,evaluate,null
from toe_20261215_tianyau_spectral_curve import M as constraints,char as character
P=Path(__file__).parent

def unser(coeffs):
    q=zero
    for c in coeffs:q=q*w+K.convert(sp.Rational(c))
    return q

def vector(row):
    v=zz(10)
    for term in row['coefficients']:
        v[mons(3).index(tuple(term['exponents']))]=unser(term['Qomega'])
    return v

def main():
    prior=json.loads((P/'toe_20261215_exact_intrinsic_cech_results.json').read_text())['rows']
    samples=json.loads((P/'toe_20261215_tianyau_spectral_curve_results.json').read_text())['rows']
    result=[]
    all_cols=[]
    for ch in range(3):
        idx=character(ch)
        basis=constraints[:,idx].nullspace()
        assert len(basis)==8
        a=[]
        for col in basis:
            den=math.lcm(*(v.q for v in col))
            full=[0]*100
            for i,v in zip(idx,col):full[i]=int(den*v)
            assert constraints*sp.Matrix(full)==sp.zeros(76,1)
            a.append(full)
        results=evaluate([dict(char=ch,matrix_coefficients=v) for v in a])['rows']
        D=np.column_stack([vector(r) for r in results])
        all_cols.append(D)
        rref,piv=rr(D.T)
        ker=null(D)[0]
        coeff=sp.Matrix(a).T.gauss_jordan_solve(sp.Matrix(samples[ch]['matrix_coefficients']))[0]
        sample=np.array([K.convert(q) for q in coeff],dtype=object)
        assert np.array_equal(D@sample,vector(prior[ch]))
        terms=[{str(e):ser(v) for e,v in zip(mons(3),row) if v} for row in rref]
        print('image',ch,len(piv),terms,flush=True)
        result.append(dict(character=ch,domain_dimension=8,rank=len(piv),kernel_dimension=ker.shape[1],
                           image_basis=terms,integral_domain_basis=a,
                           image_coordinates=[[[*ser(q)] for q in vv] for vv in D.T],
                           kernel_vectors=[[ser(q) for q in vv] for vv in ker.T],
                           sample_coordinates=list(map(str,coeff)),sample_recovered=True))
    rank=len(rr(np.column_stack(all_cols))[1])
    return dict(monomial_order=mons(3),coefficient_encoding='descending powers of omega, [] means zero',
                rank=rank,kernel_dimension=24-rank,blocks=result,
                scope='First-extension space with fixed Fermat blowdown and bilinear, in the specified Cech frames. The map is linear by construction. Off the smooth locus, the computation describes the polynomial extension of this map.')
if __name__=='__main__':
    (P/'toe_20261215_universal_family_results.json').write_text(json.dumps(main(),indent=2)+'\n')
