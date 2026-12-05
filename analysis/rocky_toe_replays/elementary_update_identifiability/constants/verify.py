"""Rational replays for compact spectral and common-basis flavor controls."""
from fractions import Fraction as F
from itertools import product
import json
from math import pi, sin, sqrt, fsum


def Q(alpha, t, n, m):
    return alpha * (n - t*m)**2 + F(m*m, 4)/alpha


def flux():
    count = 0
    cases = []
    for alpha, t in product((F(1, 100), F(2, 7), F(1, 2), F(7, 3)),
                            (F(0), F(1, 7), F(-3, 8))):
        y = 1/(2*alpha)
        norm2 = t*t+y*y
        at, tt = norm2*alpha, -t/norm2
        for n,m in product(range(-9,10),repeat=2):
            en = Q(alpha,t,n,m)
            assert en == Q(alpha,t+1,n+m,m)
            assert en == Q(at,tt,-m,n)
            count += 2
        q10, q01, q11 = Q(alpha,t,1,0), Q(alpha,t,0,1), Q(alpha,t,1,1)
        split = q11-Q(alpha,t,1,-1)
        assert 4*q10*q01-(q11-q10-q01)**2 == 1
        assert (1+split**2/4)/(4*q10) == q01
        cases.append([str(x) for x in (alpha,t,at,tt,q10,split,q01)])
    return dict(exact_relabelling_checks=count,
                columns="alpha,t,S(alpha),S(t),Q10,signed_split,Q01", examples=cases)


def modular(radius):
    n, ymin2, ymax2 = 0, None, F(0)
    traces = {}
    for a,d in product(range(-radius,radius+1),repeat=2):
        trace=a+d
        if abs(trace)>=2:
            continue
        for c in range(-radius,radius+1):
            if not c or (a*d-1) % c or abs((a*d-1)//c) > radius:
                continue
            y2 = F(4-trace*trace, 4*c*c)
            assert y2<=1
            ymax2=max(ymax2,y2)
            ymin2=y2 if ymin2 is None else min(ymin2,y2)
            traces[trace]=traces.get(trace,0)+1
            n+=1
    assert ymax2==1
    return dict(entry_radius=radius, elliptic_matrices=n, imag2_min=str(ymin2),
                imag2_max=str(ymax2), traces=traces)


def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))


def trace(A):
    return A[0][0]+A[1][1]


def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def flavor():
    a,b,c,d=1,9,4,16
    U=((a,0),(0,b))
    D=((c,0),(0,d))
    x0=a*c+b*d
    x1=a*d+b*c
    out=[]
    for q in (F(0),F(1,11),F(1,3),F(1,2),F(2,3),F(1)):
        cos,sin = (1-q*q)/(1+q*q), 2*q/(1+q*q)
        V=((cos,-sin),(sin,cos))
        Vt=((cos,sin),(-sin,cos))
        W=mm(mm(V,D),Vt)
        assert trace(W)==c+d and det(W)==c*d
        A,B=mm(U,W),mm(W,U)
        C=tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
        x=trace(A)
        cp=-trace(mm(C,C))/2
        assert x==x0+(x1-x0)*sin*sin
        assert cp==(x0-x)*(x-x1)
        out.append([str(v) for v in (sin*sin,x,cp)])
    return dict(up_spectrum=[a,b],down_spectrum=[c,d],columns="mixing_squared,X,C",
                examples=out)


def singer():
    out = []
    for N, axes in ((40, (1,4,13)), (364, (1,6,237)), (3280, (1,1096,2647))):
        ds = [4*fsum(sin(pi*k*a/N)**2 for a in axes) for k in range(1,N)]
        rs = [fsum(4*sin(pi*k*a/N)**2/d for k,d in enumerate(ds,1))/N for a in axes]
        unit_r = rs[0]
        assert abs(fsum(rs) - (N-1)/N) < 1e-12
        for g2 in (0.03125, 0.47, 1.0, 12.0, 40.0):
            assert max(abs(sqrt(g2*(d/g2))-sqrt(d)) for d in ds) < 1e-14
        out.append(dict(sites=N, axes=axes, lowest_frequency=sqrt(min(ds)),
                        coulomb_ratio_per_g2=unit_r/2,
                        directional_mean_per_g2_exact=str(F(N-1,6*N)),
                        pair_energy_g2_one=unit_r/2, pair_energy_g2_four=2*unit_r))
    return out


if __name__ == '__main__':
    print(json.dumps(dict(flux=flux(), modular=modular(128), flavor=flavor(), singer=singer()),indent=2))
