"""Two-dimensional analytic strip / trapezoid certificate, after Laurent-pencil reduction."""
import math,sys
import numpy as np
from scipy.linalg import lu_factor,lu_solve,schur,svdvals
from scipy.linalg.lapack import get_lapack_funcs
import wilson_wall_reference as w

def setup(q):
    w.R=2.; w.MASS=1.5;w.AMP=0.
    d,p,b,*_,xy,j=w.flatdata(q)
    # All q seam hops are unique disjoint Levi-graph endpoints.
    assert len(set(sum((list(w.ed[e]) for e in w.vol),[])))==6
    I=np.eye(len(j))
    rhs=np.column_stack((p[:,j],b[:,j]))
    def fn(x,y):
        H=d+p+b
        dif=[]
        for v,(S,T) in zip([x,y],xy):
            a=np.exp(1j*v/4)
            H=H+(a-1)*S+(1/a-1)*T
            dif.append((1j/4)*(a*S-T/a))
        lu=lu_factor(H,check_finite=False)
        R=lu_solve(lu,rhs,check_finite=False)
        A,B=np.hsplit(R[j],2)
        G=np.block([[A,-B],[A,I-B]])
        dG=[]
        for F in dif:
            X,Y=np.hsplit(-lu_solve(lu,F@R,check_finite=False)[j],2)
            dG.append(np.block([[X,-Y],[X,-Y]]))
        Z,U,k=schur(G,output='complex',sort=lambda lam:lam.real>.5,check_finite=False)
        L,K=Z[:k,:k],Z[k:,k:]; X=Z[:k,k:]
        tr=get_lapack_funcs('trsyl',(L,K))
        def ss(l,r,c):
            v,scale,info=tr(l,r,c,isgn=-1)
            assert info==0 and scale>0
            v/=scale
            return v
        Y=ss(L,K,-X)
        ds=[]
        for deltaG in dG:
            h=U.conj().T@deltaG@U
            c=h[k:,:k]
            h12=h[:k,k:]+h[:k,:k]@Y-Y@(h[k:,k:]+c@Y)
            ds.append((ss(L,K,h12),ss(K,L,-c)))
        ans=np.einsum('ij,ji->',ds[0][0],ds[1][1])-np.einsum('ij,ji->',ds[1][0],ds[0][1])
        return 2*np.pi/1j * ans
    return fn,d,p,b,xy

def gap_cover(q,goal):
    _,d,p,b,xy=setup(q)
    floor=float('inf');cnt=0; V=np.array([42/4,42/4,42])
    todo=[(np.zeros(3),np.full(3,np.pi))]
    while todo:
        c,h=todo.pop()
        z=np.exp(1j*c[2])
        D=w.Dxy(q,c[0]/q,c[1]/q)+p*z+b/z
        lo=svdvals(D,check_finite=False)[-1]-max(V*h)-1e-9
        cnt+=1
        if lo>goal:floor=min(floor,lo)
        else:
            j=np.argmax(V*h); hh=h.copy();hh[j]*=.5
            assert hh[j]>1e-8
            dd=np.zeros(3);dd[j]=hh[j]
            todo.extend([(c+dd,hh),(c-dd,hh)])
    print('SCHUR_GAP_COVER',q,cnt,floor,flush=True)
    return floor

def strip(gap,q,n):
    vr=42.; r=64+q
    best=(float('inf'),None,None,None)
    for eps in np.linspace(.025,.975,200):
        delta=4*math.log1p(eps*gap/vr)
        g=gap*(1-eps)
        M=4*math.pi*r*(1+math.sqrt(2)*vr/g)*(math.sqrt(2)*vr**2*math.exp(delta/4)/(4*g*g))**2
        rho=math.exp(-delta*n); alias=M*4*rho/(1-rho)**2
        best=min(best,(alias,delta,M,g))
    return best

def work_row(x):
    return work(x)

if __name__=='__main__':
    q,ns,g0=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
    if len(sys.argv)>4: g0=gap_cover(q,g0)
    d=4//math.gcd(4,q)
    ns=max(0,math.ceil(ns/d))
    print('strip',q,ns*d,'actual grid',ns,g0,strip(g0,q,ns*d),flush=True)
    if ns==0:sys.exit()
    f,*_=setup(q)
    vals=[]
    def work(x):
        return [f(2*np.pi*(x+.27)/(d*ns),2*np.pi*(y+.31)/(d*ns)) for y in range(ns)]
    from multiprocessing import Pool
    with Pool(processes=4 if q==6 else 2) as pool:
        for x,row in enumerate(pool.imap(work_row,range(ns))):
            vals.extend(row)
            if (x+1)%8==0:print('progress',q,x+1,ns,np.mean(row),flush=True)
    print('RESULT',q,ns,np.mean(vals),max(abs(np.array(vals))),flush=True)
