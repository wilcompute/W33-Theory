"""From oscillator displacement to binding, spectral lines and infrared memory overlap."""
import json,numpy as np
def run():
    # Discrete shell generator uses n(n+1) unit bonds in parallel.
    n=np.arange(1,81,dtype=float)
    c=n*(n+1)
    D=np.diag(c+np.r_[0,c[:-1]])-np.diag(c[:-1],1)-np.diag(c[:-1],-1)
    D[-1,-1]+=80-c[-1] # exterior admittance
    R=np.linalg.inv(D)
    assert np.max(abs(R-1/np.maximum.outer(n,n)))<1e-12
    # Ground-state log overlap for a static displacement at unit stiffness, coupling and hbar.
    ir=[]
    for L in (16,32,64,128,256):
        k=2*np.pi*np.arange(L)/L
        t=2-2*np.cos(k)
        mono=dip=0.
        for i,v in enumerate(t):
            d=v+t[:,None]+t[None,:]
            if not i:d[0,0]=np.inf
            term=np.sum(d**-1.5)/(4*L**3)
            mono+=term;dip+=term*v
        ir.append([L,float(mono),float(dip)])
    slope=(ir[-1][1]-ir[-2][1])/np.log(2)
    assert abs(slope*8*np.pi**2-1)<.001
    # Collective angle quantization with inertia scale J, inverse width mu
    J=1.3;mu=.6
    levels=[mu*np.sqrt(4*J*J+q*q) for q in range(6)]
    return dict(shell_error=float(np.max(abs(R-1/np.maximum.outer(n,n)))),logs=ir,
        inferred_G=slope*2*np.pi,static_G=1/(4*np.pi),levels=levels)
if __name__=='__main__':print(json.dumps(run(),indent=2))
