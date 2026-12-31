"""Nonlinear local ADM comparator: exact on-shell obstruction + link flux repair."""
import numpy as np
import json
import sympy as s

def diffs(n,h=1.):
    I=np.eye(n)
    F=np.roll(I,-1,axis=0)
    # F @ x = x_{i+1}
    return (F-F.T)/(2*h),(F+F.T-2*I)/h**2

def constraint(q,p,phi,pi,D,L,edge=False):
    a,b,c=q
    A,B,C=np.sqrt(q)
    vol=A*B*C
    DA,DB,DC=D@A,D@B,D@C
    curvature=-2*((L@B)/(A*A*B)-DA*DB/(A**3*B)+(L@C)/(A*A*C)-DA*DC/(A**3*C)+DB*DC/(A*A*B*C))
    qp=q*p
    kin=(np.sum(qp**2,axis=0)-.5*np.sum(qp,axis=0)**2)/vol
    gradient=(D@phi)**2
    if edge:
        gradient=((np.roll(phi,-1)-phi)**2+(phi-np.roll(phi,1))**2)/2
    rho=pi*pi/(2*vol)+vol*gradient/(2*a)
    return kin-vol*curvature+rho

def grad(fun,x):
    out=np.zeros(x.size)
    for j in range(x.size):
        z=x.astype(complex);z[j]+=1e-25j
        out[j]=fun(z).imag/1e-25
    return out

def full_pb(q,p,phi,pi,D,L,N,M,edge=False):
    n=len(phi)
    x=np.r_[q.ravel(),phi,p.ravel(),pi]
    def H(z,W):
        return W@constraint(z[:3*n].reshape(3,n),z[4*n:7*n].reshape(3,n),z[3*n:4*n],z[7*n:],D,L,edge)
    g=grad(lambda z:H(z,N),x);k=grad(lambda z:H(z,M),x)
    def pb(ix):
        return float(g[ix]@k[ix+4*n]-k[ix]@g[ix+4*n])
    return pb(np.arange(3*n)),pb(np.arange(3*n,4*n))

def counter(n,edge=False):
    D,L=diffs(n)
    phi=np.zeros(n);phi[1]=phi[-1]=1;phi[2]=2
    pi=np.zeros(n);pi[0]=1
    rho=constraint(np.ones((3,n)),np.zeros((3,n)),phi,pi,D,L,edge)
    # choose c_x=1, p_y=p_z=u, so K=1/2-2u cancels rho pointwise
    u=(rho+.5)/2
    p=np.array([np.ones(n),u,u]);q=np.ones((3,n))
    C=constraint(q,p,phi,pi,D,L,edge)
    mom=-2*(D@p[0])+pi*(D@phi)
    N=np.eye(n)[0];M=np.eye(n)[1]
    g,m=full_pb(q,p,phi,pi,D,L,N,M,edge)
    assert max(abs(C))<1e-13 and max(abs(mom))<1e-13
    assert abs(g)<1e-13 and abs(m-.5)<1e-13
    return dict(n=n,edge=edge,H_residual=float(max(abs(C))),D_residual=float(max(abs(mom))),gravity_bracket=g,matter_bracket=m,total_bracket=g+m, p_transverse=u.tolist())

def exact_counter():
    n=7
    D=s.zeros(n)
    for i in range(n):
        D[i,(i+1)%n]=s.Rational(1,2);D[i,(i-1)%n]=-s.Rational(1,2)
    phi=s.Matrix([0,1,2,0,0,0,1]);pi=s.eye(n)[:,0];f=D*phi
    rho=[(pi[i]**2+f[i]**2)/2 for i in range(n)]
    u=[(r+s.Rational(1,2))/2 for r in rho]
    H=[s.Rational(1,2)-2*u[i]+rho[i] for i in range(n)]
    mom=[pi[i]*f[i] for i in range(n)]
    J=D[0,1]*(pi[0]*f[1]+pi[1]*f[0])
    assert H==[0]*n and mom==[0]*n and J==s.Rational(1,2)
    return dict(phi=list(map(str,phi)),pi=list(map(str,pi)),gradient=list(map(str,f)),rho=list(map(str,rho)),p_transverse=list(map(str,u)),bracket=str(J))

def link_identity():
    rng=np.random.default_rng(721);worst=0.
    for n in [5,7,11,27]:
        D,_=diffs(n)
        for _ in range(32):
            phi,pi,N,M=rng.normal(size=(4,n));f=D@phi
            direct=np.sum(pi*(N*(D@(M*f))-M*(D@(N*f))))
            J=D*(np.outer(pi,f)+np.outer(f,pi))
            exact=N@J@M
            worst=max(worst,abs(direct-exact))
    assert worst<1e-12
    return worst

def scaling():
    rows=[]
    for n in [17,33,65,129,257]:
        h=2*np.pi/n;x=np.arange(n)*h;D,_=diffs(n,h)
        phi=np.sin(2*x)+.3*np.cos(3*x);pi=np.cos(x)+.2*np.sin(4*x)
        N=.5+np.sin(x)+.2*np.cos(2*x);M=np.cos(2*x)+.4*np.sin(3*x)
        f=D@phi
        direct=h*np.sum(pi*(N*(D@(M*f))-M*(D@(N*f))))
        target=h*np.sum(pi*f*(N*(D@M)-M*(D@N)))
        rows.append(dict(n=n,h=h,bracket=float(direct),naive_hda=float(target),defect=float(abs(direct-target))))
    for a,b in zip(rows,rows[1:]):
        b['observed_order']=float(np.log(a['defect']/b['defect'])/np.log(a['h']/b['h']))
    assert rows[-1]['observed_order']>1.9
    return rows
def main():
    out=dict(exact=exact_counter(),constraint_surface=[counter(n,e) for n in [7,9,17] for e in [False,True]],link_bracket_residual=link_identity(),smooth_scale=scaling())
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
