"""Gauss-dressed mobile inelastic collision, exact on shell and finite wave packets."""
import json
import numpy as np
from scipy.sparse import diags, kron, coo_matrix
from scipy.sparse.linalg import expm_multiply
A,B,gap=1.,.43,.55
V=np.array([[.35,.70],[.70,-.2]])
def on_shell(P,q):
    J=abs(A+B*np.exp(1j*P)); phi=np.angle(A+B*np.exp(1j*P))
    E=-2*J*np.cos(q)
    z=(gap-E)/(2*J)
    if q<=0 or abs(z)>=1:return None
    qs=np.array([q,np.arccos(z)])
    vel=2*J*np.sin(qs)
    source=np.array([1.,0.]);iv=1j*np.diag(vel)
    t=np.linalg.solve(iv-V,iv@source);r=t-source
    p=np.array([abs(r)**2,abs(t)**2])*vel/vel[0]
    assert abs(sum(p.ravel())-1)<2e-14
    assert np.max(abs((-2*A*np.cos(phi+qs)-2*B*np.cos(P-phi-qs)+np.array([0,gap]))-E))<2e-14
    return p,phi,qs

def gauss():
    from itertools import product
    def charge(a,b):return [(j==a)-(j==b) for j in range(8)]
    def links(a,b):return np.cumsum(charge(a,b))[:-1]%3
    n=0
    for a,b in product(range(8),repeat=2):
        E=links(a,b)
        assert np.array_equal(np.diff(np.r_[0,E,0])%3,np.array(charge(a,b))%3)
        for da,db in [(1,0),(-1,0),(0,1),(0,-1)]:
            u,v=a+da,b+db
            if min(u,v)<0 or max(u,v)>7:continue
            d=(links(u,v)-E)%3
            assert np.count_nonzero(d)==1
            n+=1
    return n

def packet():
    R=230;r=np.arange(-R,R+1);n=len(r); xb=-62
    q0=1.; sd=13.; time=54.
    q=2*np.pi*np.fft.fftfreq(n)
    env=np.exp(-.25*((r-xb)/sd)**2+1j*q0*r);env/=np.linalg.norm(env)
    spectral=abs(np.fft.fft(env,norm='ortho'))**2
    Ps=np.linspace(-np.pi,np.pi,61,endpoint=False);ws=np.exp(-.5*((Ps-1.)/.2)**2);ws/=ws.sum()
    actual=np.zeros((2,2));guess=actual.copy();means=np.zeros((2,2,4))
    center=np.flatnonzero(r==0)[0]
    errE=0.;residual=0.;invalid=0.
    for P,w in zip(Ps,ws):
        if w<1e-12:continue
        J=abs(A+B*np.exp(1j*P));phi=np.angle(A+B*np.exp(1j*P))
        h=kron(diags([0,gap]),diags([np.ones(n)],[0])).tocsr()
        h+=kron(diags([1.,1.]),diags([-J*np.ones(n-1)]*2,[-1,1])).tocsr()
        h+=coo_matrix((V.ravel(),([center,center,n+center,n+center],[center,n+center,center,n+center])),shape=(2*n,2*n)).tocsr()
        state=np.r_[env,np.zeros(n)]
        out=expm_multiply(-1j*time*h,state)
        errE=max(errE,float(abs(np.vdot(out,h@out)-np.vdot(state,h@state))))
        out=out.reshape(2,n)
        residual+=w*float(np.sum(abs(out[:,abs(r)<=10])**2))
        for d,mask in enumerate([r<-10,r>10]):
            for s in range(2):
                spec=abs(np.fft.fft(out[s]*mask,norm='ortho'))**2
                k=(q+phi+np.pi)%(2*np.pi)-np.pi
                kb=(P-k+np.pi)%(2*np.pi)-np.pi
                actual[d,s]+=w*spec.sum()
                means[d,s]+=w*np.array([spec@k,spec@kb,spec@(-2*A*np.cos(k)),spec@(-2*B*np.cos(kb)+gap*s)])
        for Q,v in zip(q,spectral):
            if w*v<1e-14:continue
            x=on_shell(P,Q)
            if x is None:invalid+=w*v;continue
            guess+=w*v*x[0]
    assert errE<2e-11
    assert np.max(abs(actual-guess))<.015
    return dict(packet_probabilities=actual.tolist(),on_shell_packet_prediction=guess.tolist(),
                conditional_kA_kB_EA_EB=(means/actual[:,:,None]).tolist(),unresolved_center=residual,
                unused_closed_channel_weight=invalid, energy_drift=errE)

if __name__=='__main__':
    P=1.;q=1.;p,phi,qs=on_shell(P,q)
    k0=phi+q;E0=-2*A*np.cos(k0)
    rows=[]
    for d,sgn in [('reflect',-1),('transmit',1)]:
        for s in range(2):
            k=phi+sgn*qs[s]; ea=-2*A*np.cos(k);eb=-2*B*np.cos(P-k)+gap*s
            rows.append(dict(branch=d,excitation=s,kA=k,kB=P-k,E_A=ea,E_B=eb,energy_sum=ea+eb,momentum_sum=P,
                             delta_k_A=k-k0,delta_E_A=ea-E0))
    print(json.dumps(dict(Gauss_transitions=gauss(),plane_probabilities=p.tolist(),plane_observables=rows,**packet()),indent=2))
