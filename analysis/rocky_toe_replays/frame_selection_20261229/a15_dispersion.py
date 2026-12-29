"""Exact acoustic anisotropy of weighted A15, with controlled finite-k checks."""
import itertools, json
import sympy as s
import numpy as np
A=np.array([(0,0,0),(2,2,2),(1,2,0),(3,2,0),(0,1,2),(0,3,2),(2,0,1),(2,0,3)],dtype=int)
B=[]
for i,j in itertools.product(range(8),repeat=2):
    for g in itertools.product([-1,0,1],repeat=3):
        d=A[j]+4*np.array(g)-A[i];q=int(d@d)
        if 0<q<.65**2*16:B.append((i,j,tuple(int(z) for z in d),q))
a,b,c=s.symbols('a b c',positive=True)
ws={4:a,5:b,6:c}
I=s.eye(8);u=s.ones(8,1);P=u*u.T/8
L0=s.zeros(8)
for i,j,d,q in B:L0[i,i]+=ws[q];L0[i,j]-=ws[q]
spectrum=str(L0.charpoly().as_expr().factor())
def coeff(v,m):
    M=s.zeros(8)
    for i,j,d,q in B:
        h=s.Rational(sum(x*y for x,y in zip(v,d)),4)
        if m==0:M[i,i]+=ws[q];M[i,j]-=ws[q]
        else:M[i,j]-=ws[q]*(s.I*h)**m/s.factorial(m)
    return M
# inverse on nonuniform complement
G=(L0+P).inv()-P
def series(v):
    L=[coeff(v,j) for j in range(7)]
    assert L[1]*u==s.zeros(8,1)
    vec=[u];lam=[0]
    for n in range(1,7):
        z=sum((L[j]*vec[n-j] for j in range(1,n+1)),s.zeros(8,1))
        ln=s.factor((u.T*z)[0]/8)
        lam.append(ln)
        w=sum((lam[j]*vec[n-j] for j in range(1,n+1)),s.zeros(8,1))-z
        vec.append((G*w).applyfunc(s.factor))
        assert n%2==0 or ln==0
    return lam

def group_check():
    positions=set(map(tuple,A));cnt=0
    for p in itertools.permutations(range(3)):
        for sg in itertools.product([-1,1],repeat=3):
            x=A[:,p]*np.array(sg)
            assert any(set(map(tuple,(x+np.array(t))%4))==positions for t in itertools.product(range(4),repeat=3))
            cnt+=1
    return cnt

def shells():
    groups={}
    for g in itertools.product(range(-2,3),repeat=3):
        if any(g):groups.setdefault(tuple(sorted(map(abs,g))),[]).append(g)
    return groups

