"""Predetermined q-Pascal incidence with binary flux: no mass fitting."""
import json,itertools as it,math
import sympy as s
import numpy as np
from pathlib import Path
from joint_vacuum import sqrtbound
HERE=Path(__file__).resolve().parent
def brackets(q,n):return n if q==1 else (q**n-1)//(q-1)
def raw(q,signs):
    sizes=[q**((2-a)*b)*([1,q+1,1][a])*([1,q+1,1][b])for a,b in it.product(range(3),repeat=2)]
    G=s.diag(*sizes)
    v=np.vstack((np.ones((1,2),int),np.cumprod(np.array(signs,dtype=int).reshape(2,2),axis=0)))
    R=s.zeros(9)
    for a,b in it.product(range(3),repeat=2):
        i=3*a+b
        if a<2:
            R[i+3,i]=s.Rational(brackets(q,2-a)*sizes[i],sizes[i+3])
        if b<2:
            R[i+1,i]=s.Rational(int(v[a,b])*q**(2-a)*brackets(q,2-b)*sizes[i],sizes[i+1])
    assert all(x.q==1 for x in R)
    return R,G
def exact(q,lam,signs):
    R,G=raw(q,signs)
    D=s.eye(9)+lam*R
    P=s.Poly((G.inv()*D.T*G*D).charpoly().as_expr())
    assert all(x.q==1 for x in P.all_coeffs())
    roots=[]
    for (a,b),m in P.intervals(eps=s.Rational(1,10**12)):
        assert a>=0
        roots.extend([(sqrtbound(a)[0],sqrtbound(b)[1])]*m)
    roots=sorted(roots,reverse=True)
    return roots,str(P.as_expr())
def main():
    rows=[]
    # All specified q values and both predetermined amplitudes, no search
    # of q or lambda for empirical agreement.
    for q in (1,2,3,4,5,7,8,9):
        for lam in (1,3):
            ctl=[]
            for f in it.product([1,-1],repeat=4):
                G,p=exact(q,lam,f)
                cutoff=(sum(a for a,b in G[:6]),sum(b for a,b in G[:6]))
                ctl.append((f,G,p,cutoff))
            best=max(c[3][0]for c in ctl)
            wins=[c for c in ctl if c[3][1]>=best]
            assert len(set(c[2]for c in wins))==1
            if q>1:assert [c[0]for c in wins]==[(1,1,-1,1)]
            u=wins[0];R,GG=raw(q,u[0]);ss=np.sqrt(np.array(GG.diagonal(),float).ravel());Rnorm=ss[:,None]*np.array(R,float)/ss[None,:];light=np.linalg.svd(np.eye(9)+lam*Rnorm,compute_uv=False)[-3:].tolist()
            other=next(c for c in ctl if c[0]==(1,-1,1,1))
            margin=best-max(c[3][1]for c in ctl if c not in wins)
            print('q',q,'lam',lam,'winner',u[0],flush=True);rows.append(dict(q=q,lambda_=lam,signs=[list(c[0])for c in wins],
                exact_margin=str(margin),margin=float(margin),orientation_margin=float(best-other[3][1]),
                mass_large_to_small=light,mid_large=light[1]/light[0],small_large=light[2]/light[0],
                invariant_ratio=light[0]*light[2]/light[1]**2,
                polynomials=[dict(signs=list(c[0]),poly=c[2])for c in ctl]))
    out=dict(rows=rows,exact_polynomial_certificates=len(rows)*16,
             comparison='No empirical input to construction. All tested q>=2 favor the same single off-diagonal pi orientation at filling6. Neither predetermined lambda1/3 family matches measured charged-lepton ratios together.',
             scope='signed phase on actual weighted orbit incidence; no derived microscopic CAR lift on finite subspaces, orientation is real not CP')
    (HERE/'gaussian_sign.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS 256 exact rational signed Gaussian incidence flux comparisons')
if __name__=='__main__':main()
