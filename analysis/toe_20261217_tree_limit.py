"""High-density rooted tree tests. Unit link and kinetic weights, radiation, mu=1."""
import json
from pathlib import Path
import mpmath as m

def bg(y):
    x=[m.mpf(1)]
    for p in parents[1:]:x.append(3*x[p]**3/y)
    for _ in range(35):
        for j in range(1,n):
            p=x[parents[j]]
            w=sum(3*x[j]*(x[j]-x[z])*(2*x[j]-x[z]) for z in children[j])
            x[j]=(3*p**3-w)/(y+3*p*p)
    D=y+sum(3*(1-x[z])*(2-x[z]) for z in children[0])
    M=m.zeros(n-1)
    for j in range(1,n):
        i=parents[j]
        p,v=x[i],x[j]
        if i:M[j-1,i-1]=-9*p*p+6*p*v
        M[j-1,j-1]=y+3*p*p
        for f in children[j]:
            z=x[f]
            M[j-1,j-1]+=3*(6*v*v-6*v*z+z*z)
            M[j-1,f-1]=3*v*(2*z-3*v)
    dx=[m.mpf(0)]+list(m.lu_solve(M,-m.matrix(x[1:])))
    dy=-4*D/(1+sum(3*(2*x[z]-3)*dx[z] for z in children[0]))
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
    for child in range(1,n):
        i=parents[child]
        V=c[i]+2*d[i]
        x=a[child]/a[i]
        ratio=l[child]/l[i]
        dc=c[child]-c[i]
        dd=d[child]-d[i]
        def term(L,w):return sq(L)/2+prod(L,w)
        P=6*term(V,A[i])-3*x*(term(V+dc,A[i])+2*term(V+dd,A[i]))
        P+=x*x*(2*term(V+dc+dd,A[i])+term(V+2*dd,A[i]))
        P+=ratio*(-3*term(V,A[child])+x*(term(V+dc,A[child])+2*term(V+dd,A[child])))
        P+=x*x*(3-2*x)/(2*(ratio+x))*(a[i]/l[i])**2*sq(b[child]-b[i])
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
    m.mp.dps=145
    rows=[]
    for parents in [[-1,0,0,0],[-1,0,0,1],[-1,0,1,1],[-1,0,0,1,2]]:
        n=len(parents)
        L=2*n-1
        children=[[i for i,t in enumerate(parents) if t==j] for j in range(n)]
        p=[1]
        for j in parents[1:]:p.append(3*p[j]+2)
        target=sorted([-p[j]*(p[j]+4)/3 for j in parents[1:]]+[1/3])
        for y in [100,1000000]:
            row=test(m.mpf(y),m.mpf(10**8))
            row.update(parents=parents,target=target)
            if y==1000000:assert max(abs(a-b) for a,b in zip(target,row['speeds2']))<.001
            rows.append(row)
            print(parents,y,row['speeds2'],flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
