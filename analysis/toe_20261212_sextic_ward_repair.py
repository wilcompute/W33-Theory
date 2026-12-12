"""Quintic and sextic spatial Ward repair by high-mode elimination.
Uses the same supplied spatial Einstein-Hilbert action, not Lorentzian GR."""
import json
import numpy as np
import toe_20261212_quartic_ward_repair as q
from toe_20261212_einstein_cubic_ward import field
N=q.N
tr=q.trace
I=np.eye(3)
def sy(a):return (a+a.swapaxes(-1,-2))/2
def dot(a,b):return np.einsum('...ij,...ij->...',a,b)
def mul(h,G):return np.einsum('...ad,...dbc->...abc',h,G)
def coefficients(h,order=6,grad_order=5):
    # inverse metric times volume series, connection series
    H=[np.broadcast_to(I,h.shape),h]
    for k in range(2,order-1):H.append(H[-1]@h)
    # sqrt(det(I+t h)): recurrence from log determinant.
    v=[np.ones(h.shape[:-2])]
    for k in range(1,order-1):
        v.append(sum(((-1)**(j-1)*tr(H[j])/2)*v[k-j] for j in range(1,k+1))/k)
    W=[sum((-1)**j*v[k-j][...,None,None]*H[j] for j in range(k+1)) for k in range(order-1)]
    G=[None,q.conn(h)]
    for k in range(2,order):G.append(-mul(h,G[-1]))
    P=[None,None]+[sum(q.pair(G[i],G[n-i]) for i in range(1,n)) for n in range(2,order+1)]
    a={n:sum(dot(W[k],P[n-k]).mean() for k in range(n-1)) for n in range(2,order+1)}
    grads={}
    for n in range(2,grad_order+1):
        dg=[None]+[np.zeros_like(G[i]) for i in range(1,n)]
        dh=np.zeros_like(h)
        for k in range(n-1):
            for i in range(1,n-k):
                j=n-k-i
                ga,gb=q.pairgrad(G[i],G[j],W[k]);dg[i]+=ga;dg[j]+=gb
            # dW_k: volume derivative dv_s = 1/2 sum_j (-1)^j v_(s-1-j) tr(h^j dh)
            Z=P[n-k]
            for j in range(k+1):
                s=k-j;weight=(-1)**j
                if s:
                    dvol=sum((-1)**l*v[s-1-l][...,None,None]*H[l] for l in range(s))/2
                    dh+=weight*dot(Z,H[j])[...,None,None]*dvol
                if j:
                    dh+=weight*v[s][...,None,None]*sum(H[l]@Z@H[j-1-l] for l in range(j))
        for j in range(n-1,1,-1):
            dh-=np.einsum('...abc,...dbc->...ad',dg[j],G[j-1])
            dg[j-1]-=mul(h,dg[j])
        grads[n]=sy(dh+q.conn_adj(dg[1]))
    return a,grads
def inner(a,b):return dot(a,b).mean()
def dpoly(fun,x,d,maxdeg):
    # exact polynomial directional derivative using a Vandermonde system
    m=(maxdeg+1)//2
    z=np.arange(1,m+1,dtype=float)/m
    w=np.linalg.solve(np.array([2*z**(2*j+1) for j in range(m)]),np.r_[1.,np.zeros(m-1)])
    return sum(wi*(fun(x+zi*d)-fun(x-zi*d)) for wi,zi in zip(w,z))
def terms(h):
    S,J=coefficients(h)
    h2=q.high_solution(J[3])
    # J3 quadratic, J4 cubic; exact polynomial derivatives.
    dj3=lambda a,b: (coefficients(a+b,3,3)[1][3]-coefficients(a-b,3,3)[1][3])/2
    dJ3=dj3(h,h2)
    h3=q.high_solution(J[4]+dJ3)
    dJ4=dpoly(lambda x:coefficients(x,4,4)[1][4],h,h2,3)
    J3h2=coefficients(h2,3,3)[1][3]
    h4=q.high_solution(J[5]+dJ4+dj3(h,h3)+J3h2)
    s4=S[4]+.5*inner(J[3],h2)
    s5=S[5]+inner(J[4],h2)+.5*inner(h2,dJ3)
    s6=S[6]+inner(J[5],h2)+.5*inner(h2,dJ4)+coefficients(h2,3,2)[0][3]+.5*inner(J[4]+dJ3,h3)
    return np.array([S[2],S[3],s4,s5,s6]),(h2,h3,h4),J
def run():
    # Validate analytic gradients of S2 through S5 independently.
    rows=[]
    for seed in (410,411):
        h,v=field(N,seed);h=q.mask(h,q.low);v=q.mask(v,q.low)
        a,hs,J=terms(h);h2,h3,h4=hs
        z=np.random.default_rng(seed).normal(size=h.shape);z=sy(q.mask(z,q.low))*.01
        checks=[]
        for k in range(2,6):
            val=dpoly(lambda x:coefficients(x,k,2)[0][k],h,z,k)
            err=abs(val-inner(J[k],z));assert err<1e-9
            checks.append(float(err))
        dv=q.deriv(v);d0=dv+dv.swapaxes(-1,-2)
        Y1=q.d1(h,v);v1=q.compensate(Y1)
        Y2=q.d1(h2,v)+q.d1(h,v1);v2=q.compensate(Y2)
        Y3=q.d1(h3,v)+q.d1(h2,v1)+q.d1(h,v2);v3=q.compensate(Y3)
        Y4=q.d1(h4,v)+q.d1(h3,v1)+q.d1(h2,v2)+q.d1(h,v3)
        ds=[d0]+[q.mask(Y,q.low) for Y in [Y1,Y2,Y3,Y4]]
        # Ward at n=4,5,6 using independent directional derivatives.
        out=[]
        for n in (4,5,6):
            cs=[]
            for j in range(n-1):
                k=n-j
                val=dpoly(lambda x:terms(x)[0][k-2],h,ds[j],k)
                cs.append(float(val))
            res=abs(sum(cs));assert res<1e-8,(seed,n,cs)
            out.append(dict(order=n,terms=cs,residual=res))
        rows.append(dict(seed=seed,gradient_checks=checks,ward=out,induced_action=a.tolist()))
    return dict(rows=rows,scope='spatial Einstein-Hilbert supplied continuum action on Fourier modes; stationary high-mode elimination to sextic order, nonlocal high inverse; not full Lorentzian constraint algebra')
if __name__=='__main__':print(json.dumps(run(),indent=2))
