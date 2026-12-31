import numpy as np
from scipy.optimize import least_squares
import json
m=np.array([[.00123,.620,168.26],[.00267,.05316,2.839],[.00048307,.101766,1.72856]])
lam,A,rho,eta=.22501,.826,.1591,.3523
s23=A*lam**2
z=(rho+1j*eta)*lam*s23*np.sqrt(1-s23**2)/np.sqrt(1-lam**2)/(1-(rho+1j*eta)*s23**2)
target=np.r_[(m[:2,:2]/m[:2,2:]).flatten(),lam,s23,abs(z),np.angle(z)]
def mix(V):
    c=np.sqrt(1-abs(V[0,2])**2)
    a,b,d=abs(V[0,1])/c,abs(V[1,2])/c,abs(V[0,2])
    # -Vud Vub* / Vcd Vcb* -> s13 exp(i delta)
    w=-V[0,0]*V[0,2].conj()/(V[1,0]*V[1,2].conj())
    return np.array([a,b,d,np.angle(w/(1-w*b*b))])
def matrix(h,r=9):
    a,b,c=h
    return np.array([[r*a,c,b],[c,r*b,a],[b,a,r*c]])
def diag(h,l,t,r=9):
    Y=matrix(h,r)*np.exp2(-np.r_[l,0][:,None]*np.log2(3))*3.**(-np.r_[t,0])
    U,S,_=np.linalg.svd(Y)
    return S[::-1],U[:,::-1]
def model(x,p,r=9,detail=False):
    u=[];rat=[];hs=[]
    for j,y in enumerate(x.reshape(2,4)):
        h=np.r_[np.exp(y[:2]+1j*y[2:]),1.]
        s,v=diag(h,p[:2],p[2+j*2:4+j*2],r)
        u.append(v);rat.extend(s[:2]/s[2]);hs.append(h*m[j,2]/s[2])
    V=u[0].conj().T@u[1]
    if detail:return dict(heights_GeV=[[[a.real,a.imag] for a in h] for h in hs],absV=abs(V).tolist())
    return np.r_[rat,mix(V)]
def diff(obs):
    return np.r_[np.log(np.maximum(obs[:7],1e-20)/target[:7]),np.angle(np.exp(1j*(obs[7]-target[7])))]
def solve(p,x,r=9,n=250):
    f=lambda x:diff(model(x,p,r))
    return least_squares(f,x,max_nfev=n,gtol=1e-11)
