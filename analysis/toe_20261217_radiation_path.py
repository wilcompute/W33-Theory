"""Plane scalar perturbations in flat anchor gauge; P(X) proportional to X^2."""
import json
from pathlib import Path
import mpmath as m

def bg(u):
    def P(x):return b0+3*b1*x+3*b2*x*x
    def Q(x):return b1+3*b2*x+b4*x**3
    def dQ(x):return 3*b2+3*b4*x*x
    t=9*P(u)-4*Q(u)/u
    r=(1+t/(-b1))**(-m.mpf(1)/3)
    for _ in range(30):
        r-=(Q(r)+t*r**3)/(dQ(r)+3*t*r*r)
    dr=-r**3*(27*(b1+2*b2*u)-4*dQ(u)/u+4*Q(u)/u**2)/(dQ(r)+3*t*r*r)
    y=-4*r*r*Q(u)/u
    D=y+12*P(r)
    du=-4*D/(2*y*dr/r-4*r*r*(dQ(u)-Q(u)/u)/u+36*(b1+2*b2*r)*dr)
    assert min(r,D,r+du*dr,r*u+du*(r+u*dr))>0
    return r,D,m.sqrt(y/3),du,r+du*dr,r*u+du*(r+u*dr)

def raw(u,k,D0):
    r,D,H,du,l1,l2=bg(u)
    a0=(D0/D)**m.mpf('.25')
    a=[a0,a0*r,a0*r*u]
    l=[1,l1,l2]
    # Q=(shear1,shear2,clock,transverse1,transverse2); time derivatives; lapses and shifts
    e=m.eye(16)
    z=m.zeros(16,1)
    v=[e[:,i] for i in range(16)]
    p=v[2]
    dp=v[7]-H*p
    d=[z,v[3],v[4]]
    c=[z,v[0]+d[1],v[1]+d[2]]
    dt=[z,v[8],v[9]]
    ct=[z,v[5]+dt[1],v[6]+dt[2]]
    A=v[10:13]
    b=v[13:16]
    def prod(x,y):return x*y.T
    def sq(x):return prod(x,x)
    M=D/3*a0**3*(6*sq(dp-A[0])+4*k*prod(b[0],p)-2*k*k/a0**2*sq(p))
    for i,N in enumerate([1,12,27]):
        h=H*a0*l[i]/a[i]
        V=c[i]+2*d[i]
        X=ct[i]-k*b[i]
        Y=dt[i]
        kin=2*prod(X,Y)+sq(Y)+2*h*k*prod(b[i],V)
        kin+=2*h*prod(V-A[i],X+2*Y)+3*h*h*(sq(V)/2-prod(V,A[i])+sq(A[i]))
        M-=N*a[i]**3/l[i]*kin
        M+=N*a[i]*l[i]*k*k*(sq(d[i])+2*prod(A[i],d[i]))
        if i==2:continue
        x=a[i+1]/a[i]
        n=l[i+1]/l[i]
        dc=c[i+1]-c[i]
        dd=d[i+1]-d[i]
        def term(L,w):return sq(L)/2+prod(L,w)
        P=b0*term(V,A[i])+b1*x*(term(V+dc,A[i])+2*term(V+dd,A[i]))
        P+=b2*x*x*(2*term(V+dc+dd,A[i])+term(V+2*dd,A[i]))
        P+=n*(b4*x**3*term(V+dc+2*dd,A[i+1])+b1*term(V,A[i+1])+b2*x*(term(V+dc,A[i+1])+2*term(V+dd,A[i+1])))
        P+=x*x*(-b1-2*b2*x)/(2*(n+x))*(a[i]/l[i])**2*sq(b[i+1]-b[i])
        M+=[12,108][i]*a[i]**3*l[i]*P
    M=(M+M.T)/2
    return M[:10,:10]-M[:10,10:]*M[10:,10:]**-1*M[10:,:10]

def reduced(u,k,D0):
    _,_,H,du,*_=bg(u)
    L=raw(u,k,D0)
    def diff(fn):
        step=m.mpf('1e-34')
        return (fn(u+step)-fn(u-step))*(du*H/(2*step))
    def R(v):return raw(v,k,D0)[8:,:5]
    R0=L[8:,:5]
    assert m.norm(L[8:,5:])<m.mpf('1e-28')
    assert m.norm(R0[:,3:]-R0[:,3:].T)<m.mpf('1e-28')
    Z=diff(R)
    L[3:5,:5]-=Z
    L[:5,3:5]-=Z.T
    L[3:5,3:5]+=Z[:,3:]
    L[3:5,5:8]-=R0[:,:3]
    L[5:8,3:5]-=R0[:,:3].T
    ids=[0,1,2,5,6,7]
    G=m.matrix([[L[i,j] for j in ids] for i in ids])
    B=m.matrix([[L[i,j] for j in [3,4]] for i in ids])
    return G-B*L[3:5,3:5]**-1*B.T

def test(u,k):
    _,D,H,du,*_=bg(u)
    M=reduced(u,k,D)
    step=m.mpf('1e-29')
    def mixed(x):return reduced(x,k,D)[3:,:3]
    dot=(mixed(u+step)-mixed(u-step))*(du*H/(2*step))
    K=M[3:,3:]
    G=-M[:3,:3]+(dot+dot.T)/2
    skew=M[3:,:3]-M[:3,3:]
    F=m.cholesky(K)**-1
    J=F*skew*F.T/k
    W=F*G*F.T/(k*k)
    return dict(u=float(u),D=float(D),k=int(k),speeds2=list(map(float,m.eigsy((W+W.T)/2,eigvals_only=True))),
                skew=float(m.norm(J)),kinetic=list(map(float,m.eigsy(K,eigvals_only=True))))

if __name__=='__main__':
    m.mp.dps=110
    rows=[]
    for alpha in [0,-1,3]:
        b0,b1,b2,b4=6+3*alpha,-3-2*alpha,1+alpha,-alpha
        for u,k in [('.999',10000),('.9',10000),('.5',10000),('.01',100000),('1e-6',10**6),('1e-12',10**8),('1e-18',10**10)]:
            row=test(m.mpf(u),m.mpf(k))
            row['alpha']=alpha
            print(alpha,u,row['D'],row['speeds2'],row['skew'],flush=True)
            rows.append(row)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
