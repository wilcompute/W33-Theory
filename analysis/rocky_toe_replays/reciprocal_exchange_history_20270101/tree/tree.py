"""Weighted exchange-time metric and zonotope certificates (standalone)."""
from fractions import Fraction as F
from itertools import combinations,permutations
import math,json,itertools as it
from pathlib import Path
import numpy as np
import sympy as s
E=list(combinations(range(4),2))
B=np.zeros((3,6),int)
for e,(i,j) in enumerate(E):
    if i:B[i-1,e]=1
    if j:B[j-1,e]=-1
TT=[T for T in combinations(range(6),3) if abs(int(s.Matrix(B[:,T]).det()))==1]
assert len(TT)==16
C=np.array([[[int((i in p[:r])!=(j in p[:r])) for i,j in E] for r in (1,2,3)] for p in permutations(range(4))])
def exact(w):
    w=list(map(s.Rational,w));z=s.Integer(0);dz=s.zeros(6,1);dd=s.zeros(6)
    for cuts in C:
        cuts=[s.Matrix(c.tolist()) for c in cuts];b=[sum(c[i]*w[i] for i in range(6)) for c in cuts]
        p=1/s.prod(b);g=sum((c/x for c,x in zip(cuts,b)),s.zeros(6,1));h=sum((c*c.T/x**2 for c,x in zip(cuts,b)),s.zeros(6))
        z+=p;dz-=p*g;dd+=p*(g*g.T+h)
    mu=-dz/z;H=dd/z-dz*dz.T/z**2
    W=s.diag(*w);stress=W*mu;logH=W*H*W-s.diag(*list(stress))
    assert H*s.Matrix(w)==mu and (s.Matrix(w).T*mu)[0]==3
    assert logH*s.ones(6,1)==s.zeros(6,1)
    t=sum(s.prod(w[i] for i in tt) for tt in TT)
    return z,H,stress,logH,t
def matrix_list(M):return [[str(v) for v in row] for row in M.tolist()]
def local():
    z,H,p,L,t=exact([1]*6)
    assert z==s.Rational(2,3) and t==16 and p==s.ones(6,1)/2
    HF=p*p.T-H
    assert HF.eigenvals()=={s.Integer(1):1,-s.Rational(5,27):3,-s.Rational(1,12):2}
    w=s.symbols('w0:6');T=sum(s.prod(w[i] for i in tt) for tt in TT)
    HT=s.hessian(T,w).subs({x:1 for x in w})/16
    assert HT.eigenvals()=={s.Integer(1):1,-s.Rational(1,4):3,-s.Rational(1,8):2}
    HLprod=HT-p*p.T+H
    assert HLprod.eigenvals()=={s.Integer(0):1,-s.Rational(7,108):3,-s.Rational(1,24):2}
    vertices=[s.Matrix(v) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
    V=[(vertices[i]-vertices[j])*(vertices[i]-vertices[j]).T for i,j in E]
    assert sum(V,s.zeros(3))==16*s.eye(3)
    D=s.Matrix([ [V[e][i,j]/16 for e in range(6)] for i,j in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)] ])
    Xs=s.symbols('x y z a b c');dv=D.inv()*s.Matrix(Xs)
    X=s.Matrix([[Xs[0],Xs[3],Xs[4]],[Xs[3],Xs[1],Xs[5]],[Xs[4],Xs[5],Xs[2]]])
    detH=s.expand((dv.T*HT*dv)[0])
    k4H=s.expand((dv.T*HF*dv)[0])
    assert s.expand(detH-(s.trace(X)**2-s.trace(X**2)))==0
    # Trace/shear split: trace part 2/3 (trace)^2 ; diagonal deviatoric coefficient 2/3, off-diagonal 20/27.
    diag2=sum(Xs[i]**2 for i in range(3))-s.trace(X)**2/3
    off2=2*sum(Xs[i]**2 for i in range(3,6))
    assert s.expand(k4H-(s.Rational(2,3)*s.trace(X)**2-s.Rational(2,3)*diag2-s.Rational(20,27)*off2))==0
    return dict(Z=str(z),T=str(t),product=str(z*t),H_F_over_F=matrix_list(HF),H_T_over_T=matrix_list(HT),
                logZ_H=matrix_list(H),log_product_H=matrix_list(HLprod),H_F_metric=str(k4H),H_T_metric=str(detH),
                diagonal_shear_ratio='2/3',offdiagonal_shear_ratio='20/27',isotropic_frame_average='32/45',
                common_power_after_frame_average_without_det_degree='109/135')
