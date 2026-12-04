"""Directed contour curvature after exact x-translation / Fourier reduction."""
import math,os,sys
import numpy as np
from scipy import linalg as la
from native_gap_roundoff import (make_basis,phase,up,down,us,um,U,ma,dot_err,
                                 product_error,opupper,w,iv)

def calc_block(q,n,xx,yy,gap,omega,delta):
    p=1 if q==-4 else 2
    base,maps,eeS=BASIS
    base=np.kron(np.eye(4*p),base[:12,:12])
    D0=base.copy()
    P0=np.zeros_like(base);B0=P0.copy();Ds=[P0.copy(),P0.copy()]
    ed=0.; e0=eeS
    for x in range(p):
        for y in range(4):
            for mu,(e,(a,b)) in enumerate(zip(w.vol,maps)):
                s,t=w.ed[e]
                X,Y=((x+1)%p,y) if mu==0 else (x,(y+1)%4) if mu==1 else (x,y)
                i=12*(x*4+y)+2*w.bi[s];j=12*(X*4+Y)+2*w.bi[t]
                if mu==2:
                    P0[i:i+2,j:j+2]=a
                    B0[j:j+2,i:i+2]=b
                    continue
                theta=(-q*y/8 if mu==0 else q*x/2 if y==3 else 0)+(xx if mu==0 else yy)/4
                t,et=phase(theta)
                # For q=-4 or +6, Bloch phases at the reduced x seam are
                # Gaussian units and their multiplication is exact.
                if mu==0 and x==p-1:t=t*omega
                a=a*t; b=b*t.conjugate()
                Ds[mu][i:i+2,j:j+2]=(1j/4)*a
                Ds[mu][j:j+2,i:i+2]=(-1j/4)*b
                D0[i:i+2,j:j+2]+=a
                D0[j:j+2,i:i+2]+=b
                ed=max(ed,um(2,10.5,us(et,32*U)))
                e0=max(e0,us(eeS,um(2,42,us(et,32*U)),2**-38))
    j=np.flatnonzero(np.any((P0!=0)|(B0!=0),axis=0))
    r=len(j);assert r==16*p
    I=np.eye(r)
    Pj=P0[:,j]; Bj=B0[:,j]
    ip,jp=np.nonzero(P0);ib,jb=np.nonzero(B0)
    vp=P0[ip,jp];vb=B0[ib,jb]
    result=np.zeros((3,r*2,r*2),complex)
    worst=[0.]*3; norms=[0.]*3
    def fnorm(A):return um(up(math.sqrt(A.size)),ma(A))
    inv=up(1/gap)
    for k in range(n):
        z,ez=phase(2*k/n); zz=z.conjugate()
        A=D0.copy(); A[ip,jp]+=vp*z; A[ib,jb]+=vb*zz
        ea=us(e0,um(2,42,us(ez,32*U)))
        lu=la.lu_factor(A,check_finite=False)
        W=np.column_stack((Pj,-zz*Bj))
        eW=um(2,42,us(ez,16*U))
        S=la.lu_solve(lu,W,check_finite=False)
        def err_solve(R,S,errR):
            resid=product_error(A,S,R,R-A@S)
            return um(inv,us(errR,um(ea,opupper(S)),um(up(math.sqrt(R.size)),resid)))
        es=err_solve(W,S,eW)
        ss=[S];ee=[es]
        for F in Ds:
            T=F@S
            et=us(um(up(math.sqrt(T.size)),dot_err(F,S)),um(ed,opupper(S)),um(us(opupper(F),ed),es))
            X=la.lu_solve(lu,T,check_finite=False)
            ss.append(-X);ee.append(err_solve(T,X,et))
        for a,(X,ex) in enumerate(zip(ss,ee)):
            JX=X[j]
            M=np.vstack((z*JX,JX))
            worst[a]=max(worst[a],us(um(up(math.sqrt(2)),ex),um(us(ez,16*U),fnorm(JX))))
            norms[a]=max(norms[a],ma(M))
            result[a]+=M
    for a,G in enumerate(result):
        G/=n
        delta=iv.mpf(delta)
        ge=gap-42*(iv.exp(delta)-1)
        assert ge.a>0
        v=iv.sqrt(1+iv.exp(2*delta))
        b=iv.exp(delta)*v*v*42/ge
        if a:b*=iv.mpf('10.5')/ge
        rho=iv.exp(-n*delta)
        alias=up((2*b*rho/(1-rho)).b)
        sum_err=um(2*r,up(up(n*U)/down(1-up(n*U))), norms[a])
        worst[a]=us(worst[a],sum_err,alias,um(2*r,2*U,ma(G)))
    result[0][r:,r:]+=I
    worst[0]=us(worst[0],um(2*r,4*U,ma(result[0])))
    P,X,Y=result;ep,ex,ey=worst
    pp,px,py=[opupper(t) for t in (P,X,Y)]
    factor=um(4,up(iv.pi.b),len(P))
    e_fun=um(factor,us(um(ep,us(px,ex),us(py,ey)),um(pp,ex,us(py,ey)),um(pp,px,ey)))
    XY=X@Y;YX=Y@X
    C=XY-YX
    eC=um(len(C),us(dot_err(X,Y),dot_err(Y,X),um(4*U,us(ma(XY),ma(YX),ma(C)))))
    Q=P@C;tr=np.trace(Q)
    e_tr=us(um(len(P),pp,eC),um(len(P),dot_err(P,C)),um(len(P),len(P),4*U,ma(Q)))
    val=2*np.pi/1j*tr
    return val,us(e_fun,um(2,up(iv.pi.b),e_tr),um(32*U,us(1.,abs(val)))),np.trace(P),us(um(2*r,ep),um(2*r,2*r,4*U,ma(P)))

def node(i,j):
    x,y=2*i/(DD*NX),2*j/(DD*NY)
    vals,err,rank,er=zip(*(calc_block(Q,N,x,y,GAP,w0,DELTA) for w0 in OMEGA))
    return sum(vals),us(*err,2**-26),sum(rank),us(*er,2**-26)

def row(i):
    return [node(i,j) for j in range(NY) if not CHECKER or (i+j)%2==0]

if __name__=='__main__':
    Q,NX,NY,N=map(int,sys.argv[1:5]);DELTA=float(sys.argv[5]);DD=4//math.gcd(4,Q)
    CHECKER=int(os.environ.get("CHECKER","0"))
    assert not CHECKER or (NX==NY and NX%2==0)
    print("PARAM",Q,NX,NY,N,DELTA,"checker",CHECKER,flush=True)
    GAP={-4:8.,6:float(os.environ.get('Q6_GAP','3.59375'))}[Q]
    OMEGA={-4:(1,1j,-1,-1j),6:(1,-1)}[Q]
    BASIS=make_basis()
    if len(sys.argv)>6:
        print('POINT',Q,*node(*map(int,sys.argv[6:8])), flush=True)
        sys.exit()
    from multiprocessing import Pool
    values=[];rads=[]
    START=int(os.environ.get("START","0"))
    with Pool(int(os.environ.get("WORKERS","4"))) as p:
        for i,rs in enumerate(p.imap(row,range(START,NX)),START):
            vals,r,rc,re=zip(*rs);values.extend(vals);rads.extend(r)
            print(i,np.mean(vals),max(r),'rank_range',min(z.real for z in rc),max(z.real for z in rc),'rank_radius',max(re),flush=True)
    assert max(map(abs,values))<100 and len(values)<10000
    print('FULL' if START==0 else 'SUFFIX',Q,NX,NY,np.mean(values),us(up(us(*rads)/len(rads)),2**-24),max(rads),flush=True)
