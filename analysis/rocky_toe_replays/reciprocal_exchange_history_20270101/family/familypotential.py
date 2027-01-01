import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
P=Path(__file__).parent
f=np.eye(3)-1/3; z=np.zeros(3)
W=np.array([np.r_[f[i],-f[j],z] for i in range(3) for j in range(3)]+[np.r_[z,f[i],-f[j]] for i in range(3) for j in range(3)]+[np.r_[-f[j],z,f[i]] for i in range(3) for j in range(3)])
B=np.linalg.svd(W)[2][:6]; W=W@B.T
R=np.array([np.r_[tuple((f[i]-f[j]) if c==k else z for c in range(3))] for k in range(3) for i in range(3) for j in range(3) if i!=j]+[s*np.r_[f[i],f[j],f[k]] for i in range(3) for j in range(3) for k in range(3) for s in (1,-1)])@B.T
W2=W*np.sqrt(2/(R[0]@R[0])); f3=np.array([[1,1],[-1,1],[0,-2]])/np.sqrt([2,6])
M=np.array([np.r_[w,g] for w in W2 for g in f3])
I=0; J=next(k for k in range(27) if abs(W[k]@W[0]-(W[0]@W[0])/4)<1e-9)
A1,A2=M[3*I],M[3*J+1]
CO=((7/9*abs(M@A1)+2/9*abs(M@A2))/2).reshape(27,3)
HH=(abs(R@W[I])<1e-9)&(abs(R@W[J])<1e-9)
K=1.32934/np.pi**2.5/(2*np.pi)**4
F=np.linspace(0,1,401); Q=np.linspace(1e-4,6,3001)
c=np.exp(-2*np.pi*Q)[:,None]; S=(1-c*c)/(2*(1+c*c-2*c*np.cos(2*np.pi*F)))
def splines(cost):
  C=(cost*CO).round(12); ret=[]
  for m in np.unique(C):
    if m<=0:continue
    y=np.trapezoid(Q[:,None]**3*(np.log(1+m*S/Q[:,None])-np.log(1+m/2/Q[:,None])),Q,axis=0)/8/np.pi**2
    y[-1]=y[0]; ret.append((*np.where(C==m),CubicSpline(F,y,bc_type='periodic')))
  return ret
# Family phase basis coordinates (x,y,-x-y), optional family-root coefficient b.
def evaluator(cost,ns=1,b=0,N=12):
  sp=splines(cost); k=np.arange(1,N+1)[:,None]
  D=np.array([[1.,0.],[0.,1.],[-1.,-1.]])
  E=np.array([D[i]-D[j] for i in range(3) for j in range(3) if i!=j])
  def v(t):
    x=D@t[6:]; a=R@t[:6]; w=W@t[:6]; p=w[:,None]+2*np.pi*x
    sa=k*a; sm=k*p.reshape(1,-1)
    v=K*(5*(np.cos(sa)/k**5.).sum()+(16-2*ns)*(np.cos(sm)/k**5.).sum())
    gg=-(np.sin(sm)/k**4.).sum(0).reshape(27,3)*K*(16-2*ns)
    g=np.r_[-K*5*(np.sin(sa)/k**4.).sum(0)@R+gg.sum(1)@W,2*np.pi*gg.sum(0)@D]
    for i,j,s in sp:
      u=(p[i,j]/2/np.pi)%1; v+=ns*s(u).sum(); h=ns*s(u,1); g[:6]+=h@W[i]/(2*np.pi);g[6:]+=h@D[j]
    if b:
      aa=2*np.pi*E@t[6:]; v+=K*b*(np.cos(k*aa)/k**5.).sum();g[6:]+=-K*b*2*np.pi*(np.sin(k*aa)/k**4.).sum(0)@E
    return float(v),g
  return v
def count(t):
  un=abs(np.exp(1j*R@t[:6])-1)<.05; ph=(W@t[:6]/2/np.pi)[None,:]+np.array([t[6],t[7],-t[6]-t[7]])[:,None] # shape3x27
  return int(4+(un&HH).sum()),(abs(ph-np.round(ph))<.012).sum(1).tolist()
