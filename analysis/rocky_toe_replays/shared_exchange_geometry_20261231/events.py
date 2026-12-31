import numpy as np,json
from collections import defaultdict
w=np.exp(2j*np.pi/3);U=np.array([[1+w,1-w],[1-w,1+w]])/2;I=np.eye(2)
p=np.abs(U)**2
assert np.max(abs(U@U@U-I))<1e-12
# full local occupation+counter gate: rail bits x+,x-,y+,y-, counter modulo Q.
Q=11;N=16*Q;C=np.zeros((N,N),complex);charges=[]
H=12;V=3
for o in range(16):
    b=[(o>>k)&1 for k in (3,2,1,0)]
    for c in range(Q):charges.append([sum(b),b[0]-b[1],b[2]-b[3]])
    for c in range(Q):
        if o in (H,V):
            for j,oo in enumerate((H,V)):C[oo*Q+(c+1)%Q,o*Q+c]=U[j,0 if o==H else 1]
        else:C[o*Q+c,o*Q+c]=1
ch=np.array(charges);res=np.max(abs(C.conj().T@C-np.eye(N)))
assert res<1e-12 and np.max(abs(C[np.any(ch[:,None]!=ch[None,:],axis=2)]))<1e-12
# actual position/pair update on odd rectangular torus; primitive collision based
# on coincident positions, not a preassigned list. Counter increments only there.
def step(state,Lx,Ly,mod,record=False):
    out=defaultdict(complex)
    for (d,x,y,X,Y,n,k),a in state.items():
        if (x,y)==(X,Y):
            assert (x,y)==(0,0)
            ds=[(e,a*U[e,d],(n+1)%mod,(k+(e==1))%mod if record else 0) for e in (0,1)]
        else:ds=[(d,a,n,k)]
        for e,b,m,l in ds:
            dx,dy=(1,0) if e==0 else (0,1)
            out[e,(x+dx)%Lx,(y+dy)%Ly,(X-dx)%Lx,(Y-dy)%Ly,m,l]+=b
    return {k:v for k,v in out.items() if abs(v)>1e-16}
def inverse(state,Lx,Ly,mod,record=False):
    out=defaultdict(complex)
    for (d,x,y,X,Y,n,k),a in state.items():
        dx,dy=(1,0) if d==0 else (0,1);x=(x-dx)%Lx;y=(y-dy)%Ly;X=(X+dx)%Lx;Y=(Y+dy)%Ly
        if (x,y)==(X,Y):
            for e in (0,1):out[e,x,y,X,Y,(n-1)%mod,(k-(d==1))%mod if record else 0]+=a*U[d,e].conj()
        else:out[d,x,y,X,Y,n,k]+=a
    return {k:v for k,v in out.items() if abs(v)>1e-16}
coin=np.ones(2,complex)/np.sqrt(2)
def coeffs(n):
    a=coin[:,None]
    for i in range(n):
        b=U@a;a=np.zeros((2,b.shape[1]+1),complex);a[0,:-1]=b[0];a[1,1:]=b[1]
    return a
checks=[]
for Lx,Ly in [(3,5),(5,9),(7,11)]:
 for rec in (False,True):
    mod=101;nmax=9;Tmax=nmax*Ly
    init={(d,0,0,0,0,0,0):coin[d] for d in (0,1)};state=init
    arrived=defaultdict(complex);normres=0.
    for t in range(Tmax+1):
        for (d,x,y,X,Y,n,k),a in state.items():
            if (x,y)==(X,Y) and n<=nmax:
                assert (t-n*Lx)%(Ly-Lx)==0
                kk=(t-n*Lx)//(Ly-Lx)
                assert 0<=kk<=n and (not rec or kk==k)
                arrived[n,kk,d]+=a
        normres=max(normres,abs(sum(abs(a)**2 for a in state.values())-1))
        if t<Tmax:state=step(state,Lx,Ly,mod,rec)
    rr=0.
    for n in range(nmax+1):
        a=coeffs(n);b=np.array([[arrived[n,k,d] for k in range(n+1)] for d in (0,1)])
        rr=max(rr,np.max(abs(a-b)));assert abs(np.sum(abs(b)**2)-1)<1e-12
    assert rr<1e-12
    for _ in range(Tmax):state=inverse(state,Lx,Ly,mod,rec)
    inv=max(abs(state.get(k,0)-init.get(k,0)) for k in set(state)|set(init))
    assert inv<1e-12
    checks.append({'lengths':[Lx,Ly],'weighted_record':rec,'collision_arrival_residual':float(rr),'norm_residual':float(normres),'reversal_residual':float(inv)})
# arrival-time variance in units of offset X=2k−n; exact classical dephased control.
stats=[]
for n in (10,30,100,300,1000,2000):
    a=coeffs(n);pr=np.sum(abs(a)**2,axis=0);x=2*np.arange(n+1)-n
    assert abs(pr.sum()-1)<1e-10 and abs(pr@x)<1e-8
    var=pr@(x*x)
    # classical persistent steps, initial symmetric, rho=-1/2.
    rho=-.5;cv=n+2*sum((n-j)*rho**j for j in range(1,n))
    # independent implementation dephased recurrence
    b=np.ones((2,1))/2
    for j in range(n):
        z=p@b;b=np.zeros((2,z.shape[1]+1));b[0,:-1]=z[0];b[1,1:]=z[1]
    cvar=b.sum(0)@(x*x);assert abs(cvar-cv)<1e-8
    stats.append({'n':n,'quantum_variance':float(var),'variance_over_n2':float(var/n**2),'classical_variance':float(cvar),'classical_over_n':float(cvar/n)})
limit=1-np.sqrt(3)/2
assert abs(stats[-1]['variance_over_n2']-limit)<.001
# exact Fourier group velocity coefficient via integral
k=np.linspace(0,2*np.pi,100001);a=.5;g2=a*a*np.sin(k)**2/(1-a*a*np.cos(k)**2)
from scipy.integrate import trapezoid
assert abs(trapezoid(g2,k)/(2*np.pi)-limit)<1e-12
print(json.dumps({'local_dimension':N,'local_unitarity_residual':float(res),'torus_checks':checks,'variance':stats,'ballistic_limit':float(limit)},indent=2))
