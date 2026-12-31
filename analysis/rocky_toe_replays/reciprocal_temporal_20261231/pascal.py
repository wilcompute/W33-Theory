"""Repeated conserving Pascal interface, temporal correlations, calibration."""
from itertools import product,permutations,combinations
from collections import Counter,defaultdict
from math import comb,cos,pi,log,sqrt
from fractions import Fraction as F
import numpy as np
from scipy.linalg import toeplitz,eigvalsh
import json

def p(t,k): return comb(2*t,t+k)/4**t if abs(k)<=t else 0.
def spectrum():
    rows=[]
    for t in [1,2,4,8,16,32,64,128,256]:
        for L in [1,2,3,5,9,17,33,65,129]:
            W=toeplitz([p(t,k) for k in range(L)])
            lam=float(eigvalsh(W,subset_by_index=[L-1,L-1])[0])
            lo=cos(pi/(2*(L+1)))**(2*t)
            hi=min(1,L*p(t,0),1-.5*(1-cos(pi/(4*L))**(2*t)))
            assert lo-2e-12<=lam<=hi+2e-12
            if L==1 or L in [5,17,65,129] and t in [8,32,128,256]:
                rows.append(dict(t=t,L=L,retention=lam,lower=lo,upper=hi))
    return rows

def direct_histories():
    checks=0; maxres=0
    for t in range(1,9):
        hist=list(product((0,1),repeat=t));ct=np.array([sum(a) for a in hist])
        for L in [1,2,4,6]:
            c=np.sin(pi*(np.arange(L)+1)/(L+1));c/=np.linalg.norm(c)
            maps=[]
            # Per arm t-charge buffer, pair inventory B=t+L-1.
            B=t+L-1
            for route,count in zip(hist,ct):
                vals={}
                for x,amp in enumerate(c):
                    a=(t+x,t+L-1-x);b=(B-a[0],B-a[1])
                    for j in route:
                        aa,bb=list(a),list(b);aa[j]-=1;bb[j]+=1
                        assert min(aa)>=0 and tuple(aa[i]+bb[i] for i in range(2))==(B,B)
                        a,b=tuple(aa),tuple(bb);checks+=1
                    vals[a,b]=amp
                maps.append(vals)
            gramval=sum(sum(np.conjugate(v)*V.get(key,0) for key,v in U.items()) for U in maps for V in maps)
            exact=c@toeplitz([comb(2*t,t+k) if k<=t else 0 for k in range(L)])@c
            maxres=max(maxres,abs(gramval-exact)/4**t)
            assert abs(gramval-exact)<1e-8
    return dict(checks=checks,residual=maxres)

def calibration():
    rows=[]
    for m in [1,2,3,4,6,8,12,16,24,32,48]:
        t=2*m;norm=0.;opt=0.;estimate=0.
        # Each local parity result has a commuting Kraus (I + sigma exp(-i phi) S)/2.
        # Outcomes of m x and m y probes grouped by their plus counts.
        ps=[]
        for phase in [0.,pi/2]:
            group=[]
            plus=np.array([.5,.5*np.exp(-1j*phase)])
            minus=np.array([.5,-.5*np.exp(-1j*phase)])
            for a in range(m+1):
                c=np.array([1.+0j])
                for j in range(m):c=np.convolve(c,plus if j<a else minus)
                group.append(c)
            ps.append(group)
        for a,b in product(range(m+1),repeat=2):
            c=np.convolve(ps[0][a],ps[1][b]); mult=comb(m,a)*comb(m,b)
            prob=float(np.vdot(c,c).real)
            # unnormalized posterior first moment, same as retained shift overlap.
            mu=np.vdot(c[1:],c[:-1])
            v=complex(2*a/m-1,2*b/m-1)
            unit=v/abs(v) if v else 1.
            norm+=mult*prob; opt+=mult*abs(mu); estimate+=mult*(mu*np.conjugate(unit)).real
        assert abs(norm-1)<5e-12 and estimate>=1-4/t-1e-12 and opt>=estimate-1e-12
        rows.append(dict(t=t,probability_sum=norm,average_optimal_overlap=opt,average_sample_mean_overlap=estimate,
                         proven_lower_bound=max(-1,1-4/t)))
    # favorable parity postselection and all Bell successes for a number-state battery
    herald=[]
    for t in [1,2,3,4,8,16,32,64,128]:
        c=np.array([comb(t,j) for j in range(t+1)],float);norm=np.linalg.norm(c);c/=norm
        eta=float(np.vdot(c[1:],c[:-1]).real)
        assert abs(eta-t/(t+1))<1e-12
        assert abs(norm**2/comb(2*t,t)-1)<1e-12
        herald.append(dict(t=t,probability=comb(2*t,t)/4**t,eta=eta,
                           next_success_numerator=4-2/(t+1),
                           unobserved_battery_purity=comb(2*t,t)/4**t))
    return dict(deterministic=rows,herald=herald)
def w33():
    pts=[]
    for v in product(range(3),repeat=4):
        if any(v) and next(x for x in v if x)!=2:pts.append(v)
    assert len(pts)==40
    def comm(a,b):return (a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%3==0
    A=np.array([[int(i!=j and comm(a,b)) for j,b in enumerate(pts)] for i,a in enumerate(pts)])
    assert np.all(A.sum(axis=1)==12)
    B=np.ones((40,40),dtype=int)-np.eye(40,dtype=int)-A
    out=[]
    for C,qden in [(A,4),(B,6)]:
        H=C+np.eye(40,dtype=int)*qden
        assert np.linalg.eigvalsh(H)[0]>=-1e-10
        pairs=int(np.sum(C)//2);tri=int(np.trace(C@C@C)//6)
        direct=[]
        for t in [1,2,3]:
            # Enumerate all words, and every distinct permutation of each.
            total=0
            for r in product(range(40),repeat=t):
                for s in set(permutations(r)):
                    total+=int(np.prod([H[i,j] for i,j in zip(r,s)]))
            direct.append(F(total,qden**t))
        expected=[F(40),F(40**2)+F(2*pairs,qden*qden),F(40**3)+F(6*40*pairs,qden*qden)+F(12*tri,qden**3)]
        assert direct==expected
        out.append(dict(edges=pairs,triangles=tri,denominator=qden,normalized_pair_weight=str(F(pairs,qden*qden)),
                        numerators=list(map(str,direct)),minimum_gram_eigenvalue=float(np.linalg.eigvalsh(H/qden)[0])))
    return out
if __name__=='__main__':
    print(json.dumps(dict(spectral=spectrum(),history=direct_histories(),calibration=calibration(),W33=w33(),
                          all_assertions_passed=True),indent=2))
