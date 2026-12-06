import numpy as np

def replay(n, lam, bad=0.):
    dx=2*np.pi/n
    x=np.arange(n)*dx
    def d(y): return (np.roll(y,-1)-np.roll(y,1))/(2*dx)
    a=1.14+.19*np.cos(x)+.11*np.sin(2*x)
    b=1.32+.16*np.sin(x)+.06*np.cos(3*x)
    f=.57+.26*np.cos(x)+.19*np.sin(3*x+.23)
    A=.13+.27*np.sin(2*x)+.15*np.cos(3*x)
    B=.24+.34*np.cos(x+.21)+.15*np.sin(3*x)
    p=.28+.22*np.sin(x+.38)+.17*np.cos(2*x)
    y=np.array([a,b,f,A,B,p])
    N=1+.24*np.cos(2*x)+.11*np.sin(3*x)
    M=1+.35*np.sin(x+.14)+.17*np.cos(3*x-.36)
    w=N*d(M)-M*d(N)
    D=lambda y:y[4]*d(y[1])-y[0]*d(y[3])+y[5]*d(y[2])
    def H(y,N,omit=False):
        a,b,f,A,B,p=y
        s=d(f)/a
        pi=p/(a*b*b)
        v=pi.copy()
        for i in range(8):
            X=(v*v-s*s)/2
            PX=1+2*lam*X
            v-=(v*PX-pi)/(PX+2*lam*v*v)
        X=(v*v-s*s)/2
        P=X+lam*X*X-.15*f**4
        PX=1+2*lam*X
        assert min(PX)>0 and max(abs(v*PX-pi))<1e-12
        ga=N*(A*A/(8*b*b))+(4*d(N)*b*d(b)+2*N*d(b)**2)/(a*a)
        gb=N*(-a*A*A/(4*b**3)+A*B/(4*b*b))-4*d(N)*d(b)/a+d((4*d(N)*b+4*N*d(b))/a)
        if not omit:
            ga-=N*b*b*(P+PX*s*s)
            gb-=N*2*a*b*P
            gb+=bad*N*2*b*f**4
        gf=N*(.6*a*b*b*f**3+4*bad*b*b*f**3)-d(N*b*b*PX*s)
        HA=N*(a*A/(4*b*b)-B/(4*b)); HB=-N*A/(4*b); hp=N*v
        energy=dx*sum(N*(a*A*A/(8*b*b)-A*B/(4*b)-2*d(b)**2/a+p*v-a*b*b*P+bad*b*b*f**4)-4*d(N)*b*d(b)/a)
        return np.array([ga,gb,gf,HA,HB,hp]),energy
    def shift(y,Q,dependent=False):
        a,b,f,A,B,p=y
        g = -Q*d(A)-(2*Q*D(y)/a if dependent else 0)
        return np.array([g,-d(Q*B),-d(Q*p),d(Q*a),Q*d(b),Q*d(f)])
    def J(g):return np.concatenate([g[3:],-g[:3]])
    def PB(g,h):return dx*np.sum(g*J(h))
    gN,_=H(y,N);gM,_=H(y,M)
    s=w/a**2
    pred=dx*sum(s*D(y))
    hh=PB(gN,gM)-pred
    vshift=.31*np.sin(2*x+.44)+.35*np.cos(x)
    hd=PB(gN,shift(y,vshift))+H(y,vshift*d(N))[1]
    hd_exact=-bad*dx*sum(N*d(vshift)*b*b*f**4)
    target=J(shift(y,s,True))
    wrong=J(shift(y,s,False))
    def VF(y,Z,omit):return J(H(y,Z,omit)[0])
    eps=2e-6
    def loop(omit):
        rN=VF(y,N,omit);rM=VF(y,M,omit)
        return (VF(y+eps*rM,N,omit)-VF(y-eps*rM,N,omit)-VF(y+eps*rN,M,omit)+VF(y-eps*rN,M,omit))/(2*eps)
    norm=lambda z:np.sqrt(np.mean(z*z))
    S=lambda z:J(shift(z,vshift))
    rS=S(y)
    rN=VF(y,N,False)
    mixed=(VF(y+eps*rS,N,False)-VF(y-eps*rS,N,False)-S(y+eps*rN)+S(y-eps*rN))/(2*eps)
    baseline=-J(H(y,vshift*d(N))[0])
    anomaly=np.array([np.zeros(n),-2*bad*N*d(vshift)*b*f**4,-4*bad*N*d(vshift)*b*b*f**3,np.zeros(n),np.zeros(n),np.zeros(n)])
    return hh,hd,hd_exact,norm(loop(False)-target)/norm(target),norm(loop(True)-target)/norm(target),norm(loop(False)-wrong)/norm(target),norm(mixed-baseline)/norm(baseline),norm(mixed-baseline-J(anomaly))/norm(baseline)

if __name__=="__main__":
    print("Nsites lambda noncovariant_coeff H-H residual H-D anomaly predicted_anomaly correct_loop_error no_recoil_error frozen_shift_error mixed_naive mixed_plus_anomaly")
    for n in (32,64,128,256,512):
        for lam,bad in ((0.,0.),(.22,0.),(.22,.37)):
            print(n,lam,bad,*("%.9g"%a for a in replay(n,lam,bad)))
    hh,hd,hd_exact,good,norecoil,frozen,mixednaive,mixedtrue=replay(512,.22,.37)
    assert abs(hh)<1e-4 and abs(hd-hd_exact)<3e-5
    assert abs(hd)>.01 and good<1e-3 and norecoil>.01 and frozen>.01 and mixednaive>.01 and mixedtrue<1e-3
