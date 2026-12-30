import numpy as np,json
def derivative(n,kind):
    a=2*np.pi/n
    if kind=='central':
      return lambda z:(np.roll(z,-1,axis=-1)-np.roll(z,1,axis=-1))/(2*a)
    k=np.fft.fftfreq(n,d=1/n);k[n//2]=0
    return lambda z:np.fft.ifft(1j*k*np.fft.fft(z,axis=-1),axis=-1).real
def ham(z,N,D,A=1.,B=1.,vg=.2,m2=.7):
    # Canonical variable order (lambda,P,phi,Pi,q,p); derivative gives functional gradient.
    l,P,phi,Pi,q,p=z; a=np.exp(-l); b=np.exp(l)
    dphi=D(phi);dq=D(q);dN=D(N)
    V=vg*phi**2/2; W=m2*q*q/2
    em=(A*p*p+B*dq*dq)/2
    hg=-N*a*P*Pi-dN*a*dphi+N*b*V
    hm=N*(a*em+b*W)
    grad=np.array([N*a*P*Pi+dN*a*dphi+N*b*V+N*(-a*em+b*W),
        -N*a*Pi,D(dN*a)+N*b*vg*phi,-N*a*P,
        -D(N*a*B*dq)+N*b*m2*q,N*a*A*p])
    return hg+hm,grad
def mom(z,v,D):
    l,P,phi,Pi,q,p=z
    density=P*D(l)+Pi*D(phi)-D(P)+p*D(q)
    grad=np.array([-D(v*P),v*D(l)+D(v),-D(v*Pi),v*D(phi),
      -D(v*p),v*D(q)])
    return v*density,grad
def bracket(g,f,dx):
    return float(dx*np.sum(g[::2]*f[1::2]-g[1::2]*f[::2]))
def integ(y,dx):return float(dx*np.sum(y))
def test(n,kind,A=1.,B=1.):
    dx=2*np.pi/n;x=np.arange(n)*dx;D=derivative(n,kind)
    z=np.array([.2*np.sin(x)+.1*np.cos(3*x),.4+.2*np.cos(2*x),.3*np.sin(2*x),.4*np.cos(x),.6*np.cos(2*x)+.2*np.sin(x),.7*np.sin(x)+.3*np.cos(3*x)])
    N=.9+.4*np.sin(x)+.1*np.cos(3*x); M=.8+.2*np.cos(2*x)+.3*np.sin(3*x)
    v=.5+.2*np.cos(x);w=.4*np.sin(2*x)+.3*np.cos(3*x)
    _,g=ham(z,N,D,A,B);_,h=ham(z,M,D,A,B)
    _,r=mom(z,v,D);_,s=mom(z,w,D)
    a=np.exp(-z[0]);S=a*a*(N*D(M)-M*D(N))
    pred_hh=integ(mom(z,S,D)[0],dx)
    pred_deformed=pred_hh+(A*B-1)*integ(S*z[5]*D(z[4]),dx)
    pred_dh=integ(ham(z,v*D(N),D,A,B)[0],dx)
    pred_dd=integ(mom(z,v*D(w)-w*D(v),D)[0],dx)
    return dict(n=n,kind=kind,A=A,B=B,hh=bracket(g,h,dx),hh_expected=pred_hh,
      hh_residual=abs(bracket(g,h,dx)-pred_hh),hh_deformed_residual=abs(bracket(g,h,dx)-pred_deformed),
      dh_residual=abs(bracket(r,g,dx)-pred_dh),dd_residual=abs(bracket(r,s,dx)-pred_dd))
def local_h(z,D,m2=.7,vg=.2):
    l,P,phi,Pi,q,p=z;a=np.exp(-l);b=np.exp(l)
    # integration-by-parts equivalent local normal density on a skew derivative
    return -a*P*Pi+D(a*D(phi))+b*vg*phi**2/2+a*(p*p+D(q)**2)/2+b*m2*q*q/2
def flow(n,kind,dt=.0005,T=.2):
    x=np.arange(n)*2*np.pi/n;D=derivative(n,kind)
    # Exact periodic continuum initial data, P'=π q', Phi'=lambda'=0.
    q=.3*np.sin(x);p=.2*np.cos(2*x)
    P=1+.03*(np.sin(x)+np.sin(3*x)/3)
    l=np.zeros(n);phi=np.zeros(n)
    Pi=(p*p+(.3*np.cos(x))**2+.7*q*q)/(2*P)
    z=np.array([l,P,phi,Pi,q,p])
    z0=z.copy(); N=1+.1*np.cos(x);v=.1*np.sin(x)
    def rhs(z):
      _,g=ham(z,N,D);_,r=mom(z,v,D);y=g+r
      f=np.empty_like(y);f[::2]=y[1::2];f[1::2]=-y[::2]
      return f
    def checks(z):
      return [float(np.max(np.abs(local_h(z,D)))),float(np.max(np.abs(mom(z,np.ones(n),D)[0])))]
    before=checks(z)
    for i in range(round(T/dt)):
      k1=rhs(z);k2=rhs(z+dt*k1/2);k3=rhs(z+dt*k2/2);k4=rhs(z+dt*k3)
      z+=dt*(k1+2*k2+2*k3+k4)/6
    # source reciprocity: same geometry and gravitational momenta, remove scalar q,p
    zz=z0.copy();zz[4:]=0
    matter_source=rhs(z0)[1]-rhs(zz)[1]
    predicted=N*(p*p+D(q)**2-.7*q*q)/2
    assert np.max(abs(matter_source-predicted))<1e-10
    l,P,phi,Pi,q,p=z; a=np.exp(-l);f=rhs(z)
    K=-a*Pi; Kdot=a*f[0]*Pi-a*f[3]
    curvature=2*((Kdot-v*D(K))/N+K*K-a*D(a*D(N))/N)
    curvature_residual=float(np.max(abs(curvature-.4*phi)))
    return dict(curvature_residual=curvature_residual,curvature_max=float(np.max(abs(curvature))),n=n,kind=kind,dt=dt,T=T,initial_residual=before,final_residual=checks(z),
      metric_log_change=float(np.max(abs(z[0]-z0[0]))),matter_change=float(np.max(abs(z[4]-z0[4]))),
      backreaction_Pdot_max=float(np.max(abs(matter_source))),backreaction_residual=float(np.max(abs(matter_source-predicted))))
def on_shell(n,A=1.,B=.45):
    x=np.arange(n)*2*np.pi/n;D=derivative(n,'spectral');dx=2*np.pi/n
    q=.3*np.sin(x);p=.2*np.cos(2*x);P=1+.03*(np.sin(x)+np.sin(3*x)/3)
    Pi=(A*p*p+B*D(q)**2+.7*q*q)/(2*P)
    z=np.array([np.zeros(n),P,np.zeros(n),Pi,q,p])
    N=np.ones(n);M=np.sin(x);v=D(M)
    _,g=ham(z,N,D,A,B);_,h=ham(z,M,D,A,B)
    # local H from all lapse tests; calculate for each vertex in quadrature.
    normal=np.array([ham(z,np.eye(n)[i],D,A,B)[0].sum() for i in range(n)])
    shift=mom(z,N,D)[0];br=bracket(g,h,dx)
    prediction=(A*B-1)*integ(v*p*D(q),dx)
    assert np.max(abs(normal))<1e-10 and np.max(abs(shift))<1e-10
    assert abs(br-prediction)<1e-10
    return dict(n=n,A=A,B=B,constraint_H=float(np.max(abs(normal))),constraint_D=float(np.max(abs(shift))),bracket=br,prediction=prediction,expected_analytic=(A*B-1)*.03*np.pi)
def high_modes(n):
    x=np.arange(n)*2*np.pi/n;D=derivative(n,'spectral');dx=2*np.pi/n
    k=n//2-1
    z=np.array([.12*np.sin(k*x),.4+.2*np.cos((k-1)*x),.3*np.sin((k-2)*x)/k,.2*np.cos(k*x),.2*np.cos(k*x)/k,.5*np.sin((k-1)*x)])
    N=.9+.4*np.sin(x)+.1*np.cos((k-1)*x)
    M=.8+.2*np.cos(2*x)+.3*np.sin(k*x)
    _,g=ham(z,N,D);_,h=ham(z,M,D)
    v=np.exp(-2*z[0])*(N*D(M)-M*D(N))
    actual=bracket(g,h,dx);pred=integ(mom(z,v,D)[0],dx)
    return dict(n=n,actual=actual,predicted=pred,residual=abs(actual-pred))
def mats(phi,q):
    th=q[0]+.3*phi; s=.4*q[1]; c=np.cos(th);t=np.sin(th)
    E=np.exp(s);F=np.exp(-s)
    def matrix(x,y):
      return np.array([[c*c*x+t*t*y,c*t*(x-y)],[c*t*(x-y),t*t*x+c*c*y]])
    return matrix(E,F),matrix(F,E)
def multimatter(phi,q,p,dq,a,b,scale=1.):
    A,B=mats(phi,q);B=scale*B
    em=.5*(np.einsum('in,ijn,jn->n',p,A,p)+np.einsum('in,ijn,jn->n',dq,B,dq))
    W=.2*q[0]**2+.3*q[1]**2+.15*(q[0]*q[1])**2
    return a*em+b*W,em,W,A,B
def multi_grad(z,N,D,scale=1.):
    l,P,phi,Pi,q1,p1,q2,p2=z;q=np.array([q1,q2]);p=np.array([p1,p2]);dq=D(q)
    aa=np.exp(-l);bb=np.exp(l)
    _,gr=ham(z[:6],N,D,A=0.,B=0.,m2=0.)
    H,em,W,A,B=multimatter(phi,q,p,dq,aa,bb,scale)
    g=np.zeros_like(z);g[:4]=gr[:4];g[0]+=N*(-aa*em+bb*W)
    eps=1e-27
    g[2]+=N*np.imag(multimatter(phi+1j*eps,q,p,dq,aa,bb,scale)[0])/eps
    for i in range(2):
      qc=q.astype(complex);qc[i]+=1j*eps
      g[4+2*i]=N*np.imag(multimatter(phi,qc,p,dq,aa,bb,scale)[0])/eps-D(N*aa*np.einsum('jn,jn->n',B[i],dq))
      g[5+2*i]=N*aa*np.einsum('jn,jn->n',A[i],p)
    return g
def multi_test(n,scale):
    x=np.arange(n)*2*np.pi/n;D=derivative(n,'spectral');dx=2*np.pi/n
    z=np.array([.2*np.sin(x),.4+.2*np.cos(2*x),.3*np.sin(2*x),.4*np.cos(x),.6*np.cos(2*x)+.2*np.sin(x),.7*np.sin(x)+.3*np.cos(3*x),.4*np.cos(x),.3*np.sin(2*x)])
    N=.9+.4*np.sin(x)+.1*np.cos(3*x); M=.8+.2*np.cos(2*x)+.3*np.sin(3*x)
    v=np.exp(-2*z[0])*(N*D(M)-M*D(N))
    actual=bracket(multi_grad(z,N,D,scale),multi_grad(z,M,D,scale),dx)
    gravity=integ(v*(z[1]*D(z[0])+z[3]*D(z[2])-D(z[1])),dx)
    matter=integ(v*(z[5]*D(z[4])+z[7]*D(z[6])),dx)
    expected=gravity+scale*matter
    assert abs(actual-expected)<1e-9
    return dict(n=n,scale=scale,actual=actual,standard=gravity+matter,expected=expected,residual=abs(actual-expected),standard_residual=abs(actual-gravity-matter))
def run():
    tests=[test(n,k) for k in ['central','spectral'] for n in [16,32,64,128,256]]
    broken=[test(n,'spectral',1.,.45) for n in [32,64,128]]
    flows=[flow(n,k) for k in ['central','spectral'] for n in [32,64,128]]
    time_control=[flow(64,'spectral',d) for d in [.004,.002,.001,.0005]]
    for t in tests:
      if t['kind']=='spectral' and t['n']>=64: assert max(t['hh_residual'],t['dh_residual'],t['dd_residual'])<1e-9
    assert all(t['hh_residual']>1e-3 and t['hh_deformed_residual']<1e-9 for t in broken if t['n']>=64)
    shells=[on_shell(n,1.,B) for n in [32,64] for B in [1.,.45,1.7]]
    high=[high_modes(n) for n in [16,32,64,128]]
    assert max(t['residual'] for t in high)>1e-3
    multi=[multi_test(n,s) for n in [64,128] for s in [1.,.7]]
    print(json.dumps(dict(multifield=multi,high_modes=high,on_shell=shells,brackets=tests,unequal_cone=broken,constrained_evolution=flows,time_step=time_control),indent=2))
if __name__=='__main__':run()

