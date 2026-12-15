"""Actual finite-field spectral divisor, using elimination of second-arrow minors.
Affine blowdown u0=1; remove x0=0 exceptional chart.
"""
import json,runpy,sys,itertools as it,time
import numpy as np,sympy as sp
from pathlib import Path
P=Path(__file__).parent
p=10009
sys.argv=[sys.argv[0],str(p)]
g=runpy.run_path(str(P/'toe_20261211_tianyau_yoneda_blowdown_jet_pencils.py'))
u,v=sp.symbols('u v');x=sp.symbols('x0:4')
data=json.loads((P/'toe_20261215_tianyau_spectral_curve_results.json').read_text())['rows']
delta=json.loads((P/'toe_20261215_tianyau_second_arrow_sections_p10009_results.json').read_text())['rows']
def pol(a,d):return sp.Poly.from_dict({e[1:]:int(c)%p for e,c in zip(g['mons'](d),a) if c},v if False else u,v,modulus=p)
def res(A,B):
    # resultant in v; Poly order v,u ensures v eliminated.
    a=sp.Poly(A.as_expr(),v,u,modulus=p);b=sp.Poly(B.as_expr(),v,u,modulus=p)
    R=a.resultant(b)
    return sp.Poly(R.as_expr(),u,modulus=p)
def main():
    rows=[]
    for r,d in zip(data,delta):
        i=r['char'];print('start char',i,flush=True)
        ap=[[None]*4 for j in range(4)];a=np.array(r['matrix_coefficients'],dtype=np.int64)%p
        for q,(j,k) in enumerate(g['pairs']):
            ap[j][k]=ap[k][j]=pol(sum(int(c)*w for c,w in zip(a[10*q:10*q+10],g['xx']))%p,6)
        xp=[pol(a,3) for a in g['xpol']];Q=sp.Poly(sp.sympify(r['quartic']),*x,modulus=p);F=sp.Poly(0,u,v,modulus=p)
        for e,c in Q.terms():
            z=sp.Poly(int(c),u,v,modulus=p)
            for j,n in enumerate(e):z*=xp[j]**n
            F+=z
        pv=[pol(z,12) for z in d['section_polynomial_coefficients_degree12']];minor=[]
        for j in range(1,4):
            H=[[pv[a] if b==j else ap[a][b] for b in range(1,4)] for a in range(1,4)]
            a0,a1,a2=H[0];b0,b1,b2=H[1];c0,c1,c2=H[2]
            minor.append(a0*(b1*c2-b2*c1)-a1*(b0*c2-b2*c0)+a2*(b0*c1-b1*c0))
        R0=res(F,xp[0]);print('exclude resultant',R0.degree(),flush=True)
        R=None
        for z in minor:
            q=res(F,z);print('resultant',q.degree(),flush=True)
            R=q if R is None else sp.gcd(R,q)
        assert not R.is_zero
        R=R.monic();before=R.degree()
        while True:
            c=sp.gcd(R,R0)
            if c.degree()<=0:break
            R=R.exquo(c)
        R=R.monic();print('remaining',R.degree(),flush=True)
        # Save exact two-variable polynomials and projection polynomial.
        def ser(P):return [[list(e),int(c)%p] for e,c in P.terms()]
        rows.append({'char':i,'projection_degree_before_saturation':before,'projection_degree':R.degree(),'projection':ser(R),'curve':ser(F),'minors':[ser(z) for z in minor],'x0':ser(xp[0]),'xpol':[ser(z) for z in xp]})
        (P/'toe_20261215_matter_divisor_rur_results.json').write_text(json.dumps({'prime':p,'rows':rows}))
    return rows
if __name__=='__main__':main()
