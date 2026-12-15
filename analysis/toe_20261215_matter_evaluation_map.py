"""Certified reduced spectral zero divisor and residue-normalized Leray dual map.
GF(10009), actual first/second-arrow choices from prior pass.
"""
import json,sys,runpy,math
import numpy as np,sympy as sp
from pathlib import Path
P=Path(__file__).parent;p=10009
sys.argv=[sys.argv[0],str(p)]
g=runpy.run_path(str(P/'toe_20261211_tianyau_yoneda_blowdown_jet_pencils.py'))
u,v=sp.symbols('u v')
src=json.loads((P/'toe_20261215_matter_divisor_rur_results.json').read_text())['rows']
def U(q):return sp.Poly(q,u,modulus=p)
def P2(terms):return sp.Poly.from_dict({tuple(e):c for e,c in terms},u,v,modulus=p)
def field_gcd(Ps,f):
    zero=U(0);one=U(1)
    def trim(a):
        while a and a[-1].is_zero:a.pop()
        return a
    def coeff(P):
        a=[zero for _ in range(P.degree(v)+1)]
        for (i,j),c in P.terms():a[j]=(a[j]+U(c*u**i)).rem(f)
        return trim(a)
    def rem(a,b):
        a=a.copy();lc=b[-1].invert(f)
        while len(a)>=len(b):
            k=len(a)-len(b);t=(a[-1]*lc).rem(f)
            for j,z in enumerate(b):a[k+j]=(a[k+j]-t*z).rem(f)
            trim(a)
        return a
    def gcd(a,b):
        while b:a,b=b,rem(a,b)
        if not a:return []
        z=a[-1].invert(f);return [(c*z).rem(f) for c in a]
    r=coeff(Ps[0])
    for P in Ps[1:]:r=gcd(r,coeff(P))
    return r
def eval_P(P,H,R):
    up=[U(1)];vp=[U(1)]
    for i in range(P.degree(u)):up.append((up[-1]*U(u)).rem(R))
    for i in range(P.degree(v)):vp.append((vp[-1]*H).rem(R))
    y=U(0)
    for (i,j),c in P.terms():y=(y+c*up[i]*vp[j]).rem(R)
    return y
def vec(P,d):return [int(P.nth(i))%p for i in range(d)]
def main():
    out=[]
    # Character-resolved actual sections of O(4H+2R)=16h-6 exceptional.
    EV=g['ev'](16,6);K,free=g['null'](EV);assert K.shape==(153,27)
    Mon=g['mons'](16);W=np.array([(e[1]+2*e[2])%3 for e in Mon]);ch=W[free]
    assert [np.sum(ch==i) for i in range(3)]==[9]*3
    assert not np.any(K[W[:,None]!=ch[None,:]])
    for r in src:
        R=sp.Poly.from_dict({tuple(e):c for e,c in r['projection']},u,modulus=p)
        assert R.degree()==36 and sp.gcd(R,R.diff()).degree()==0
        Ps=[P2(r['curve'])]+[P2(z) for z in r['minors']]
        H=U(0);fac=sp.factor_list(R)[1]
        for f,m in fac:
            assert m==1
            h=field_gcd(Ps,f);assert len(h)==2 and h[1]==U(1),(r['char'],f.degree(),len(h))
            z=-h[0];T=R.exquo(f);H=(H+z*T*T.invert(f)).rem(R)
        assert all(eval_P(z,H,R).is_zero for z in Ps)
        assert sp.gcd(eval_P(P2(r['x0']),H,R),R).degree()==0
        # Invariance for free cyclic action u->w u, v->w² v;
        # using power basis means quotient ring basis powers u^k mod 3.
        assert all(e[0]%3==0 for e,c in R.terms())
        assert all(e[0]%3==2 for e,c in H.terms())
        assert R.nth(0)!=0
        t=sp.symbols('t');RQ=sp.Poly.from_dict({(e[0]//3,):c for e,c in R.terms()},t,modulus=p)
        assert RQ.degree()==12 and sp.gcd(RQ,RQ.diff()).degree()==0
        # Actual evaluation of 27 polynomial sections, in fixed affine trivialization.
        up=[U(1)];vp=[U(1)]
        for j in range(16):up.append((up[-1]*U(u)).rem(R));vp.append((vp[-1]*H).rem(R))
        M=np.array([vec((up[e[1]]*vp[e[2]]).rem(R),36) for e in Mon],dtype=np.int64).T
        D=M@K%p;assert len(g['rr'](D)[1])==27
        blocks=[]
        for j in range(3):
            idx=np.flatnonzero(ch==j);rr=np.arange(j,36,3)
            B=D[np.ix_(rr,idx)];assert not np.any(D[np.ix_(np.array([k for k in range(36) if k%3!=j]),idx)])
            N,nf=g['null'](B.T);assert N.shape==(12,3)
            blocks.append({'weight':j,'evaluation_12_by_9':B.tolist(),'transgression_9_by_12':B.T.tolist(),'three_family_kernel_12_by_3':N.tolist()})
        out.append({'char':r['char'],'R36':vec(R,37),'v_as_polynomial_u':vec(H,36),'R12_quotient':[int(RQ.nth(j))%p for j in range(13)],'cover_factor_degrees':[f.degree() for f,m in fac],'quotient_factor_degrees':[f.degree() for f,m in sp.factor_list(RQ)[1]],'cover_reduced_points':36,'quotient_reduced_points':12,'evaluation_rank':27,'blocks':blocks})
        print('char',r['char'],'full reduced divisor certified, quotient factors',out[-1]['quotient_factor_degrees'],'rank27',flush=True)
    return {'prime':p,'section_basis_degree16':K.tolist(),'section_basis_weights':ch.tolist(),'rows':out,'scope':'Actual finite-field reduced Z and normalized transgression dual evaluation, using local perfect-complex residue identification; no actual cubic or HYM metric.'}
if __name__=='__main__':(P/'toe_20261215_matter_evaluation_map_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
