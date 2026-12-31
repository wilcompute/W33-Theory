"""Exact layered common-cone criteria and finite-frequency Bloch tests."""
import json, itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq

def means(v,f):
    return sum(x*y for x,y in zip(v,f))
def calc(rows):
    # each row (fraction, a,b,c,N), all fractions
    f,a,b,c,N=map(list,zip(*rows))
    W=(1/means([n/u for n,u in zip(N,a)],f),means([v/n for v,n in zip(b,N)],f),means([v/n for v,n in zip(c,N)],f))
    B=(1/means([1/(n*u) for n,u in zip(N,a)],f),means([n*v for n,v in zip(N,b)],f),means([n*v for n,v in zip(N,c)],f))
    K=means([u*v*w/n for u,v,w,n in zip(a,b,c,N)],f)
    D=W[0]*W[1]*W[2]
    scalar=tuple(t/K for t in B)
    maxwell=tuple(t/D for t in W)
    ratios=tuple(s/m for s,m in zip(scalar,maxwell))
    weights=[q/(n*u) for q,n,u in zip(f,N,a)]
    total=sum(weights); weights=[v/total for v in weights]
    Y=[u*w for u,w in zip(a,c)]; Z=[u*v for u,v in zip(a,b)]; U=[n*n for n in N]
    def cov(x,y):return means([u*v for u,v in zip(x,y)],weights)-means(x,weights)*means(y,weights)
    covs=[cov(Y,Z),cov(U,Y),cov(U,Z)]
    assert ratios[0]==means(Y,weights)*means(Z,weights)/means([y*z for y,z in zip(Y,Z)],weights)
    assert (ratios==(F(1),)*3)==(covs==[F(0)]*3)
    return dict(scalar=scalar,maxwell=maxwell,ratios=ratios,covariances=covs)

def to_rows(features):
    # (row fraction, a,Y,Z,N); ensures positive metric
    return [(f,a,z/a,y/a,N) for f,a,y,z,N in features]

def encode(d):
    if isinstance(d,F):return str(d)
    if isinstance(d,dict):return {k:encode(v) for k,v in d.items()}
    if isinstance(d,(list,tuple)):return [encode(v) for v in d]
    return d

def transfer(rows,omega,photon=False):
    A=np.eye(2)
    for f,a,b,c,N in rows:
        p=N/c if photon else N*a
        r=b/N if photon else a*b*c/N
        p,r,d=map(float,(p,r,f)); q=omega*np.sqrt(r/p)
        if omega==0: T=np.array([[1,d/p],[0,1]])
        else:T=np.array([[np.cos(q*d),np.sin(q*d)/(p*q)],[-p*q*np.sin(q*d),np.cos(q*d)]])
        A=T@A
    return np.trace(A)/2
def omega(rows,k,v,photon=False):
    # tiny-k root in lowest band, v predicted from static homogenization
    return brentq(lambda w:transfer(rows,w,photon)-np.cos(k),k*v*.7,k*v*1.3,xtol=1e-14)
def exact_band(rows, photon=False):
    # Matrix polynomial in tau=omega^2, exact through degree 2.
    A=[np.array([[F(1),F(0)],[F(0),F(1)]],dtype=object),np.zeros((2,2),dtype=object),np.zeros((2,2),dtype=object)]
    for f,a,b,c,N in rows:
        p=N/c if photon else N*a
        r=b/N if photon else a*b*c/N
        d=f
        T=[np.array([[F(1),d/p],[F(0),F(1)]],dtype=object),
           np.array([[-d*d*r/(2*p),-d**3*r/(6*p*p)],[-d*r,-d*d*r/(2*p)]],dtype=object),
           np.array([[d**4*r*r/(24*p*p),d**5*r*r/(120*p**3)],[d**3*r*r/(6*p),d**4*r*r/(24*p*p)]],dtype=object)]
        A=[sum((T[j]@A[i-j] for j in range(i+1)),np.zeros((2,2),dtype=object)) for i in range(3)]
    assert np.trace(A[0])/2==1
    C=-F(1)/(np.trace(A[1]))
    D=(np.trace(A[2])/2*C*C-F(1,24))/(-np.trace(A[1])/2)
    return dict(speed_squared=C,k4_coefficient=D)

def dynamic(rows):
    a=calc(rows); vs=float(a['scalar'][0])**.5; vm=float(a['maxwell'][0])**.5
    sc=exact_band(rows); em=exact_band(rows,True)
    assert sc['speed_squared']==a['scalar'][0] and em['speed_squared']==a['maxwell'][0]
    out=[]
    for k in [.1,.05,.02,.01]:
        s=omega(rows,k,vs); m=omega(rows,k,vm,True)
        out.append(dict(k=k,scalar_speed=s/k,maxwell_speed=m/k,ratio=(s/m)**2))
    assert abs(out[-1]['scalar_speed']-vs)<1e-4
    assert abs(out[-1]['maxwell_speed']-vm)<1e-4
    return dict(roots=out,exact_scalar=sc,exact_maxwell=em)

