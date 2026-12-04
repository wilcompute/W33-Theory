"""Directed adaptive q=6 gap on reduced x/y toron periods and Bloch blocks."""
from collections import Counter
import sys
import numpy as np
from native_gap_roundoff import make_basis,phase,positive,up,us,um,U,ma,w,iv
def setup(sign):
    model,maps,eeS=make_basis()
    D0=np.kron(np.eye(8),model[:12,:12])
    terms=[]
    for x in range(2):
        for y in range(4):
            for mu,(e,(a,b)) in enumerate(zip(w.vol,maps)):
                s,t=w.ed[e]
                X,Y=((x+1)%2,y) if mu==0 else (x,(y+1)%4) if mu==1 else (x,y)
                i=12*(x*4+y)+2*w.bi[s];j=12*(X*4+Y)+2*w.bi[t]
                flux=-6*y/8 if mu==0 else 3*x if mu==1 and y==3 else 0
                sgn=sign if mu==0 and x==1 else 1
                terms.append((mu,i,j,flux,a*sgn,b*sgn))
    dmax=ma(D0)
    def D(c):
        A=D0.copy();err=0.
        for mu,i,j,flux,a,b in terms:
            t,et=phase(flux+c[mu]/(4 if mu!=2 else 1))
            A[i:i+2,j:j+2]+=a*t;A[j:j+2,i:i+2]+=b*t.conjugate()
            err=max(err,us(um(42,et),um(32*U,us(42,dmax))))
        return A,us(eeS,um(2,err))
    return D

def run(target,sign):
    A=setup(sign)
    drift=[um(up(iv.pi.b),x) for x in (10.5,10.5,42)]
    # Toron shifts by π in x or y act by magnetic unitary conjugation in the full model.
    todo=[((0.,0.,0.),(.5,.5,1.))]
    count=0;maxerr=0.;nd=Counter()
    while todo:
        c,h=todo.pop()
        d=[um(t,k) for t,k in zip(drift,h)]
        e=positive(*A(c),us(target,max(d)))
        count+=1
        if e is not None:
            maxerr=max(maxerr,e);nd[h]+=1
        else:
            v=np.argmax(d);h1=list(h);h1[v]/=2
            assert h1[v]>2**-20, (c,h)
            for s in (-1,1):
                c1=list(c);c1[v]+=s*h1[v];todo.append((tuple(c1),tuple(h1)))
        if count%1000==0:print('progress',sign,count,flush=True)
    print('CERTIFIED',target,sign,count,sum(nd.values()),maxerr,flush=True)
if __name__=='__main__':
    run(float(sys.argv[1]),int(sys.argv[2]))
