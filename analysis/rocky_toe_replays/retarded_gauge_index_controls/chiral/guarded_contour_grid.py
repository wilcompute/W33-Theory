"""A posteriori contour-resolvent enclosure of a complete toron curvature mean."""
import numpy as np
from scipy import linalg as la
from native_gap_roundoff import (factory,make_basis,phase,up,down,us,um,U,ma,dot_err,
                                 product_error,opupper,w,iv)

def calc(q,n,xx,yy,gap):
    D=DF
    base,maps,_=BASIS
    dim=len(base); assert n&(n-1)==0
    P0=np.zeros_like(base);B0=P0.copy();Ds=[P0.copy(),P0.copy()];ed_err=0.
    for x,y in w.xy:
        for mu,(e,(p,b)) in enumerate(zip(w.vol,maps)):
            a,c=w.ed[e]
            X,Y=((x+1)%4,y) if mu==0 else (x,(y+1)%4) if mu==1 else (x,y)
            i=12*w.b_lut[x,y]+2*w.bi[a];j=12*w.b_lut[X,Y]+2*w.bi[c]
            if mu==2:P0[i:i+2,j:j+2]=p;B0[j:j+2,i:i+2]=b
            else:
                t,et=phase((-q*y/8 if mu==0 else q*x/2 if y==3 else 0)+(xx if mu==0 else yy)/4)
                Ds[mu][i:i+2,j:j+2]=(1j/4)*p*t
                Ds[mu][j:j+2,i:i+2]=(-1j/4)*b*t.conjugate()
                ed_err=max(ed_err,um(2,10.5,us(et,32*U)))
    j=np.flatnonzero(np.any((P0!=0)|(B0!=0),axis=0))
    r=len(j);assert r==64;I=np.eye(r);O=np.zeros_like(I)
    result=[np.zeros((r*2,r*2),complex) for _ in range(3)]
    worst=[0.]*3; norms=[0.]*3
    def product(A,B):return A@B,dot_err(A,B)
    def fnorm(A):return um(up(np.sqrt(A.size)),ma(A))
    inv=up(1/gap)
    for k in range(n):
        ang=2*k/n; z,ez=phase(ang); w1=z.conjugate()
        A,ea=D((xx,yy,ang));ea=us(ea,2**-38);lu=la.lu_factor(A,check_finite=False)
        W=np.column_stack((P0[:,j],-w1*B0[:,j]))
        eW=um(2,42,us(ez,16*U))
        S=la.lu_solve(lu,W,check_finite=False)
        def err_solve(R,S,errR):
            resid=product_error(A,S,R,R-A@S)
            return um(inv,us(errR,um(ea,opupper(S)),um(up(np.sqrt(R.size)),resid)))
        es=err_solve(W,S,eW)
        SS=[S];eSS=[es]
        for F in Ds:
            T,de=product(F,S)
            et=us(um(up(np.sqrt(T.size)),de),um(ed_err,opupper(S)),um(us(opupper(F),ed_err),es))
            X=la.lu_solve(lu,T,check_finite=False)
            SS.append(-X); eSS.append(err_solve(T,X,et))
        for a,(X,ex) in enumerate(zip(SS,eSS)):
            # z V J X = [z J X; J X].
            JX=X[j]
            M=np.vstack((z*JX,JX))
            e=us(um(up(np.sqrt(2)),ex),um(us(ez,16*U),fnorm(JX)))
            worst[a]=max(worst[a],e); norms[a]=max(norms[a],ma(M))
            result[a]+=M
    for a,G in enumerate(result):
        G/=n
        # Alias via analytic z strip; endpoints both half-planes. Unlike the
        # toron integral, only one angular dimension is sampled here.
        delta=iv.mpf(DELTA)
        ge=gap-42*(iv.exp(delta)-1)
        v=iv.sqrt(1+iv.exp(2*delta))
        b=iv.exp(delta)*v*v*42/ge
        if a:b*=iv.mpf('10.5')/ge
        rho=iv.exp(-n*delta)
        alias=up((2*b*rho/(1-rho)).b)
        sum_err=um(128,up(up(n*U)/down(1-up(n*U))),norms[a])
        worst[a]=us(worst[a],sum_err,alias)
    result[0][r:,r:]+=I
    worst[0]=us(worst[0],um(128,4*U,ma(result[0])))
    P,X,Y=result;ep,ex,ey=worst
    if __import__("os").getenv("RANK_CHECK"):
        print("P_TRACE", q, np.trace(P), us(um(128,ep),um(128,128,4*U,ma(P))),flush=True)
    pp,px,py=[opupper(x) for x in (P,X,Y)]
    # Norm-conservative telescoping of the two triple-trace terms.
    factor=um(4,up(iv.pi.b),len(P))
    e_fun=um(factor,us(um(ep,us(px,ex),us(py,ey)),um(pp,ex,us(py,ey)),um(pp,px,ey)))
    XY,e1=product(X,Y);YX,e2=product(Y,X)
    C=XY-YX
    eC=um(len(C),us(e1,e2,um(4*U,us(ma(XY),ma(YX),ma(C)))))
    Q,eQ=product(P,C); tr=np.trace(Q)
    e_tr=us(um(len(P),pp,eC),um(len(P),eQ),um(len(P),len(P),4*U,ma(Q)))
    val=2*np.pi/1j*tr
    total=us(e_fun,um(2,up(iv.pi.b),e_tr),um(32*U,us(1.,abs(val))))
    return val,total

def row(i):
    return [calc(Q,N,2*i/(DD*NN),2*j/(DD*NN),GAP) for j in range(NN)]
if __name__=='__main__':
    import sys,math,os
    Q,NN,N=map(int,sys.argv[1:4]);DELTA=float(sys.argv[4]);DD=4//math.gcd(4,Q)
    GAP={1:14.,-4:8.,2:11.,-3:10.,6:3.59375}[Q]
    DF=factory(Q);BASIS=make_basis()
    from multiprocessing import Pool
    values=[];rads=[]
    with Pool(int(os.environ.get("WORKERS","2"))) as p:
        for i,rs in enumerate(p.imap(row,range(NN))):
            vals,r=zip(*rs);values.extend(vals);rads.extend(r)
            print(i, np.mean(vals),max(r),flush=True)
    assert max(map(abs,values))<100 and len(values)<10000
    print('FULL',Q,NN, np.mean(values),us(*rads)/len(rads)+2**-24,max(rads),flush=True)
