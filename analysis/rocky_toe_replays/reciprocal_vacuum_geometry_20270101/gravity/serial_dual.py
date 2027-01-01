"""Universal graph-size serial exchange determinant and source bounds.
Independent Fourier cycle quadrature and exact graph projection calculations.
Run with Python 3 + numpy, scipy, sympy. Writes same-name JSON.
"""
import itertools,math,json
from pathlib import Path
from fractions import Fraction
import numpy as np
import sympy as sp
from scipy.special import gammaln,logsumexp
from numpy.polynomial.hermite import hermgauss

HERE=Path(__file__).resolve().parent

def incidence(n,edges):
    B=np.zeros((n,len(edges)),int)
    for e,(u,v) in enumerate(edges):
        B[u,e]=1; B[v,e]=-1
    return B[:-1]

def exact_cycle(n,edges,z):
    B=sp.Matrix(incidence(n,edges).tolist())
    W=sp.diag(*[sp.Rational(x) for x in z])
    L=B*W*B.T
    # weighted diagonals and squared off-diagonals do not require radicals
    D=B.T*L.inv()*B
    d=[1-W[i,i]*D[i,i] for i in range(len(edges))]
    p2=sp.Matrix(len(edges),len(edges),lambda i,j:d[i]**2 if i==j else W[i,i]*W[j,j]*D[i,j]**2)
    g=len(edges)-n+1
    assert sum(d)==g and sum(p2)==g
    assert all(sum(p2.row(i))==d[i] for i in range(len(edges)))
    A=sp.Rational(3,8)*sum(x*x for x in d)
    Q=-sp.Rational(5,8)*sum(x**3 for x in d)+sp.Rational(9,16)*sum(d[i]*d[j]*p2[i,j] for i in range(len(d)) for j in range(len(d)))+sp.Rational(3,16)*sum(x*x for x in p2)
    return dict(vertices=n,edges=len(edges),cycles=g,T=str(L.det()),leverage=[str(x) for x in d],A=str(A),B=str(Q),A_float=float(A),B_float=float(Q))

def frame(n,edges,z):
    B=incidence(n,edges)
    # QR of weighted incidence transpose puts cut and cycle frames in orthogonal columns
    D=B*np.sqrt(z)
    Q=np.linalg.qr(D.T,mode='complete')[0]
    U=Q[:,n-1:]
    return B,U

_Q={}
def nodes(g,order):
    key=(g,order)
    if key not in _Q:
        x,w=hermgauss(order)
        X=np.array(list(itertools.product(x,repeat=g)),float)
        logs=np.array([sum(math.log(t)-0.5*math.log(math.pi) for t in ws) for ws in itertools.product(w,repeat=g)])
        _Q[key]=(X,logs)
    return _Q[key]

def quadrature(n,edges,z,l,order=32,source=None,derivs=False):
    B,U=frame(n,edges,z)
    g=U.shape[1]
    if not g: return 1.,np.zeros((0,0)),1.
    X,logs=nodes(g,order)
    Y=X@U.T
    logs=logs+(X*X).sum(1)-l*np.log1p(Y*Y/l).sum(1)
    logR=logsumexp(logs)
    prob=np.exp(logs-logR)
    # covariance of Fourier variables, relative to Gaussian covariance 1/2 I
    if derivs:
        cov=2*X.T@(prob[:,None]*X)
    else:
        cov=np.zeros((0,0))
    if source is None: f=1.
    else:
        b=U.T@(np.sqrt(z)*source)
        f=prob@np.cos(X@b)
    return math.exp(logR),cov,float(f)

def upper(l,g):
    return g*(.5*math.log(l)+gammaln(l-.5)-gammaln(l))
def leverage_upper(l,d):
    return sum(.5*x*math.log(l)+gammaln(l-.5*x)-gammaln(l) for x in d)