def chamber_proof():
    w=s.symbols('w0:6')
    d=[sum(w[e] for e,(a,b) in enumerate(E) if i in (a,b)) for i in range(4)]
    cuts=[sum(w[e] for e,(a,b) in enumerate(E) if (a in S)!=(b in S)) for S in ({0,1},{0,2},{0,3})]
    allB=d+cuts;den=s.prod(allB);num=0
    for pi in permutations(range(4)):
        S=set(pi[:2]);S=S if 0 in S else set(range(4))-S
        cuti=({0,1},{0,2},{0,3}).index(S)+4
        use={pi[0],pi[-1],cuti}
        num+=s.prod(allB[i] for i in range(7) if i not in use)
    T=sum(s.prod(w[i] for i in tt) for tt in TT)
    P=s.Poly(32*den-3*T*num,*w);terms=[(a,int(c)) for a,c in P.terms()]
    # powers of each ordered-difference prefix
    pref=[]
    for r in range(6):
        pols=[{(0,)*6:1}]
        for power in range(7):
            cur={}
            for a,c in pols[-1].items():
                for j in range(r+1):
                    b=list(a);b[j]+=1;b=tuple(b);cur[b]=cur.get(b,0)+c
            pols.append(cur)
        pref.append(pols)
    def mul(A,B):
        R={}
        for a,c in A.items():
            for b,d in B.items():
                t=tuple(i+j for i,j in zip(a,b));R[t]=R.get(t,0)+c*d
        return R
    def expand(order):
        cum=[None]*6
        for r,e in enumerate(order):cum[e]=r
        R={}
        for exp,c in terms:
            H={(0,)*6:1}
            for j,p in enumerate(exp):
                if p:H=mul(H,pref[cum[j]][p])
            for a,b in H.items():R[a]=R.get(a,0)+c*b
        return R
    perms=[tuple(E.index(tuple(sorted((pi[a],pi[b])))) for a,b in E) for pi in permutations(range(4))]
    seen=set();rows=[]
    for o in permutations(range(6)):
        if o in seen:continue
        orbit={tuple(p[e] for e in o) for p in perms};assert len(orbit)==24;seen|=orbit
        r=expand(o)
        assert min(r.values())>=0
        strict=[]
        for j in range(1,6):
            a=[0]*6;a[0]=5;a[j]=2;strict.append(r[tuple(a)])
        assert min(strict)>0
        rows.append(dict(order=o,positive=sum(c>0 for c in r.values()),zero=sum(c==0 for c in r.values()),strict_coefficients=strict,
                         coefficient_sum=sum(r.values())))
    assert len(rows)==30 and len(seen)==720
    # exact rational weights with all chambers represented; cross-check direct rational expression.
    for row in rows:
        ww=[0]*6
        for k,i in enumerate(row['order']):ww[i]=k+1
        z,H,p,L,t=exact(ww)
        dct=dict(zip(w,ww))
        assert s.Rational(num.subs(dct),den.subs(dct))==z and T.subs(dct)==t and 8<=z*t<s.Rational(32,3)
    return dict(base_terms=len(terms),chambers=rows,positive_terms=sum(r['positive'] for r in rows),strict_witnesses=150)
def rank_scores(n):
    # Pure exact small n: only up to 4 distinct ranks, not n! permutations.
    m=[F(0)];v=[F(0)]
    for r in range(1,n):m.append(m[-1]+F(1,r*(n-r)));v.append(v[-1]+F(1,r*r*(n-r)**2))
    def M(i,j):return abs(m[i]-m[j])
    def V(i,j,k,l):
        a=max(min(i,j),min(k,l));b=min(max(i,j),max(k,l));return v[b]-v[a] if b>a else F(0)
    def avg(k):
        z=F(0);N=0
        for q in permutations(range(n),k):
            i,j=q[:2];p,r=(i,j) if k==2 else (i,q[2]) if k==3 else q[2:]
            z+=M(i,j)*M(p,r)+V(i,j,p,r);N+=1
        return z/N-F(4,n*n)
    c0,c1=avg(2),avg(3);c2=avg(4) if n>=4 else F(0)
    hs=c0+(n-4)*c1-(n-3)*c2
    ho=c0-2*c1+c2 if n>=4 else None
    rad=c0+2*(n-2)*c1+F((n-2)*(n-3),2)*c2
    assert rad==F(2,n)
    return dict(n=n,logZ_standard=str(hs),logZ_other=None if ho is None else str(ho),radial=str(rad),
                ratio_standard=float(n*hs),ratio_other=None if ho is None else float(n*n*ho/2),
                anisotropy=None if ho is None else float(2*hs/(n*ho)),Z=str(F(n,math.factorial(n-1))),T=str(n**(n-2)))
