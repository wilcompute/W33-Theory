import numpy as np
def replay(n=384,a=.5):
 h=24/n
 r=np.arange(n+1)*h
 t=r[1:]-h/2
 B=.5*(1+np.cos(np.pi*np.clip(t-3,0,1)))
 b=.5*(1+np.cos(np.pi*np.clip(r-3,0,1)))
 E=a*np.exp(-(r-8)**2)
 y=np.array([1-E,2*(r-8)*E])
 dt=h/4
 def rhs(y):
    w,p=y
    x=np.diff(w)/h
    P=(p[1:]+p[:-1])/2
    V=.5*((1-((w[1:]+w[:-1])/2)**2)/t)**2
    u=0.
    for _ in range(32):
        K=(1-u)/(1-B*u)*(P+x)**2/2+(1-u)/(1+B*u)*(P-x)**2/2
        m=h*np.cumsum(K+V)
        v=(2*m-h*(K+V))/t
        if np.max(abs(v-u))<1e-11:break
        u=v
    else: raise ArithmeticError()
    l=(1-B)*(P+x)**2/(1-B*u)**2+(1+B)*(P-x)**2/(1+B*u)**2
    S=np.r_[np.exp(-h*np.cumsum((l/t)[::-1])[::-1]),1]
    U=np.r_[0,2*m/r[1:]]
    X=np.r_[0,(w[2:]-w[:-2])/(2*h),0]
    F=S*(1-U)/(1-(b*U)**2)
    q=F*(X+b*U*p)
    d=np.zeros_like(y)
    d[0]=F*(p+b*U*X)
    d[1,1:-1]=(q[2:]-q[:-2])/(2*h)+S[1:-1]*w[1:-1]*(1-w[1:-1]**2)/r[1:-1]**2
    d[:,2:-2]-=.02*np.diff(y,n=4,axis=1)/h
    return d,np.max(U),m[-1]
 for i in range(int(16/dt)):
    k,m,M=rhs(y)
    if m>1.2:
        print(n,a,i*dt,m,M,flush=True)
        return
    j=rhs(y+dt*k/2)[0]
    l=rhs(y+dt*j/2)[0]
    o=rhs(y+dt*l)[0]
    y+=dt*(k+2*j+2*l+o)/6
 print(n,a,m,M)
for n in (384,768):replay(n)