def shell_coef(D,v,n):
    return s.Rational((-1)**(n//2+1),s.factorial(n)*sum(x*x for x in v)**(n//2))*sum(sum(x*y for x,y in zip(v,g))**n for g in D)

def band(k,weights,extra):
    H=np.zeros((8,8),complex)
    for i,j,d,q in B:
        w=weights[q];H[i,i]+=w;H[i,j]-=w*np.exp(1j*np.dot(k,d)/4)
    l=sum(float(w)*sum(1-np.cos(np.dot(k,g)) for g in gs) for gs,w in extra)
    return np.linalg.eigvalsh(H)[0]+l

def main():
    ds=[(1,0,0),(1,1,0),(1,1,1)]
    out=[series(v) for v in ds]
    coeffs=[[s.factor(row[n]/sum(x*x for x in v)**(n//2)) for n in [2,4,6]] for v,row in zip(ds,out)]
    h2=s.factor((a+5*b+6*c)/16)
    assert all(x[0]==h2 for x in coeffs)
    x,y,z=coeffs
    quart=s.factor(x[1]-y[1])
    assert s.factor(quart+(3*a*a-2*a*b-6*a*c+2*b*b+6*b*c)/(1536*(b+3*c)))==0
    assert s.factor(x[1]-z[1]-s.Rational(4,3)*quart)==0
    subc=(3*a*a-2*a+2)/(6*(a-1))
    corner=s.factor((x[2]-z[2]).subs(b,1).subs(c,subc))
    ref=-(36*a**4+18*a**3-227*a**2+320*a-90)/(1658880*a*a*(a-1))
    assert s.factor(corner-ref)==0
    xx=s.symbols('x')
    assert all(v>0 for v in s.Poly(s.expand((36*a**4+18*a**3-227*a**2+320*a-90).subs(a,1+xx)),xx).all_coeffs())
    # Any fourth-order isotropic positive shell weights require a>b since c/b=(3(a/b)^2-2(a/b)+2)/(6(a/b-1)).
    tuned={a:2,b:1,c:s.Rational(5,3)}
    assert quart.subs(tuned)==0
    # Scalar Bravais translation edges on every basis site, positive exact LP certificate.
    groups=shells();keys=list(groups)
    M=s.Matrix([[shell_coef(groups[k],ds[0],n)-shell_coef(groups[k],ds[i],n) for k in keys] for n,i in [(4,1),(6,1),(6,2)]])
    un={a:1,b:1,c:1}
    rhs=-s.Matrix([quart,x[2]-y[2],x[2]-z[2]]).subs(un)
    chosen=[(0,2,2),(0,1,2),(1,1,1)]
    weights=[s.Rational(57,5242880),s.Rational(571,655360),s.Rational(2359,655360)]
    wvec=s.Matrix([weights[chosen.index(k)] if k in chosen else 0 for k in keys])
    deg=s.Matrix([len(groups[k]) for k in keys]);dual=s.Matrix([s.Rational(477,5),-s.Rational(876,5),s.Rational(4617,10)])
    assert M*wvec==rhs and all(t>=0 for t in deg-M.T*dual)
    assert (deg.T*wvec)[0]==(dual.T*rhs)[0]==s.Rational(65323,1310720)
    repaired=[[s.factor(coeffs[i][j].subs(un)+sum(w*shell_coef(groups[k],ds[i],n) for k,w in zip(chosen,weights))) for j,n in enumerate([2,4,6])] for i in range(3)]
    assert repaired[0]==repaired[1]==repaired[2]
    # Actual Bloch eigenvalues, 96 random directions and axes; compare equal/tuned/repaired.
    rng=np.random.default_rng(13139)
    U=rng.normal(size=(96,3));U/=np.linalg.norm(U,axis=1)[:,None]
    dirs=np.concatenate([np.array(ds)/np.linalg.norm(ds,axis=1)[:,None],U])
    extras=[(groups[k],w) for k,w in zip(chosen,weights)]
    tests=[]
    for name,ww,ex,co in [('equal',{4:1,5:1,6:1},[],[[v.subs(un) for v in row] for row in coeffs]),('tuned',{4:2,5:1,6:5/3},[],[[v.subs(tuned) for v in row] for row in coeffs]),('repaired',{4:1,5:1,6:1},extras,repaired)]:
        for k in [.05,.1,.2,.4,.8]:
            vals=np.array([band(k*v,ww,ex) for v in dirs])
            speeds=np.sqrt(vals)/k
            errs=[abs(vals[i]-sum(float(cc)*k**n for cc,n in zip(co[i],[2,4,6]))) for i in range(3)]
            assert max(errs)<.0005*k**8+1e-11
            tests.append(dict(model=name,k=k,spread=float((max(speeds)-min(speeds))/speeds[0]),axis_speed=float(speeds[0]),max_taylor_residual=max(errs)))
    print(json.dumps(dict(signed_permutations=group_check(),directed_bonds=len(B),shell_counts={str(q):sum(x[-1]==q for x in B) for q in ws},optical_charpoly=spectrum,directions=ds,coefficients=[[str(v) for v in row] for row in coeffs],quartic_axis_face=str(quart),quartic_zero_discriminant='-5*b**2-12*b*c+9*c**2',sextic_corner_on_quartic_zero=str(corner),added_shells=[dict(representative=k,weight=str(w),count=len(groups[k])) for k,w in zip(chosen,weights)],dual_certificate=str(dual),min_total_added_weight=str((deg.T*wvec)[0]),repaired_coefficients=[str(v) for v in repaired[0]],matrix_evaluations=len(tests)*len(dirs),tests=tests),indent=2))
if __name__=='__main__':main()
