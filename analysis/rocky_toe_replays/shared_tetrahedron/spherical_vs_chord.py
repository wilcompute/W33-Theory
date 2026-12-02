"""Same root-independent vertex displacement, spherical and flat Regge comparators."""
from itertools import combinations
import numpy as np
I=tuple(range(6))
simp=[tuple(x for x in I if x!=i) for i in I]
hinges=list(combinations(I,3))
V0=(np.eye(6)-np.ones((6,6))/6)*np.sqrt(6/5)
u=V0[2]
w=V0[3]-np.dot(V0[3],u)*u
w/=np.linalg.norm(w)

def angle(n,i,j):
    return np.arccos(np.clip(-n[i,j]/np.sqrt(n[i,i]*n[j,j]),-1,1))
def sq_area(d,t):
    i,j,k=t; a,b,c=d[i,j],d[i,k],d[j,k]; z=(a+b-c)/2
    return np.sqrt(a*b-z*z)/2
def area_dot(d,dp,t):
    i,j,k=t; a,b,c=d[i,j],d[i,k],d[j,k]; aa,bb,cc=dp[i,j],dp[i,k],dp[j,k]
    z=(a+b-c)/2; zp=(aa+bb-cc)/2
    return (aa*b+a*bb-2*z*zp)/(8*sq_area(d,t))
def flatG(d,cell):
    a=cell[0];b=list(cell[1:]);return (d[a,b][:,None]+d[a,b][None,:]-d[np.ix_(b,b)])/2
def measure(t,lam):
    V=V0.copy(); VV=np.zeros_like(V)
    V[2]=np.cos(t)*u+np.sin(t)*w
    VV[2]=-np.sin(t)*u+np.cos(t)*w
    gram=V@V.T
    gdot=VV@V.T+V@VV.T
    d=2-2*gram;dp=-2*gdot
    for j in range(6):
        d[j,j]=dp[j,j]=0.
    N=np.vstack((-np.ones((1,4)),np.eye(4)))
    areas={x:sq_area(d,x) for x in hinges}
    flatdef={x:2*np.pi for x in hinges};spdef=flatdef.copy()
    volume=0;voldot=0
    for s in simp:
        M=flatG(d,s);Mp=flatG(dp,s)
        vol=np.sqrt(np.linalg.det(M))/24
        volume+=vol;voldot+=np.trace(np.linalg.solve(M,Mp))*vol/2
        eu=N@np.linalg.solve(M,N.T)
        sp=np.linalg.inv(gram[np.ix_(s,s)])
        for h in combinations(s,3):
            i,j=[s.index(x) for x in s if x not in h]
            flatdef[h]-=angle(eu,i,j)
            spdef[h]-=angle(sp,i,j)
    part=sum(flatdef[h]*areas[h] for h in hinges)
    rate=sum(flatdef[h]*area_dot(d,dp,h) for h in hinges)-lam*voldot
    _,sv,qq=np.linalg.svd(V.T)
    bary=qq[-1,:]/sum(qq[-1,:])
    return dict(action=part-lam*volume,dS=rate,part=part,volume=volume,
             spherical_deficit=max(map(abs,spdef.values())), min_origin_bary=min(bary),
             chord_deficit_range=(min(flatdef.values()),max(flatdef.values())),
             shared_sq_23=d[2,3])
a=measure(0,0)
lam=a['part']/(2*a['volume']) # makes every edge stationary at regular shape by symmetry and scaling
print('stationary chord lambda',lam)
for t in (0,.025,.05,.1,.2):
    z=measure(t,lam);eps=1e-5
    ds=(measure(t+eps,lam)['action']-measure(t-eps,lam)['action'])/(2*eps)
    print(t,z,'FD',ds)
    assert z['spherical_deficit']<1e-12 and z['min_origin_bary']>0
    assert abs(ds-z['dS'])<2e-8
    if t:assert abs(z['dS'])>1e-2
