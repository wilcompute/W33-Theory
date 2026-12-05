"""Exact mask moment bounds, then joint flag/state spectra with qutrit replacement."""
from itertools import product
from fractions import Fraction as F
from math import log
import json
MASKS=list(product((0,1),repeat=3)); F3=range(3)
RHO=(F(1,2),F(1,3),F(1,6)); SIGMA=(F(1,3),)*3
def multipliers(p,q,t):
    shell=(1-3*p+3*q-t,3*p-6*q+3*t,3*q-3*t,t)
    assert min(shell)>=0 and sum(shell)==1
    return sum(shell[2:])
def output_prior(rho,law,eps):
    eig={}
    for f in MASKS:
        for u,v,k in product(F3,repeat=3):
            eigen=F(0); x=(0,u,v)
            for a,weight in zip(MASKS,law):
                live=[j for j in range(3) if a[j]]
                d=sum(b!=c for b,c in zip(f,a))
                flag=eps**d*(1-eps)**(3-d)
                if len(live)<2: val=F(1,27)
                elif len(live)==2:
                    i,j=live; secret=(x[j]-x[i])*pow(j-i,-1,3)%3
                    val=rho[secret]/9
                else: val=rho[u] if v==2*u%3 and k==0 else F(0)
                eigen+=weight*flag*val
            eig[f,u,v,k]=eigen
    assert sum(eig.values())==1
    return eig
def R(a,b):
    assert all(b[k]>0 for k,x in a.items() if x)
    return sum(float(x)*log(float(x/b[k])) for k,x in a.items() if x)
def main():
    for p_num in range(13):
      p=F(p_num,12)
      for j in range(13):
        q=F(j,12)
        lo,hi=max(0,2*q-p),min(q,1-3*p+3*q)
        if lo<=hi:
          for t in (lo,hi):
            assert multipliers(p,q,t)==3*q-2*t
    p,q=F(1,2),F(1,4)
    laws={name:[F(int(sum(a)%2==z),4) for a in MASKS] for z,name in enumerate(['even','odd'])}
    for law in laws.values():
        for i in range(3):assert sum(w*a[i] for w,a in zip(law,MASKS))==p
        for i,j in ((0,1),(0,2),(1,2)):assert sum(w*a[i]*a[j] for w,a in zip(law,MASKS))==q
    d=sum(float(a)*log(float(a/b)) for a,b in zip(RHO,SIGMA))
    out={}
    for name,law in laws.items():
        vals={}
        for eps in (F(0),F(1,100),F(1,20),F(1,10),F(1,4),F(1,2)):
            score=R(output_prior(RHO,law,eps),output_prior(SIGMA,law,eps))/d
            vals[str(eps)]=score
        assert abs(vals['0']-sum(w for a,w in zip(MASKS,law) if sum(a)>=2))<1e-13
        assert all(x>=y-1e-14 for x,y in zip(vals.values(),list(vals.values())[1:]))
        out[name]=vals
    return dict(single_share_p=str(p),all_pair_live_probability=str(q),relative_entropy_logical_nats=d,replacement_output_relative_entropy_fraction=out)
if __name__=='__main__':print(json.dumps(main(),indent=2))
