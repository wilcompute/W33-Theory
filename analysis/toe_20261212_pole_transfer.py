"""Exact pole-resolved transfer along the spin-deformed strong Spin11 family.
Uses the audited predecessor's integer construction; source anchors fail closed."""
import inspect, textwrap, json
from fractions import Fraction as F
from pathlib import Path
import toe_20261212_spin11_induced as old
import numpy as np
from itertools import product
from scipy.linalg import eigh_tridiagonal
def extract():
    src=inspect.getsource(old.run)
    a=src.index('    den=lcm(*(b*gap')
    b=src.index('    # Transform O_N')
    c=src.index('    # Check vector and 120')
    e=src.index('    # Normal order in the physical')
    f=src.index('    # Full Fock-space gap')
    # Each Gram projector contributes linearly to the quartic operator.
    part=src[b:c]+src[e:f]
    part=part.replace('X=mul(mul(U.conj().T,chi),U);den*=3680','X=mul(mul(U.conj().T,chi),U);den=db*3680')
    part=part.replace('coefden=4*29**2*den','coefden=4*den')
    part=part.replace('+F(256,29**3)','')
    # q-linear cancellation holds pole by pole if charge conjugation preserved.
    assert 'assert 64*n2+2*n1+10*kcoef==0' in part
    body=src[:a]+'''    def reduce_one(chi,db):
'''+textwrap.indent(part,'    ')+'''        return inv
    return [(row,reduce_one(B,db)) for row,(B,db,gap) in zip(rows,terms)]
'''
    body=body.replace('def run():','def pole_terms():',1)
    ns=dict(vars(old));exec(compile(body,'<audited pole extraction>','exec'),ns)
    return ns['pole_terms']()
