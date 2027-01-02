"""Exact ordered three-point exclusion kernels and arbitrary-filling product lapse."""
import numpy as np,json,itertools,math
from pathlib import Path
from product_beta import build

def direct(n,k,r,x,y):
    H,Z,L=build(n,k);d=len(H);p=k/n
    w,W=np.linalg.eigh(H);Q=np.array([[1.]]);g=np.array([1.])
    for _ in range(r):Q=np.kron(Q,W);g=np.kron(g,np.ones(d)/np.sqrt(d))
    E=np.array([sum(w[i]for i in m)for m in itertools.product(range(d),repeat=r)]);E[0]=np.inf
    def R(v):return Q@((Q.T@v)/E)
    O=np.array([1.]);V=np.array([1.])
    for _ in range(r):O=np.kron(O,Z[:,x]);V=np.kron(V,Z[:,y])
    Oc=O-p**r;Vc=V-p**r;w1=R(Vc*g)
    return float(w1@(Oc*w1)+2*(Oc*g)@R(Vc*w1)),L

def ordered(n,k,r,x,y,L):
    ev,U=np.linalg.eigh(L);p=k/n;c=k*(n-k)/(n*(n-1));d=k*(n-k)*(n-2*k)/(n*(n-1)*(n-2));sites=[x,y,y]
    pairs=[(0,1),(0,2),(1,2)]
    pospair={q:i for i,q in enumerate(pairs)}
    def mask(a,b):return 1<<pospair[tuple(sorted((a,b)))]
    total=0.
    for order in itertools.permutations(range(3)):
        pos={j:i for i,j in enumerate(order)}
        terms=[(0.,0.,0,p**3)]
        def addpair(a,b,coef,tag=None):
            u,v=sorted((pos[a],pos[b]));m=mask(a,b)if tag is None else tag
            for j in range(1,n):
                f=coef*U[sites[a],j]*U[sites[b],j]
                if abs(f)>1e-18:terms.append((ev[j] if u==0 else 0.,ev[j] if v==2 else 0.,m,f))
        for a,b in pairs:addpair(a,b,p*c)
        a,b,h=order;tag=mask(a,b)|mask(b,h)
        if abs(d)>1e-18:
            # Markov conditional earlier and later expectations at the midpoint.
            for i,j in itertools.product(range(1,n),repeat=2):
                f=d*U[sites[a],i]*U[sites[b],i]*U[sites[b],j]*U[sites[h],j]
                if abs(f)>1e-18:terms.append((ev[i],ev[j],tag,f))
            addpair(a,h,-d/n,tag)
        # Exact connected expansion of independent layer product: every three
        # time vertex must lie in the same connected graph.
        for row in itertools.product(terms,repeat=r):
            m=0
            for t in row:m|=t[2]
            if m.bit_count()<2:continue
            a=sum(t[0]for t in row);b=sum(t[1]for t in row);f=math.prod(t[3]for t in row)
            assert a>0 and b>0
            total+=f/(a*b)
    return total/2.

def main():
    checks=[]
    for n in (4,6):
      for k in (1,n//2,n-1):
       for r in (1,2,3) if n==4 else (1,2):
        for x,y in ((0,0),(0,1),(0,n//2)):
            ex,L=direct(n,k,r,x,y);pred=ordered(n,k,r,x,y,L)
            assert abs(ex-pred)<1e-8,(n,k,r,x,y,ex,pred)
            checks.append(dict(n=n,k=k,layers=r,x=x,y=y,exact=ex,ordered=pred,error=abs(ex-pred)))
    rows=[]
    from fractions import Fraction as F
    for p in (F(1,10),F(1,4),F(1,2),F(3,4),F(9,10)):
      c=p*(1-p);d=c*(1-2*p)
      for r in (1,2,4,16,64):
        R=F(r)
        cal=F(1,2)+(R-1)/(2*R)+p*d/(4*R*c*c)
        assert cal==1-1/(4*R*(1-p))
        rows.append(dict(p=str(p),layers=r,conditional_beta=str(cal),float_beta=float(cal),star_term=str((R-1)/(2*R)),triple_term=str(p*d/(4*R*c*c))))
    # p^r <= exp[-r(1-p)] = exp[-1/(4(1-beta))]. Work in logs
    # to avoid underflow; this is exact from -log p >= 1-p.
    trade=[]
    for row in rows:
        p=float(F(row['p']));r=row['layers'];bd=-r*(1-p);lp=r*math.log(p)
        assert lp<=bd+1e-12
        trade.append(dict(p=row['p'],layers=r,log_readiness=lp,log_upper=bd,beta=row['float_beta']))
    targets=[dict(beta=b,log_readiness_upper=-1/(4*(1-b)),log10_readiness_upper=-1/(4*(1-b)*math.log(10))) for b in (.9,.99,.999,.9999)]
    out=dict(finite_ordered_checks=checks,static_far_beta=rows,readiness_tradeoff=trade,target_bounds=targets,scope='Ordered exact finite expansion including general filling third cumulant; far-field beta at fixed external readiness source after source monopole renormalization.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS general-filling ordered cumulant and finite-depth beta falsifier',len(checks))
if __name__=='__main__':main()
