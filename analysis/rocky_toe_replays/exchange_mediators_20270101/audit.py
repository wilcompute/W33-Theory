"""Recompute both winding conventions, and audit a low energy R filter."""
import json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
rows=json.loads((p.parent/'exchange_tests_20270101/phase.json').read_text())['rows']
def weights(q,old):
    z=np.exp(2j*np.pi*q/5)
    return float(np.real((1-z)*(1-(z if old else z.conjugate()))))
def rank(q,r,s,c,old):
    blocks=[]
    for k,h in enumerate((r,s)):
        e=np.eye(3)[k]
        v=(-h-q)%5
        m=np.outer(e,e)
        if sum(t==0 for t in (h,q,v))==1:
            m+=c*weights(q or h,old)*(np.eye(3) if h==0 else np.outer(np.ones(3),e) if q==0 else np.outer(e,np.ones(3)))
        blocks.append(m)
    return int(np.linalg.matrix_rank(np.hstack(blocks),tol=1e-8))
out=[]
for old in (True,False):
    for c in (.01,.5,1.,2.):
        good=[r for r in rows if rank(r[3],r[1],r[2],c,old)==3 and rank(r[4],r[1],r[2],c,old)==2]
        assert len(good)==80 and all(r[0]==16 for r in good)
        for x in (1,2,3,4):
            a,b=[c*weights(j,old) for j in (x,2*x)]
            e,f,g=np.eye(3)
            T=np.c_[np.outer(e,e)+a*np.eye(3),np.outer(f,f)]
            M=np.c_[np.outer(e,e),np.outer(f,f)+a*np.outer(np.ones(3),f)]
            L=np.array([0,-a,1+a])
            assert np.allclose(L@M,0)
            Y=np.diag(L)+b*np.eye(3)
            D=np.diag(g+b)@np.diag([1,(1+a**-2)**(-.5),1])
            assert [np.linalg.matrix_rank(z) for z in (T,M,Y,D)]==[3,2,3,3]
            out.append(dict(old=old,c=c,x=x,a=a,b=b,det=float(np.linalg.det(Y))))
bad=1/(-weights(1,True))
assert rank(1,0,1,bad,True)<3
# Exactly which minima can carry matched heights in Life 0.189?
survivors=[r for r in good if set(r[1:3])<={0,1,2}]
assert len(survivors)==40
# low-energy component charges, not a universal multiplet symmetry
charges=dict(Q=1,u=1,d=1,L=1,E=1,Hu=0,Hd=0,T=0,Tbar=2,N=0)
ops=['Q u Hu','Q d Hd','L E Hd','L Hu L Hu','L Hu','L L E','Q L d','u d d','Q Q Q L','u u d E','Hu Hd','T Tbar','T Q Q','Tbar Q L','Tbar u d']
allowed={op:sum(charges[x] for x in op.split())%4==2 for op in ops}
assert {op for op in ops if allowed[op]}==set(ops[:4]+ops[11:13])
print('matched',len(survivors),'exception',bad,'ops',allowed)
(p/'audit.json').write_text(json.dumps(dict(checks=out,exception=bad,matched=len(survivors),operators=allowed),indent=1)+'\n')
