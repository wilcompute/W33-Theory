"""Cubic Einstein Gamma-Gamma test on staggered Cartesian grid, exact Fraction witnesses."""
from fractions import Fraction as F
from itertools import product, permutations
from math import sin, cos
from random import Random
import sys
I=range(4)
half=F(1,2)
sign=(-1,1,1,1)
eta={(i,i):sign[i] for i in I}

def parity(i):
    p=set()
    for v in i: p.symmetric_difference_update({v})
    return p

def multiplier(c,ix):
    p=1
    for j in parity(ix): p*=c[j]
    return p

def pure(q,v):return {(i,j):q[i]*v[j]+q[j]*v[i] for i,j in product(I,repeat=2)}

def prep(q,c,h):
    H={(i,j):h[i,j]*multiplier(c,(i,j)) for i,j in product(I,repeat=2)}
    C={(a,b,d): (q[b]*h[a,d]+q[d]*h[a,b]-q[a]*h[b,d])*multiplier(c,(a,b,d))*half
      for a,b,d in product(I,repeat=3)}
    return H,C

def B(C,D,g0,g1,g2):
    return sum(u*v*w*(C[a,m,s]*D[b,n,r]-C[a,m,n]*D[b,r,s])
       for ((m,n),u),((r,a),v),((s,b),w) in product(g0.items(),g1.items(),g2.items()) if u*v*w)

def vertex(prepared):
    total=0
    for i,j,k in permutations(range(3)):
        h,C0=prepared[i]; C,D=prepared[j][1],prepared[k][1]
        raised={(a,b):sign[a]*sign[b]*x for (a,b),x in h.items() if x}
        tr=sum(h[i,i]*sign[i] for i in I)
        total+=(tr*half)*B(C,D,eta,eta,eta)
        total-=B(C,D,raised,eta,eta)+B(C,D,eta,raised,eta)+B(C,D,eta,eta,raised)
    return total

def centered(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def modes_exact(t1,t2):
    u=[centered(x) for x in t1];v=[centered(x) for x in t2]
    w=[(a*c-b*d,-a*d-b*c) for (a,b),(c,d) in zip(u,v)]
    return (u,v,w)
def modes_float(ks): return [[(cos(x/2),sin(x/2)) for x in k] for k in ks]
def trial(modes,vs,order,hard=None):
    data=[]
    for j,(q,v) in enumerate(zip(modes,vs)):
        if order==4:
            co=[c*(1+s*s/2) for c,s in q]
            qm=[2*s*(1+s*s/6) for c,s in q]
        else:
            co,qm=[c for c,s in q],[2*s for c,s in q]
        pol=pure(qm,v) if hard is None or j==2 else hard[j]
        data.append(prep(qm,co,pol))
    return vertex(data)
def run():
    # Every half-angle sine/cosine, gauge matrix and vertex is exactly rational.
    q=modes_exact([F(0),F(1,4),F(0),F(1,5)],[F(0),F(1,6),F(1,3),F(0)])
    vs=[(1,1,0,0),(0,0,1,0),(0,1,0,1)]
    for order in (2,4):
        result=trial(q,vs,order); print("exact witness",order,result,float(result)); assert result
    k1=(0.,.79,-.37,.61);k2=(0.,.28,.49,-.21);k3=tuple(-u-v for u,v in zip(k1,k2))
    ks=[k1,k2,k3]
    for h in (.4,.2,.1,.05,.025):
        pp=[[h*x for x in k] for k in ks]
        base=trial(modes_float(pp),vs,2)/h**5
        imp=trial(modes_float(pp),vs,4)/h**5
        continuum=vertex([prep(q,[1.]*4,pure(q,v)) for q,v in zip(pp,vs)])/h**5
        assert abs(continuum)<1e-12
        print("normalized defect",h,base,imp,continuum)
    h1={(i,j):int(i==j==2)-int(i==j==3) for i,j in product(I,repeat=2)}
    h2={(i,j):int(i==j==1)-int(i==j==3) for i,j in product(I,repeat=2)}
    for (a,b) in ((F(1,6),F(1,5)),(F(1,10),F(1,7)),(F(2,7),F(1,8))):
        waves=modes_exact([a,a,F(0),F(0)],[b,F(0),b,F(0)])
        # Orthogonal axial null hard modes: q_0=q_axis, no TT temporal/longitudinal component.
        res=[]
        for order in (2,4):
            # Pick two independent pure gauge directions, use formula exact in a,b.
            rr=[trial(waves,[None,None,v],order,[h1,h2]) for v in [[1,0,0,0],[0,1,0,0]]]
            res.append(rr)
            assert any(rr)
        ps,rs=4*__import__('math').atan(float(a)),4*__import__('math').atan(float(b))
        q1=(ps,ps,0.,0.); q2=(rs,0.,rs,0.); q3=tuple(-x-y for x,y in zip(q1,q2))
        contin=vertex([prep(q1,[1]*4,h1),prep(q2,[1]*4,h2),prep(q3,[1]*4,pure(q3,[0,1,0,0]))])
        assert abs(contin)<1e-13
        qg=[2*z[1] for z in waves[2]]
        xi=[qg[1],qg[0],0,0]
        assert -qg[0]*xi[0]+qg[1]*xi[1]==0
        transverse=trial(waves,[None,None,xi],2,[h1,h2])
        assert transverse
        print('TT hard pairs (a,b)',a,b,'second-order',res[0], 'improved floats',list(map(float,res[1])),'continuum',contin)
        print('   exact transverse gauge polarization residual',transverse,float(transverse))
    rng=Random(841)
    nonzero=0
    for n in range(12):
        p=[F(0),*[F(rng.randint(-4,4),13) for _ in range(3)]]
        z=[F(0),*[F(rng.randint(-4,4),13) for _ in range(3)]]
        v=[[rng.choice((-1,1)) for _ in I] for i in range(3)]
        w=trial(modes_exact(p,z),v,2)
        nonzero+=bool(w)
    print("exact additional held-out witnesses nonzero",nonzero,"out of 12")
    assert nonzero>=8
if __name__=='__main__':run()
