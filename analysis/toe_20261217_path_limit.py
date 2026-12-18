"""High-density path tests. Unit link and kinetic weights, radiation, mu=1."""
import json
from pathlib import Path
import mpmath as m

def bg(y):
    # x_i = a_i/a_0. Backreaction solved by contraction on the small-ratio branch.
    x=[m.mpf(1)]
    for i in range(n-1):x.append(3*x[-1]**3/y)
    for _ in range(35):
        for j in range(1,n):
            p=x[j-1]
            w=0 if j==n-1 else 3*x[j]*(x[j]-x[j+1])*(2*x[j]-x[j+1])
            x[j]=(3*p**3-w)/(y+3*p*p)
    D=y+3*(1-x[1])*(2-x[1])
    # differentiate the lapse equations analytically
    M=m.zeros(n-1)
    for j in range(1,n):
        p,v=x[j-1],x[j]
        if j>1:M[j-1,j-2]=-9*p*p+6*p*v
        M[j-1,j-1]=y+3*p*p
        if j<n-1:
            z=x[j+1]
            M[j-1,j-1]+=3*(6*v*v-6*v*z+z*z)
            M[j-1,j]=3*v*(2*z-3*v)
    dx=[m.mpf(0)]+list(m.lu_solve(M,-m.matrix(x[1:])))
    dy=-4*D/(1+3*(2*x[1]-3)*dx[1])
    return x,D,m.sqrt(y/3),dy,[v+dy*w for v,w in zip(x,dx)]

def inv(A):
    P=m.diag([1/m.sqrt(max(abs(A[i,j]) for j in range(A.cols))) for i in range(A.rows)])
    return P*(P*A*P)**-1*P

def raw(u,k,D0):
    x,D,H,du,l=bg(u)
    a0=(D0/D)**m.mpf('.25')
    a=[a0*w for w in x]
    e=m.eye(2*L+2*n)
    z=m.zeros(e.rows,1)
    v=[e[:,i] for i in range(e.rows)]
    p=v[n-1]
    dp=v[L+n-1]-H*p
    d=[z]+v[n:L]
    dt=[z]+v[L+n:2*L]
    c=[z]+[d[i]+v[i-1] for i in range(1,n)]
    ct=[z]+[dt[i]+v[L+i-1] for i in range(1,n)]
    A=v[2*L:2*L+n]
    b=v[2*L+n:]
    def prod(x,y):return x*y.T
    def sq(x):return prod(x,x)
    M=D/3*a0**3*(6*sq(dp-A[0])+4*k*prod(b[0],p)-2*k*k/a0**2*sq(p))
    for i,N in enumerate([1]*n):
        h=H*a0*l[i]/a[i]
        V=c[i]+2*d[i]
        X=ct[i]-k*b[i]
        Y=dt[i]
        kin=2*prod(X,Y)+sq(Y)+2*h*k*prod(b[i],V)
        kin+=2*h*prod(V-A[i],X+2*Y)+3*h*h*(sq(V)/2-prod(V,A[i])+sq(A[i]))
        M-=N*a[i]**3/l[i]*kin
        M+=N*a[i]*l[i]*k*k*(sq(d[i])+2*prod(A[i],d[i]))
        if i==n-1:continue
        x=a[i+1]/a[i]
        ratio=l[i+1]/l[i]
        dc=c[i+1]-c[i]
        dd=d[i+1]-d[i]
        def term(L,w):return sq(L)/2+prod(L,w)
        P=6*term(V,A[i])-3*x*(term(V+dc,A[i])+2*term(V+dd,A[i]))
        P+=x*x*(2*term(V+dc+dd,A[i])+term(V+2*dd,A[i]))
        P+=ratio*(-3*term(V,A[i+1])+x*(term(V+dc,A[i+1])+2*term(V+dd,A[i+1])))
        P+=x*x*(3-2*x)/(2*(ratio+x))*(a[i]/l[i])**2*sq(b[i+1]-b[i])
        M+=a[i]**3*l[i]*P
    M=(M+M.T)/2
    return M[:2*L,:2*L]-M[:2*L,2*L:]*inv(M[2*L:,2*L:])*M[2*L:,:2*L]

def reduced(u,k,D0):
    _,_,H,du,_=bg(u)
    M=raw(u,k,D0)
    h=u*m.mpf('1e-42')
    R=M[L+n:,:L]
    Z=(raw(u+h,k,D0)[L+n:,:L]-raw(u-h,k,D0)[L+n:,:L])*(du*H/(2*h))
    M[n:L,:L]-=Z
    M[:L,n:L]-=Z.T
    M[n:L,n:L]+=Z[:,n:]
    M[n:L,L:L+n]-=R[:,:n]
    M[L:L+n,n:L]-=R[:,:n].T
    ids=list(range(n))+list(range(L,L+n))
    G=m.matrix([[M[i,j] for j in ids] for i in ids])
    B=m.matrix([[M[i,j] for j in range(n,L)] for i in ids])
    return G-B*inv(M[n:L,n:L])*B.T

def test(u,k):
    x,D,H,du,l=bg(u)
    M=reduced(u,k,D)
    h=u*m.mpf('1e-36')
    dot=(reduced(u+h,k,D)[n:,:n]-reduced(u-h,k,D)[n:,:n])*(du*H/(2*h))
    K=M[n:,n:]
    G=-M[:n,:n]+(dot+dot.T)/2
    skew=M[n:,:n]-M[:n,n:]
    W=m.diag([1/m.sqrt(K[i,i]) for i in range(n)])
    F=m.cholesky(W*K*W)**-1*W
    J=F*skew*F.T/k
    V=F*G*F.T/(k*k)
    return dict(n=n,y=float(u),k=float(k),lapse_over_scale=[float(b/a) for a,b in zip(x,l)],
                speeds2=list(map(float,m.eigsy((V+V.T)/2,eigvals_only=True))),skew=float(m.norm(J)))

if __name__=='__main__':
    rows=[]
    for n in [2,3,4,5]:
        L=2*n-1
        m.mp.dps=180 if n<5 else 480
        for y,k in [(10000,10**8),(1000000,10**10)]:
            row=test(m.mpf(y),m.mpf(k))
            print(row,flush=True)
            rows.append(row)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
