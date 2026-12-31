import numpy as np,json
from scipy.integrate import solve_ivp
from itertools import product
D=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]])
A=np.einsum("ia,ib->iab",D,D)
idx=([0,1,2,0,0,1],[0,1,2,1,2,2])
B=A[:,idx[0],idx[1]].T
J=np.linalg.inv(B.T)
I=np.ones(6)/8
g=lambda q:np.einsum("i,iab->ab",q,A)
def P(p):
 v=(J@p)/[1,1,1,2,2,2]
 return np.array([[v[0],v[3],v[4]],[v[3],v[1],v[5]],[v[4],v[5],v[2]]])
def K(q,p):
 z=g(q)@P(p);return (np.trace(z@z)-np.trace(z)**2/2)/np.sqrt(np.linalg.det(g(q)))
G=g(I);u=np.array([1,0,0]);Z=np.linalg.inv(G)-np.outer(u,u)/(u@G@u)
v=B.T@(Z[idx]*[1,1,1,2,2,2]);v/=np.linalg.norm(v)
H=np.array([[K(I,a+b)-K(I,a)-K(I,b) for b in np.eye(6)] for a in np.eye(6)])
Q=(np.diag(1/I)+np.ones((6,6))/(1-I.sum()))/4
assert abs(K(I,v))<1e-12 and np.linalg.norm(H@v)>1e-4
def flow(t,y):
 q,p=y[:6],y[6:]
 eye=np.eye(6)*1e-24j
 return np.r_[[K(q,p+x).imag/1e-24 for x in eye],[-K(q+x,p).imag/1e-24 for x in eye]]
def spline(x):
 n=int(np.floor(x));t=x-n
 return {n+j:np.sqrt(w/6) for j,w in zip((-1,0,1,2),((1-t)**3,4-6*t*t+3*t**3,1+3*t+3*t*t-3*t**3,t**3))}
def fid(y):
 q,p=y[:6],y[6:]
 a=np.r_[np.sqrt((1-q.sum())*(1-I.sum())),np.sqrt(q*I)*np.exp(1j*p)].sum()
 ref=spline(0)
 for x in p/(2*np.pi): a*=sum(w*spline(x).get(k,0) for k,w in ref.items())
 return abs(a)**2
t=.05;pred=t*t*(H@v)@Q@(H@v); rows=[]
for e in (.01,.003,.001):
 y=np.r_[I,e*v];f=solve_ivp(flow,[0,t],y,rtol=1e-12,atol=1e-14).y[:,-1]
 assert abs(K(f[:6],f[6:]))<1e-13
 loss=fid(y)-fid(f);assert loss>0 and abs(loss/e**2/pred-1)<.15
 rows.append(dict(e=e,loss=loss,scaled=loss/e**2,constraint=float(K(f[:6],f[6:]))))
print(json.dumps(dict(null_K=K(I,v),Hv_norm=np.linalg.norm(H@v),pred_scaled=pred,rows=rows),indent=2))