def run():
    terms=extract()
    keys=['constant','C12_minus_C10','q_squared','spin_SU2_Casimir','quartet']
    def transfer(lam):
        E=F(29)+F(3,4)*lam
        ans={k:sum(F(inv[k])/(F(row['energy_gap'])+lam*(2 if row['B5_form'] in (3,4) else 0)) for row,inv in terms)/E**2 for k in keys}
        ans['constant']+=F(256)/E**3
        g=-ans['C12_minus_C10']
        assert g>0
        return ans, [ans['q_squared']/g,ans['quartet']/g,ans['spin_SU2_Casimir']/g]
    prev=dict(zip(keys,['54449956/71209416915','-821045/20214286092','117876929/3133214344260','-110941/18576369630','1241/65959630']))
    prev['spin_C12_maxima']=['144','285/2','140','273/2','132','253/2','120','225/2','104','189/2','84','145/2','60','93/2','32','33/2','0']
    ans,shape=transfer(F(0))
    assert all(ans[k]==F(prev[k]) for k in keys),(ans,prev)
    # Conservative comparison bounds: ground rank8 D5 singlet ladder,
    # all other sectors bounded by previous exact spin-resolved C12 maxima.
    maxima=list(map(F,prev['spin_C12_maxima']))
    def bound(beta,eps,eta):
        def evals(c,offset,j):
            q=np.arange(-8+offset,8.001,2.)
            diag=beta*q*q-c+eta*(j/2)*(j/2+1)
            off=abs(eps)*np.sqrt(np.maximum(0,c-q[:-1]**2-10*q[:-1])*np.maximum(0,c-q[1:]**2+10*q[1:]))
            return eigh_tridiagonal(diag,off,eigvals_only=True)
        g=evals(144,0,0);others=[g[1]]
        for j,c in enumerate(maxima):
            c=float(c if j else 140)-(11.25 if j%2 else 0)
            for off in ((.5,1.5) if j%2 else (0.,1.)):others.append(evals(c,off,j)[0])
        return float(min(others)-g[0])
    scan=[]
    for lam in map(F,[-4,-2,-1,0,1,2,4,8,16,32]):
        # negative spin deformations only if comparator bound positive.
        basegap=bound(1,.5,float(lam))
        if basegap<=0:continue
        a,sh=transfer(lam);gap=bound(*map(float,sh))
        scan.append(dict(input_spin=str(lam),bath_gap_comparator=basegap,output_shape=list(map(float,sh)),
            output_gap_comparator=gap,output_scale=float(-a['C12_minus_C10'])))
    # A projected iteration: reset beta,epsilon to strong-point values after
    # every step. This is NOT iteration of the unrestricted map.
    lam=F(0);it=[]
    for _ in range(12):
        a,sh=transfer(lam);nxt=sh[2]
        it.append(dict(input_spin=float(lam),output_shape=list(map(float,sh)),projected_residual=float(nxt-lam)))
        lam=F(round(float(nxt)*10**9),10**9)
    import sympy as sp
    from math import comb
    x=sp.symbols('x')
    num=sum(sp.Rational(inv['spin_SU2_Casimir'])/(row['energy_gap']+2*x*int(row['B5_form'] in (3,4))) for row,inv in terms)
    den=-sum(sp.Rational(inv['C12_minus_C10'])/(row['energy_gap']+2*x*int(row['B5_form'] in (3,4))) for row,inv in terms)
    fun=sp.cancel(num/den)
    # Prove positivity on x in [-1,0] by positive Bernstein coefficients
    # of numerator and denominator after substituting x=-u.
    def positive(f):
        n,d=sp.fraction(sp.cancel(f.subs(x,-x)))
        def bern(p):
            p=sp.Poly(p,x);N=p.degree()
            return [sum(p.nth(k)*sp.Rational(comb(j,k),comb(N,k)) for k in range(j+1)) for j in range(N+1)]
        a,b=bern(n),bern(d)
        return (min(a)>0 and min(b)>0) or (max(a)<0 and max(b)<0)
    assert positive(fun+1) and positive(-fun)
    assert positive(sp.Rational(1,20)-sp.diff(fun,x)) and positive(sp.Rational(1,20)+sp.diff(fun,x))
    # Verify every input bath on [-1,0] retains its exact rank8 singlet
    # ground, using rational Sylvester/Sturm signs at energy -267.
    def sturm(c,off,j,cut):
        q=[F(-8)+off+2*k for k in range(9) if F(-8)+off+2*k<=8]
        diag=[v*v-c-F(j,2)*(F(j,2)+1)-cut for v in q]
        bs=[F(1,4)*max(0,c-v*v-10*v)*max(0,c-w*w+10*w) for v,w in zip(q,q[1:])]
        n=0;prev=F(1);cur=diag[0];assert cur
        n+=cur<0
        for i in range(1,len(q)):
            if bs[i-1]==0:prev,cur=F(1),diag[i];assert cur;n+=cur<0
            else:
                nxt=diag[i]*cur-bs[i-1]*prev;assert nxt
                n+=nxt*cur<0;prev,cur=cur,nxt
        return n
    assert sturm(F(144),F(0),0,F(-267))==1
    for j,c in enumerate(maxima):
        c=(c if j else F(140))-(F(45,4) if j%2 else 0)
        for off in ((F(1,2),F(3,2)) if j%2 else (F(0),F(1))):
            assert sturm(c,off,j,F(-267))==0
    # Output gap uniformly remains positive by Bernstein enclosure and
    # Weyl bound relative to the exact prior H4 normalized gap.
    limits=[F(1,2000),F(1,1000),F(41,1000)]
    for k,lim in zip(['q_squared','quartet','spin_SU2_Casimir'],limits):
        f=sp.cancel(sum(sp.Rational(inv[k])/(row['energy_gap']+2*x*int(row['B5_form'] in (3,4))) for row,inv in terms)/den)
        v=f.subs(x,0)
        assert positive(sp.Rational(lim)-f+v) and positive(sp.Rational(lim)+f-v)
    norm=64*limits[0]+304*limits[1]+72*limits[2]
    uniform=F(61196862625,8589934592)-2*norm
    assert uniform>F(1,2)
    cert=dict(interval=[-1,0],input_gap_lower='5',uniform_output_normalized_gap_lower=str(uniform),shape_deviation_bounds=list(map(str,limits)),contraction_bound='1/20',map_rational=str(fun),fixed_point_numeric=it[-1]['output_shape'][2],
        derivative_numeric=float(sp.diff(fun,x).subs(x,it[-1]['output_shape'][2])))
    return dict(projected_contraction_certificate=cert,pole_terms=terms,scan=scan,projected_iteration=it,scope='exact rational transfer for H=-2(C11-C10)+lambda S², numerical comparison gaps; projected spin-only iteration resets beta and epsilon, not full RG')
if __name__=='__main__':print(json.dumps(run(),indent=2))
