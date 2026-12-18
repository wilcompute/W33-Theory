"""Constructive inverse for two independent complex Higgs vectors."""
import json
from pathlib import Path
from itertools import permutations
import numpy as np
from scipy.linalg import null_space
from numpy.polynomial import Polynomial as P

def bil(v,M,w):
    return sum(v[i]*w[j]*M[i,j] for i in range(3) for j in range(3))

def solve(a,b,V):
    U=np.diag(a)
    D=V.conj()@np.diag(b)@V.conj().T
    p=[P([1,0,-1]),P([1j,0,1j]),P([0,2])]
    p=[v/np.sqrt(m) for v,m in zip(p,a)]
    unit=lambda x:x/np.linalg.norm(x)
    for s in bil(p,D,p).roots():
        v=unit(np.array([q(s) for q in p]))
        W=null_space(v.conj()[None,:])
        w=[P(row) for row in W]
        r=bil(w,U,w)*bil(v,D,w)-bil(w,D,w)*bil(v,U,w)
        for t in r.roots():
            q=unit(W@[1,t])
            B=np.column_stack((v,q))
            B=np.column_stack((B,null_space(B.conj().T)))
            A=np.array([B.T@M@B for M in [U,D]])
            z=A[:,0,1]
            if min(abs(z))<1e-10:continue
            e=A[:,1,1][abs(z).argmax()]/z[abs(z).argmax()]
            L=np.stack([A[:,1,2],A[:,0,2],z],axis=1)
            par=np.linalg.lstsq(L,A[:,2,2],rcond=None)[0]
            n=null_space(L)
            if n.shape!=(3,1):continue
            d,h,c=[P(row) for row in np.column_stack((par,n))]
            G=c+h*d/2+e*d*d/4
            for lam in [0,*G.roots()]:
                d0=d(lam)
                f=h(lam)+e*d0
                g=c(lam)+2*f*d0-e*d0*d0
                T=np.zeros((3,3,3),complex)
                for indices,value in zip(['012','022','112','122','222'],[1,d0,e,f,g]):
                    for perm in permutations(indices):T[tuple(map(int,perm))]=value
                y=L[:,1]-d0*z
                H=np.stack([L[:,0]-e*y-f*z,y,z],axis=1)
                mats=np.array([T@x for x in H])
                err=np.linalg.norm(mats-A)
                if err>1e-8:continue
                Q,R=[np.linalg.svd(M)[2].conj().T[:,::-1] for M in mats]
                C=Q.conj().T@R
                J=lambda V:float((V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()).imag)
                yield dict(error=err,Gamma=abs(g-1.5*d0*f+.75*e*d0*d0),
                           mixing_error=np.linalg.norm(abs(C)-abs(V)),J=J(C),J_error=abs(J(C)-J(V)),
                           parameters=[d0,e,f,g],frame=B.tolist(),scales=np.linalg.norm(H,axis=1).tolist(),
                           directions=[unit(x).tolist() for x in H])

def mixing(x,y,z,delta):
    a,b,c=np.sqrt(1-np.square([x,y,z]))
    r=z*np.exp(1j*delta)
    return np.array([[1,0,0],[0,b,y],[0,-y,b]])@np.array([[c,0,r.conjugate()],[0,1,0],[-r,0,c]])@np.array([[a,x,0],[-x,a,0],[0,0,1]])

def run():
    rng=np.random.default_rng(17)
    out={}
    for name,a,b,V in [('quark_like',[1e-5,.004,1],[.001,.02,1],mixing(.225,.041,.0036,1.2)),
                       ('lepton_like',[.00029,.059,1],[.03,.175,1],mixing(.55,.75,.15,3.9))]+[
                       (str(i),np.sort(rng.uniform(.01,1,3)),np.sort(rng.uniform(.01,1,3)),
                        np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]) for i in range(100)]:
        rows=list(solve(a,b,V))
        assert min(t['Gamma'] for t in rows)<1e-8 and max(t['Gamma'] for t in rows)>1e-5
        best=[min((t for t in rows if test(t['Gamma'])),key=lambda x:x['mixing_error']) for test in
              (lambda x:x<1e-8,lambda x:x>1e-5)]
        assert max(t['mixing_error']+t['J_error'] for t in best)<1e-7
        out[name]=dict(solutions=len(rows),max_error=max(t['error'] for t in best))
        if not name.isnumeric():out[name].update(a=a,b=b,V=V.tolist(),witnesses=best)
    return out
if __name__=='__main__':
    out=run()
    for name in ['quark_like','lepton_like']:
        print([(r['Gamma'],r['J'],r['mixing_error']) for r in out[name]['witnesses']])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2,default=lambda z:[z.real,z.imag])+'\n')
