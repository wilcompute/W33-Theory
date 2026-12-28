import numpy as np
from itertools import product
import json
ports=np.array([1,3,2,6,4,5])
basis=np.array([[1.,0.],[.5,np.sqrt(.75)],[-.5,np.sqrt(.75)]])
def rounds(mask):
    j=np.arange(7)
    sign=np.array([-1 if i in mask else 1 for i in j])
    p=np.indices([6]*7,dtype=np.int8).reshape(7,-1).T
    history=np.empty((len(p),0),dtype=np.int8)
    for _ in range(21):
        dest=(j+ports[p])%7
        ok=(np.take_along_axis(dest,dest,axis=1)==j)&(dest>j)
        if history.size:
            for col in history.T:
                ok[np.arange(len(p)),col//7]&=dest[np.arange(len(p)),col//7]!=col%7
        ix=np.flatnonzero(ok.any(1))
        a=ok[ix].argmax(1)
        b=dest[ix,a]
        p=p[ix]
        history=np.column_stack((history[ix],7*a+b)).astype(np.int8)
        for v in (a,b):
            p[np.arange(len(ix)),v]=(p[np.arange(len(ix)),v]+sign[v])%6
    return history

def diffusion(hist,r):
    N=len(hist)
    A=np.broadcast_to(np.eye(7),(N,7,7)).copy()
    b=np.zeros((N,7,2))
    D=np.zeros((N,2,2))
    l=np.arange(N)
    for it in range(2):
        for col in hist.T:
            i,j=col//7,col%7
            d=np.vstack([basis,-basis])[np.argsort(ports)[j-i-1]]
            h=b[l,j]-b[l,i]+d
            b[l,i]+=r*h
            b[l,j]-=r*h
            if it==0:
                v=r*(A[l,j]-A[l,i])
                A[l,i]+=v
                A[l,j]-=v
            else:
                D+=h[:,:,None]*h[:,None,:]
        if it==0:
            b=np.linalg.solve(np.eye(7)-A+1/7,b)
            start=b.copy()
    assert np.max(abs(b-start))<1e-10
    return D*r*(1-r)/7

if __name__=='__main__':
    for mask in [(0,1,3),(0,1,2)]:
        h=rounds(mask)
        print(mask,len(h),h[0].tolist())
        for r in [.25,.5,.75]:
            D=diffusion(h,r)
            print(r,np.unique(np.round(np.linalg.eigvalsh(D),8),axis=0,return_counts=True))

