"""Reciprocal fermion-loop mediator for the sign of the K5 tree-phase selector."""
import itertools as it, json
import numpy as np
from scipy.linalg import eigh
from math import sqrt
def lift(h,n):
    bas=list(it.combinations(range(len(h)),n)); idx={s:i for i,s in enumerate(bas)}
    H=np.zeros((len(bas),len(bas)),dtype=h.dtype)
    for col,s in enumerate(bas):
        for a,j in enumerate(s):
            rest=list(s);rest.pop(a)
            for i in range(len(h)):
                if i in rest:continue
                b=sum(k<i for k in rest);H[idx[tuple(sorted(rest+[i]))],col]+=h[i,j]*(-1)**(a+b)
    return H,bas
def mediator(d,t,w):
    B=t*np.array([[1,1],[1,w]],dtype=float)
    h=np.block([[np.zeros((2,2)),B.T],[B,d*np.eye(2)]])
    return lift(h,2)[0]
def f(d,x):return -2*x/(d+sqrt(d*d+4*x))
def control(d,t):
    HP=mediator(d,t,1); HM=mediator(d,t,-1)
    EP,VP=eigh(HP);EM,VM=eigh(HM)
    assert abs(EP[0]-f(d,4*t*t))<1e-8*max(1,abs(EP[0]))
    assert abs(EM[0]-2*f(d,2*t*t))<1e-8*max(1,abs(EM[0]))
    if VP[0,0]<0:VP[:,0]*=-1
    if VM[0,0]<0:VM[:,0]*=-1
    ov=float(VP[:,0]@VM[:,0]);gp=(f(d,4*t*t)-2*f(d,2*t*t))/2
    assert gp>0 and 0<ov<=1+1e-12
    err=4*abs(1-ov)+16/(d-2*gp-4) if d>2*gp+4 else None
    target=gp*12/125-gp*gp/(1-2*gp) if gp<.5 else None
    return dict(delta=d,t=t,g=gp,overlap=ov,mediator_gaps=[float(EP[1]-EP[0]),float(EM[1]-EM[0])],comparison_error_bound=err,tree_sector_lower_gap=target,certifies_lorentz=bool(err is not None and target is not None and target>2*err))
cases=[]
for d in [1.,10.,100.]:
    for ratio in [.02,.1,.4,1.,2.]:
        cases.append(control(d,ratio*d))
scale=[]
for d in [1e4,1e5,1e6,1e7,1e8]:
    scale.append(control(d,(.005*d**3)**.25))
assert scale[-1]['certifies_lorentz']
# full 210x6 physical comparator at moderate scale; h0 bare 4-N_cut.
edges=list(it.combinations(range(5),2));D=np.zeros((5,10))
for i,(a,b) in enumerate(edges):D[a,i]=1;D[b,i]=-1
Hcut,bas=lift(-D.T@D/5,4);H0=4*np.eye(len(bas))+Hcut
d=1e6;t=(.005*d**3)**.25
HP=mediator(d,t,1);HM=mediator(d,t,-1)
Ep=f(d,4*t*t);Em=2*f(d,2*t*t);c=(Ep+Em)/2;g=(Ep-Em)/2
rows=[]
for neg in [[],[0],[0,1,2],[0,1,2,3],[0,1,4,5]]:
    w=np.array([-1 if j in neg else 1 for j in range(10)])
    u=np.array([np.prod(w[list(s)]) for s in bas]);Us=np.diag(u)
    projected=float(eigh(H0+g*Us,subset_by_index=[0,0],eigvals_only=True)[0])
    # diagonalize mediator conditional blocks; this improves numerical scaling of ground calculation
    ep,vp=eigh(HP);em,vm=eigh(HM)
    V=[vp if x==1 else vm for x in u]
    W=np.zeros((1260,1260))
    for i in range(210):
        W[6*i:6*i+6,6*i:6*i+6]=np.diag((ep if u[i]==1 else em)-c)
        for j in np.flatnonzero(abs(H0[i])>1e-13):
            W[6*i:6*i+6,6*j:6*j+6]+=H0[i,j]*(V[i].T@V[j])
    assert np.max(abs(W-W.T))<1e-9
    actual=float(eigh(W,subset_by_index=[0,0],eigvals_only=True)[0]);err=abs(actual-projected)
    assert err<scale[2]['comparison_error_bound']+1e-8
    rows.append(dict(negative_edges=neg,projected_energy=projected,actual_energy=actual,discrepancy=err))
print(json.dumps(dict(mediator_controls=cases,scale_separation=scale,full_1260_cases=rows),indent=2))