def main():
    K4=list(itertools.combinations(range(4),2))
    C7=[(i,(i+1)%7) for i in range(7)]
    theta=[(0,1),(1,2),(2,7),(0,3),(3,4),(4,7),(0,5),(5,6),(6,7)]
    fano=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    H=[(i,j+7) for j,L in enumerate(fano) for i in sorted(L)]
    cactus=[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(4,5)]
    graphs=[('tetrahedron',4,K4,[1]*6),('weighted_tetrahedron',4,K4,[1,2,3,4,5,6]),('cycle7',7,C7,[1]*7),('theta',8,theta,[1]*9),('Heawood',14,H,[1]*21),('cactus',6,cactus,[1]*7)]
    records={name:exact_cycle(n,e,z) for name,n,e,z in graphs}
    assert records['tetrahedron']['A']=='9/16'
    assert records['tetrahedron']['B']=='21/512'
    assert records['Heawood']['A']=='8/7'
    assert records['theta']['T']=='27'
    # All 28 actual optical Heawood theta networks, not just a representative.
    native_theta=0
    for i in range(7):
        for j in range(7):
            if i in fano[j]: continue
            paths=[]
            for mid,line in enumerate(fano):
                if i not in line: continue
                meet=list(line&fano[j])
                assert len(meet)==1
                paths.append((i,mid+7,meet[0],j+7))
            v=sorted(set(itertools.chain.from_iterable(paths)))
            es=[(v.index(x),v.index(y)) for path in paths for x,y in zip(path,path[1:])]
            t=exact_cycle(len(v),es,[1]*len(es))
            assert t['T']=='27' and t['A']=='1/6' and t['B']=='5/648'
            native_theta+=1
    assert native_theta==28
    rows=[]
    source_rows=[]
    # Independent integrals of transformed Fourier cycle variables; low cycle rank only.
    for name,n,e,z0 in graphs:
        z=np.array(z0,float)
        a=records[name]['A_float']; b=records[name]['B_float']
        d=np.array([float(Fraction(x)) for x in records[name]['leverage']])
        if name=='Heawood': continue
        for l in (16,32,64,128,256):
            R,cov,F=quadrature(n,e,z,l,36,derivs=True)
            R2,cov2,_=quadrature(n,e,z,l,44,derivs=True)
            res=abs(R-R2); assert res<2e-6
            logR=math.log(R2); ev=np.linalg.eigvalsh(cov2)
            assert -1e-10<=logR<=leverage_upper(l,d)+1e-10<=upper(l,len(e)-n+1)+1e-10
            assert ev.min()>=1-1e-9 and ev.max()<=l/(l-1.5)+1e-8
            if l>=128: assert abs(l*l*(logR-a/l)-b)<.03
            rows.append(dict(graph=name,ell=l,log_ratio=logR,upper=upper(l,len(e)-n+1),leverage_upper=leverage_upper(l,d),first_scaled=l*logR,second_scaled=l*l*(logR-a/l),relative_source_cov_eigenvalues=[float(v) for v in ev],quadrature_residual=res))
            # source relation: physical edge offset a_e is scaled by sqrt(ell)
            src=np.arange(len(e),dtype=float)/max(1,len(e)-1)-.5
            Bm,U=frame(n,e,z); bvec=U.T@(np.sqrt(z)*src); dp=U@bvec
            expected=-float(bvec@bvec)/4
            correction=float(np.sum(-3*d*dp**2/8+dp**4/32))
            _,_,f=quadrature(n,e,z,l,44,source=src)
            _,_,shifted=quadrature(n,e,z,l,44,source=src+Bm.T@(np.arange(n-1)/7))
            assert f>0 and abs(shifted-f)<1e-13
            if l>=128: assert abs(l*(math.log(f)-expected)-correction)<.02
            source_rows.append(dict(graph=name,ell=l,log_characteristic=math.log(f),limit=expected,first_scaled=l*(math.log(f)-expected),first_prediction=correction,gauge_residual=abs(shifted-f)))
    # Cycle exact gamma integral for all 7 serial paths: rank-one flat precision.
    cyc=[]
    for l in (1,2,3,8,16,32,64,128,256):
        R=math.exp(.5*math.log(7*l)+gammaln(7*l-.5)-gammaln(7*l))
        cov=(7*l)/(7*l-1.5)
        A=records['cycle7']['A_float']; B=records['cycle7']['B_float']
        assert 1<=R<=math.exp(upper(l,1))+1e-9
        cyc.append(dict(ell=l,ratio=R,source_cov=cov,first=l*math.log(R),second=l*l*(math.log(R)-A/l)))
    # Exact K4 finite refinement Hessian splitting in linear metric edge coordinates.
    # tree covariance in edge z coordinates at z=1: diag(p)-Pcut squared
    B0=sp.Matrix(incidence(4,K4).tolist()); L0=B0*B0.T
    Pcut=B0.T*L0.inv()*B0
    Cov=sp.diag(*[Pcut[i,i] for i in range(6)])-Pcut.multiply_elementwise(Pcut)
    HessA=sp.Rational(3,4)*Cov*Cov
    assert HessA.eigenvals()=={sp.Rational(3,64):3,sp.Rational(27,256):2,sp.S(0):1}
    baseH=-Pcut.multiply_elementwise(Pcut)
    tri=np.array([1,0,0,0,0,-1],float)/math.sqrt(2)
    dbl=np.array([1,-1,0,0,-1,1],float)/2
    for v,dv in [(tri,-.25),(dbl,-.125)]:
        assert abs(v@np.array(baseH,float)@v-dv)<1e-12
    hrows=[]
    ds=.002
    for l in (16,32,64,128,256):
        R0=quadrature(4,K4,np.ones(6),l,44)[0]
        vals=[]
        for v,H in [(tri,sp.Rational(3,64)),(dbl,sp.Rational(27,256))]:
            Rm=quadrature(4,K4,np.ones(6)-ds*v,l,44)[0]
            Rp=quadrature(4,K4,np.ones(6)+ds*v,l,44)[0]
            val=(math.log(Rp)+math.log(Rm)-2*math.log(R0))/ds**2
            vals.append(float(val))
            if l>=128: assert abs(l*val-float(H))<.005
        hrows.append(dict(ell=l,Hessian_log_R=vals,scaled=[l*v for v in vals],reconstructed_metric_Hessian=[-.25-2*vals[0],-.125-2*vals[1]]))
    # Sharp worst-case determinant scaling: chain of triangles attached by bridges.
    # Cycle-space blocks each involve exactly three independent gamma factors.
    growing=[]
    for g in (1,4,16,64,256,1024):
        for l in (4,16,64,256,1024):
            r=math.exp(.5*math.log(3*l)+gammaln(3*l-.5)-gammaln(3*l))
            logR=g*math.log(r)
            rel_cov=3*l/(3*l-1.5)
            assert 0<=logR<=upper(l,g)+1e-9
            assert 1<=rel_cov<=l/(l-1.5)+1e-12
            growing.append(dict(cycles=g,ell=l,log_ratio=logR,scaled=8*l*logR/g,source_cov=rel_cov))
    result=dict(native_theta=native_theta,growing_triangle_chain=growing,graphs=records,fourier=rows,sources=source_rows,exact_cycle=cyc,K4_Hess_A=str(HessA),K4_Hess_A_spectrum={'0':1,'3/64':3,'27/256':2},K4_refinement_Hess=hrows)
    (HERE/'serial_dual.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('PASS universal serial exchange bounds, K4 anisotropic correction; ',len(rows),'Fourier configurations;',hrows[-1])
if __name__=='__main__':main()