def general_checks():
    # Full SPD laminate with shear: A=[[a,v^T],[v,C]], T=a*(C-vv^T/a).
    import random
    rng=random.Random(412)
    def outer(v):return np.outer(v,v)
    def det2(t):return t[0,0]*t[1,1]-t[0,1]*t[1,0]
    for _ in range(300):
        # arbitrary shear, rational positive definite tangential blocks
        rows=[]
        for i in range(3):
            a,N=F(rng.randint(1,4)),F(rng.randint(1,4))
            v=np.array([F(rng.randint(-4,4)),F(rng.randint(-4,4))],dtype=object)
            x,y,z=map(F,[rng.randint(1,4),rng.randint(-4,4),rng.randint(1,4)])
            T=np.array([[x*x,x*y],[x*y,y*y+z*z]],dtype=object)
            C=(T+outer(v))/a
            rows.append((a,N,v,C,T))
        av=lambda xs:sum(xs)/3
        def homog(mul):
            ax=1/av([1/(mul(N)*a) for a,N,v,C,T in rows])
            m=av([v/a for a,N,v,C,T in rows])
            sh=av([mul(N)*(C-outer(v)/a) for a,N,v,C,T in rows])
            return ax,m,sh
        wx,m,W=homog(lambda N:1/N); bx,m2,B=homog(lambda N:N)
        K=av([det2(T)/(N*a) for a,N,v,C,T in rows]); detW=wx*det2(W)
        q=av([1/(N*a) for a,N,v,C,T in rows])
        E=lambda xs:av([u/(N*a) for u,(a,N,v,C,T) in zip(xs,rows)])/q
        Tv=E([T for a,N,v,C,T in rows]); dt=E([det2(T) for a,N,v,C,T in rows])
        Ut=E([N*N*T for a,N,v,C,T in rows]); U=E([N*N for a,N,v,C,T in rows])
        assert bx/K/(wx/detW)==det2(Tv)/dt
        assert (bx/K==wx/detW and np.array_equal(B/K,W/detW))==(det2(Tv)==dt and np.array_equal(Ut,U*Tv))
        assert np.array_equal(m,m2)
    return 300

def run():
    # Thorough exact arithmetic for binary configurations, arbitrary weights/a/N/Y/Z.
    tested=good=0
    for f in [F(1,3),F(1,2),F(2,3)]:
        for a1,a2,Y1,Y2,Z1,Z2,N1,N2 in itertools.product(map(F,(1,2,3)),repeat=8):
            rows=to_rows([(f,a1,Y1,Z1,N1),(1-f,a2,Y2,Z2,N2)])
            r=calc(rows)
            count=sum([Y1!=Y2,Z1!=Z2,N1!=N2])
            assert (r['ratios']==(F(1),)*3)==(count<=1)
            tested+=1; good+=count<=1
    # Arbitrary positive clock lapse cannot repair isotropic spatial variation.
    iso=[]
    for n1,n2 in itertools.product(map(F,(1,2,5,10)),repeat=2):
        rows=[(F(1,2),F(1),F(1),F(1),n1),(F(1,2),F(2),F(2),F(2),n2)]
        d=calc(rows); assert d['ratios'][0]<1
        iso.append(dict(lapse=[n1,n2],ratio=d['ratios'][0]))
    # Equal weights because aN=1. Orthogonal Hadamard columns, all Y,Z,N vary.
    multi=to_rows([(F(1,4),1/F(n),F(y),F(z),F(n)) for y,z,n in [(1,2,1),(1,4,2),(3,2,2),(3,4,1)]])
    m=calc(multi); assert m['ratios']==(F(1),)*3
    # Constant Y means scalar and selected normal Maxwell ODE are exactly proportional.
    const_y=to_rows([(F(1,3),F(2),F(5),F(3),F(1)),(F(2,3),F(4),F(5),F(7),F(2))])
    common_trace_max=max(abs(transfer(const_y,omega)-transfer(const_y,omega,True)) for omega in np.linspace(0,5,101))
    assert common_trace_max<1e-12
    # Oppositely correlated tangential components reverse speed order.
    anti=to_rows([(F(1,2),F(1),F(1),F(4),F(1)),(F(1,2),F(1),F(4),F(1),F(1))])
    anti_result=calc(anti); assert anti_result['ratios'][0]>1
    # Smooth common-cone family different frequencies. aN=1, exact pairwise orthogonal cosines.
    x=np.arange(32768)*2*np.pi/32768
    Y=2+np.cos(x); Z=3+np.cos(2*x); U=4+np.cos(3*x); N=np.sqrt(U); a=1/N
    b=Z/a; c=Y/a; gxx=Y*Z*U
    W=np.array([1/np.mean(N/a),np.mean(b/N),np.mean(c/N)])
    B=np.array([1/np.mean(1/(N*a)),np.mean(N*b),np.mean(N*c)])
    C=B/np.mean(a*b*c/N); L=W/np.prod(W)
    assert np.max(np.abs(C-L))<1e-14
    # Tangential sectional curvature in the spatial metric.
    sec=-( -np.sin(x))*(-2*np.sin(2*x))/(4*Y*Z*gxx)
    assert np.max(np.abs(sec))>1e-4
    iso_rows=[(F(1,2),F(1),F(1),F(1),F(1)),(F(1,2),F(2),F(2),F(2),F(2))]
    assert exact_band(multi)['k4_coefficient']!=exact_band(multi,True)['k4_coefficient']
    return encode(dict(general_SPD_exact_cases=general_checks(),binary_exact_cases=tested,binary_equal_cones=good,
        isotropic_lapse_sweep=iso,curved_multilayer=multi,multilayer_result=m,
        anti_correlated=anti_result,constant_y_all_frequency_trace_residual=common_trace_max,smooth_curved_result=dict(scalar=C.tolist(),maxwell=L.tolist(),max_curvature=float(np.max(np.abs(sec)))),
        dynamic=dict(isotropic=dynamic(iso_rows),multilayer=dynamic(multi),anticorrelated=dynamic(anti))))
if __name__=='__main__': print(json.dumps(run(),indent=2))