def fast_rank_scores(n):
    # All ordered-distinct rank sums by inclusion/exclusion, O(n²) storage.
    # H_i discrete logistic, V_e conditional variance. The covariance contribution
    # of shared gaps across ranks computed directly by finite population formulas.
    rr=np.arange(1,n,dtype=float);g=1/rr/(n-rr);m=np.r_[0,np.cumsum(g)]
    A=abs(m[:,None]-m[None,:])
    sm=A.sum(axis=1);S=sm.sum();Q=np.sum(A*A)
    # E conditional means products (without replacement)
    p0=Q/(n*(n-1))
    p1=(np.dot(sm,sm)-Q)/(n*(n-1)*(n-2))
    p2=(S*S-4*np.dot(sm,sm)+2*Q)/(n*(n-1)*(n-2)*(n-3))
    # At a common cut r, edge crossing probs: same 2r(n-r)/(n)_2;
    # adjacent r(n-r)(n-2)/(n)_3; disjoint 4 r(r-1)(n-r)(n-r-1)/(n)_4.
    pc0=2*rr*(n-rr)/(n*(n-1));pc1=rr*(n-rr)/(n*(n-1))
    pc2=4*rr*(rr-1)*(n-rr)*(n-rr-1)/(n*(n-1)*(n-2)*(n-3))
    c0=p0+np.dot(g*g,pc0)-4/n**2;c1=p1+np.dot(g*g,pc1)-4/n**2;c2=p2+np.dot(g*g,pc2)-4/n**2
    hs=c0+(n-4)*c1-(n-3)*c2;ho=c0-2*c1+c2
    return dict(n=n,ratio_standard=float(n*hs),ratio_other=float(n*n*ho/2),anisotropy=float(2*hs/(n*ho)))
def qmc_stress(w):
    # Independent random-conductance tilted-tree law; finite Sobol estimates.
    from scipy.stats import qmc
    ww=np.array(w,float);Z,H,p,L,t=exact(w);Te=np.zeros((16,6),int)
    for i,tt in enumerate(TT):Te[i,list(tt)]=1
    v=qmc.Sobol(6,scramble=True,seed=17).random_base2(19)
    acc=0.;pm=np.zeros(6);pp=np.zeros((6,6));ct=np.zeros((6,6))
    for start in range(0,len(v),8192):
        u=-np.log(v[start:start+8192]);logts=2*np.log(ww)@Te.T+np.log(u)@(1-Te).T
        lm=logts.max(axis=1);ex=np.exp(logts-lm[:,None]);ts=ex.sum(axis=1)
        tilt=np.exp(-lm/2)/np.sqrt(ts);Pr=ex/ts[:,None];m=Pr@Te
        acc+=tilt.sum();pm+=tilt@m;pp+=(m.T*tilt)@m;ct+=(Te.T*(tilt@Pr))@Te
    estZ=2**3*math.pi**(-3/2)*acc/len(v)
    pm/=acc;pp/=acc;ct/=acc
    # −2 E conditional covariance + Cov means = −2 E[TT^T]+3 E[pp^T]−E[p]E[p]^T
    He=-2*ct+3*pp-np.outer(pm,pm)
    target=np.array(p,float).ravel();targetH=np.array(L,float)
    e=float(np.max(abs(pm-target)));h=float(np.max(abs(He-targetH)))
    assert abs(estZ/float(Z)-1)<.03 and e<.015 and h<.02
    return dict(weights=w,Z=str(Z),Z_QMC=estZ,stress_exact=[str(v) for v in p],stress_QMC=pm.tolist(),stress_maxerror=e,
                log_H_exact=matrix_list(L),log_H_QMC=He.tolist(),log_H_maxerror=h,T=str(t),ZT=str(Z*t))
