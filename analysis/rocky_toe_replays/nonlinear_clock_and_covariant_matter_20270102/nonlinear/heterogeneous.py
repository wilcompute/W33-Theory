"""Heterogeneous independent clocks: exact response and optimized readiness bound."""
import itertools,math,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from product_beta import build

def direct(n,ks,js,x,y):
    Q=np.array([[1.]]);g=np.array([1.]);E=np.array([0.]);O=np.array([1.]);V=np.array([1.]);L=None
    for k,j in zip(ks,js):
        H,Z,L=build(n,k);w,W=np.linalg.eigh(H);Q=np.kron(Q,W);g=np.kron(g,np.ones(len(H))/np.sqrt(len(H)))
        E=(E[:,None]+j*w[None,:]).ravel();O=np.kron(O,Z[:,x]);V=np.kron(V,Z[:,y])
    E[0]=np.inf;P=math.prod(k/n for k in ks);Oc=O-P;Vc=V-P
    def R(v):return Q@((Q.T@v)/E)
    w1=R(Vc*g)
    return float(w1@(Oc*w1)+2*(Oc*g)@R(Vc*w1)),L

def ordered(n,ks,js,x,y,L):
    ev,U=np.linalg.eigh(L);sites=[x,y,y];pairs=[(0,1),(0,2),(1,2)];pp={q:i for i,q in enumerate(pairs)}
    def mask(a,b):return 1<<pp[tuple(sorted((a,b)))]
    total=0.
    for order in itertools.permutations(range(3)):
        pos={j:i for i,j in enumerate(order)};layers=[]
        for k,J in zip(ks,js):
            p=k/n;c=k*(n-k)/(n*(n-1));d=k*(n-k)*(n-2*k)/(n*(n-1)*(n-2))
            terms=[(0.,0.,0,p**3)]
            def pair(a,b,coef,tag=None):
                u,v=sorted((pos[a],pos[b]));m=mask(a,b)if tag is None else tag
                for i in range(1,n):
                    f=coef*U[sites[a],i]*U[sites[b],i]
                    if abs(f)>1e-18:terms.append((J*ev[i] if u==0 else 0.,J*ev[i] if v==2 else 0.,m,f))
            for a,b in pairs:pair(a,b,p*c)
            a,b,h=order;tag=mask(a,b)|mask(b,h)
            if abs(d)>1e-18:
                for i,j in itertools.product(range(1,n),repeat=2):
                    f=d*U[sites[a],i]*U[sites[b],i]*U[sites[b],j]*U[sites[h],j]
                    if abs(f)>1e-18:terms.append((J*ev[i],J*ev[j],tag,f))
                pair(a,h,-d/n,tag)
            layers.append(terms)
        for row in itertools.product(*layers):
            m=0
            for t in row:m|=t[2]
            if m.bit_count()<2:continue
            a=sum(t[0]for t in row);b=sum(t[1]for t in row)
            assert a>0 and b>0
            total+=math.prod(t[3]for t in row)/(a*b)
    return total/2.

def main():
    checks=[]
    for n,ks in [(4,(1,2)),(4,(1,3)),(4,(1,2,3)),(4,(3,2,2)),(6,(1,3)),(6,(2,5))]:
        for js in [(1.,2.,.5)[:len(ks)],(.7,1.3,3.)[:len(ks)]]:
            for x,y in [(0,0),(0,1),(0,n//2)]:
                ex,L=direct(n,ks,js,x,y);pr=ordered(n,ks,js,x,y,L)
                assert abs(ex-pr)<1e-8
                checks.append(dict(n=n,ks=ks,rates=js,x=x,y=y,resolvent=ex,ordered=pr,error=abs(ex-pr)))
    rng=np.random.default_rng(13206);count=0;gap=0.;opt=0.
    for r in (1,2,3,4,8,16,32,64):
        for it in range(128):
            p=[F(int(k),100)for k in rng.integers(1,100,size=r)]
            J=[F(int(k),13)for k in rng.integers(1,100,size=r)]
            a=[(1-x)/(x*j)for x,j in zip(p,J)];w=[x/sum(a)for x in a]
            B=sum(w[i]*w[j]for i in range(r)for j in range(i+1,r))+sum(x*x*(1-2*y)/(4*(1-y))for x,y in zip(w,p))
            b=1-sum(x*x/(4*(1-y))for x,y in zip(w,p))
            assert b==F(1,2)+B
            S=sum(1-x for x in p);assert b<=1-1/(4*S)
            # Equality is attained at J_i proportional to 1/p_i.
            ao=[1-x for x in p];wo=[x/S for x in ao]
            bo=1-sum(x*x/(4*(1-y))for x,y in zip(wo,p))
            assert bo==1-1/(4*S)
            lp=sum(math.log(float(x))for x in p);bound=-1/(4*float(1-b))
            assert lp<=bound+1e-12
            gap=max(gap,float(bo-b));opt=max(opt,lp-bound);count+=1
    out=dict(finite_ordered_checks=checks,exact_rational_rate_filling_tests=count,max_improvement_from_rate_optimization=gap,max_bound_violation=max(0.,opt),scope='Independent heterogeneous layers with common cubic graph, positive swap rates, fixed external product source. Conditional far-field static lapse; not physical GR.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS heterogeneous exact cumulants and optimized readiness bound',len(checks),count)
if __name__=='__main__':main()
