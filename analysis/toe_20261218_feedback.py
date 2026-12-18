"""Ideal syndrome-conditioned Pauli rotations, with retry angles and uniform bound."""
from pathlib import Path
from math import pi,tan,atan,atan2,cos,sin,comb
import numpy as np,json
def branch(n,k,x):
    a=cos(x)**(n-k)*sin(x)**k
    b=sin(x)**(n-k)*cos(x)**k
    return comb(n,k)*(a*a+b*b),(-1)**(n//2-k)*atan2(b,a)
def policy(n,r):
    # residual modulo the Pauli frame, x is a physical rotation exponent
    return max((branch(n,k,x)[0],x,k) for k in range(n//2+1)
        for x in [atan((abs(tan(r)))**(1/(n-2*k)))*(-1)**(n//2-k)*(1 if r>0 else -1)])
def simulate(n):
    rng=np.random.default_rng(419+n)
    shots=5000
    costs=[]
    for _ in range(shots):
        r=pi/8
        for step in range(1,10001):
            p,x,target=policy(n,r)
            branches=[branch(n,k,x) for k in range(n//2+1)]
            assert abs(sum(z[0] for z in branches)-1)<1e-12
            u=rng.random()
            for k,(prob,angle) in enumerate(branches):
                u-=prob
                if u<0:break
            r=(r-angle+pi/4)%(pi/2)-pi/4
            if k==target:
                assert abs(r)<1e-12
                costs.append(step)
                break
    assert len(costs)==shots
    # For t=tan |r| in [0,1], k=0 improves as t decreases.
    # k=m improves as t increases. Evaluate on either side of a dyadic cut.
    # Maximize the conservative bound over dyadic-grid breakpoints.
    p,t=max((min(branch(n,0,atan((j/1024)**(1/n)))[0],branch(n,n//2,atan(j/1024))[0]),j/1024) for j in range(1,1025))
    return dict(n=n,guarantee=p,breakpoint=t,worst_mean=1/p,shots=shots,mean=float(np.mean(costs)),quantiles=np.quantile(costs,[.5,.9,.99]).tolist())
out=list(map(simulate,[9,11]))
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