def weighted_plane():
    x,y,t=s.symbols('x y t',positive=True)
    es=[(0,1,x),(1,2,y),(2,3,x),(3,0,y)]
    P=0
    for pi in permutations(range(4)):
        term=1
        for r in (1,2,3):
            S=set(pi[:r]);term/=2*sum(w for i,j,w in es if (i in S)!=(j in S))
        P+=term
    assert s.cancel(P-(x*x+3*x*y+y*y)/(2*x*y*(x+y)**3))==0
    p=s.cancel(P.subs({x:1+t,y:1-t}))
    assert s.diff(s.log(p),t,2).subs(t,0)==s.Rational(8,5)
    return dict(weighted_history=s.factor(P).__str__(),series=str(s.series(p,t,0,5)),log_shape_curvature='8/5',
                leading_M_helicity_coefficient='4 Z_plane K^4')
def clt_countercontrol():
    # Exact covariance of the actual L1 height process; independent replicas
    # converge to Gaussian with THIS covariance, not an assumed Laplacian inverse.
    x=s.symbols('x');rows=[]
    for vec in ([1,1,1,1,1,1],[1,0,0,0,0,-1],[1,-1,0,0,-1,1]):
        zn=0;zz=s.zeros(3)
        for p in permutations(range(4)):
            b=[]
            for r in range(1,4):
                S=set(p[:r]);c=[int((i in S)!=(j in S)) for i,j in E]
                b.append(sum(c[i]*(1+x*vec[i]) for i in range(6)))
            l=s.Matrix([1/z for z in b]);weight=1/s.prod(b)
            R=s.Matrix([[int(p.index(i)>=r)-int(p.index(0)>=r) for r in range(1,4)] for i in range(1,4)])
            zn+=weight;zz+=weight*R*(l*l.T+s.diag(*[y*y for y in l]))*R.T
        zn=s.cancel(zn);zz=zz.applyfunc(s.cancel);S=(zz/zn).applyfunc(s.cancel)
        S0=S.subs(x,0);AA=S0.inv()*s.diff(S,x).subs(x,0)
        ld1=s.trace(AA);ld2=s.trace(S0.inv()*s.diff(S,x,2).subs(x,0)-AA*AA)
        f2=ld1**2/4-ld2/2;eig=f2/sum(i*i for i in vec)
        rows.append(dict(direction=vec,covariance=matrix_list(S0),logdet_1=str(ld1),logdet_2=str(ld2),Hessian_over_F_eigenvalue=str(eig)))
    assert [r['Hessian_over_F_eigenvalue'] for r in rows]==['1','-4588/21609','-3737/38416']
    return dict(rows=rows,metric_shear_standard='18352/21609',metric_shear_other='3737/4802',
                note='CLT covariance determinant not ADM; quadratic primitive gives determinant exactly')
if __name__=='__main__':
    a=local();b=chamber_proof();print('chamber proof:',b['positive_terms'],flush=True)
    ex=[rank_scores(n) for n in range(3,13)]
    for x in ex[1:]:
        y=fast_rank_scores(x['n'])
        assert abs(y['ratio_standard']-x['ratio_standard'])<1e-10 and abs(y['ratio_other']-x['ratio_other'])<1e-10
    fast=[fast_rank_scores(n) for n in (16,32,64,128,256,512,1024,2048)]
    limit=dict(standard=4-math.pi**2/3,other=2*math.pi**2/3-6,
               anisotropy=(4-math.pi**2/3)/(2*math.pi**2/3-6))
    assert abs(fast[-1]['ratio_standard']-limit['standard'])<.003 and abs(fast[-1]['ratio_other']-limit['other'])<.003
    stress=[qmc_stress(w) for w in ([1]*6,[1,2,3,4,5,6],[2,1,4,1,2,4])]
    z=dict(status='PASS',local=a,global_chamber=b,exact_simplex=ex,large_simplex=fast,limit=limit,stress=stress,weighted_plane=weighted_plane(),clt_countercontrol=clt_countercontrol())
    Path(__file__).with_suffix('.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
