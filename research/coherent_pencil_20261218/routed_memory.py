"""Pair-erasure decoder with two or three flags, shared outages and explicit SUM costs."""
from encoded_route import *
from math import comb
def circuits():
    for i,x in itertools.product(range(3),repeat=2):
        a,b,c=x,i,0
        c=(c+a)%3;c=(c-b)%3;b=(b+a)%3
        code=(a,b,c)
        assert code==(x,(x+i)%3,(x+2*i)%3)
        for j,k in itertools.permutations(range(3),2):
            u,v=code[j],code[k]
            u=(u+v)%3;v=(v+u)%3
            assert (-u%3,(j-k)*v%3)==(code[3-j-k],i)
def channel(p,f,m,rho):
    # Shared all-success/all-loss Bernoulli with probability rho. Otherwise iid.
    # f=false loss for a good pair, m=missed loss for a bad pair.
    success=accept=0.
    for good in itertools.product(range(2),repeat=3):
        n=sum(good)
        prob=(1-rho)*p**n*(1-p)**(3-n)+rho*(p*(n==3)+(1-p)*(n==0))
        for flags in itertools.product(range(2),repeat=3):
            if sum(flags)<2:continue
            q=prob
            for a,b in zip(good,flags):
                e=1-f if a else m
                q*=e if b else 1-e
            accept+=q
            if all(good[j] for j in np.flatnonzero(flags)[:2]):success+=q
    return success,accept
def budget():
    circuits();out=[]
    for a in main()['rows']:
        if a['passes']:continue
        p=a['pair']
        assert abs(channel(p,0,0,0)[0]-majority(p))<1e-12
        for rho,f,m in [(0,0,0),(.25,.005,.01),(.8,.005,.01)]:
            q,h=channel(p,f,m,rho)
            raw=a['source_good']*p
            for g in [p,.99,.999,1.]:
                # Stop on first failed encoding SUM. Decode only when enough flags.
                attempts=sum(g**k for k in range(6))+g**6*(3+h*sum(g**k for k in range(4)))
                out.append(dict(C=a['C'],sigma=a['sigma'],p=p,rho=rho,false_loss=f,miss=m,
                    correct=q,accepted=h,conditional_bad_flag=1-q/h,sum_success=g,raw=raw,
                    encoded=a['source_good']*q*g**10,break_even=(p/q)**.1,
                    gates_per_herald=attempts,extra_photons_per_herald=4))
    # With g=p and perfect flags, no interior gain: p^9 majority(p) < 1.
    return out
if __name__=='__main__':print(json.dumps(budget(),indent=2))
