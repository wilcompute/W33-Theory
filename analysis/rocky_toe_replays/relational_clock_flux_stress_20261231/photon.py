import json,math
import numpy as np
from scipy.integrate import quad
from scipy.special import ive
K=np.array([.31,.57,.43,.71])
beta=8.
R=int(np.exp(np.pi**2*beta/12)/512**.25-1)
B=R-1
kappa=1-4*np.sqrt(8*(R+1)**4*np.exp(-np.pi**2*beta/3))
A=(((1/np.tan(np.pi/(2*B)))**2/(B/2))/(R+1))**4
dw=4*np.sin(np.pi/(2*B))**2
c_beta=kappa*A*2/(np.sqrt(2)+np.sqrt(6*dw))**2
G3=quad(lambda t:ive(0,2*t)**3,0,np.inf,epsabs=1e-11)[0]
limit=4*G3*np.sum(np.sin(K[2:]/2)**2)
def one(b,smooth):
    k=(K[:,None]+2*np.pi*np.arange(b)[None,:])/b
    s=4*np.sin(k/2)**2
    S2=(np.sin(K[:,None]/2)/np.sin(k/2))**2
    upper=math.log(100/s.min(axis=1).sum())
    if smooth:
        # scaled per-axis weights to avoid cancellation/overflow; product probability masses ≤1
        p=S2.copy()/b**2
        p[2:]**=2
        def integr(u):
            t=np.exp(u);g=p*np.exp(-t*s)
            H=g.sum(axis=1);J=(g*s).sum(axis=1)
            return t*H[0]*H[1]*(J[2]*H[3]+H[2]*J[3])
        return quad(integr,-32,upper,epsabs=1e-9,epsrel=1e-9,limit=200)[0]
    def integr(u):
        t=np.exp(u);g=np.exp(-t*s)
        H=g.sum(axis=1);J=(g*S2).sum(axis=1)
        return 4*t*H[0]*H[1]*(np.sin(K[2]/2)**2*H[2]*J[3]+np.sin(K[3]/2)**2*H[3]*J[2])/b**4
    return quad(integr,-32,upper,epsabs=1e-9,epsrel=1e-9,limit=200)[0]
def direct(b):
    k=(K[:,None]+2*np.pi*np.arange(b)[None,:])/b
    s=4*np.sin(k/2)**2
    S2=(np.sin(K[:,None]/2)/np.sin(k/2))**2
    lam=s[0,:,None,None,None]+s[1,None,:,None,None]+s[2,None,None,:,None]+s[3,None,None,None,:]
    x=(s[2,None,None,:,None]+s[3,None,None,None,:])/lam
    W=S2[2,None,None,:,None]*S2[3,None,None,None,:]/b**4
    A=x*W
    factor=np.prod(1) * S2[0,:,None,None,None]*S2[1,None,:,None,None]*S2[2,None,None,:,None]*S2[3,None,None,None,:]/b**8
    return float(A.sum()),float((A*factor).sum())
out={'K':K.tolist(),'green3_at_origin':G3,'sharp_gaussian_limit_per_b':limit,
     'prior_actual_compact_c_beta':float(c_beta),'scales':{}}
for b in (4,8,16,32,64,128,256,512):
    sharp,smooth=one(b,False),one(b,True)
    if b<=16:
        assert np.allclose([sharp,smooth],direct(b),rtol=1e-8)
    lower=beta*c_beta*b*np.sin(K[3]/2)**2/(8*np.pi**2)
    assert smooth<=1+1e-10 and beta*sharp>=lower
    out['scales'][b]={'sharp_gaussian':sharp,'sharp_gaussian_per_b':sharp/b,
                     'smoothed_gaussian':smooth,'actual_fixed_beta_sharp_lower':float(lower)}
assert abs(out['scales'][512]['sharp_gaussian_per_b']/limit-1)<.04
print(json.dumps(out,indent=2))
