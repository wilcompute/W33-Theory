import numpy as np
from scipy.special import expn
from decimal import Decimal, getcontext
from itertools import product
import json
getcontext().prec=50
D=Decimal
h=D('6.62607015e-34'); e=D('1.602176634e-19'); c=D(299792458)
a=D(152247)/D(1111); obs=D('137.035999177'); r=2/a; Z=r*h/e**2
assert abs(c*c*(Z/c)/(c*Z)-1)<D('1e-48')
errs=[]
for L in (3,4,5,8):
    for k in product(range(L), repeat=3):
        q=2*np.sin(np.pi*np.array(k)/L)
        C=np.array([[0,-q[2],q[1]],[q[2],0,-q[0]],[-q[1],q[0],0]])
        ev=np.linalg.eigvalsh(C.T@C)
        errs.append(float(np.max(abs(ev-[0,q@q,q@q]))))
assert max(errs)<1e-12
A=np.array([[0,1,0],[0,0,1],[0,0,0]],float); B=np.zeros((3,3)); B[2,0]=1
carry=[]
for rdig in range(1,6):
    N=3**rdig; S=np.zeros((N,N))
    for j in range(rdig):
        T=np.array([[1.]])
        for i in range(rdig-1,-1,-1):T=np.kron(T,np.eye(3) if i>j else A if i==j else B)
        S+=T
    H=np.diag(np.arange(N)); lowering=S@np.diag(np.sqrt(np.arange(N)))
    assert np.array_equal(S,np.diag(np.ones(N-1),1))
    E=lowering@lowering.T-lowering.T@lowering-(np.eye(N)-N*np.diag([0]*(N-1)+[1]))
    carry.append([rdig,N,float(np.max(abs(E))),float(np.max(abs(H@lowering-lowering@H+lowering)))])
l=np.arange(1500,dtype=float); rows=[]
for t in (.01,.0025,.000625):
    s=np.sum((l+1)*(l+2)*(2*l+3)/6*np.exp(-t*l*(l+3)))
    v=np.sum(l*(l+3)*(2*l+3)/2*np.exp(-t*(l+1)*(l+2)))+s-1
    rows.append([t,(6*t*t*(v-2*s)-2)/t,(6*t*t*(v-s)-3)/t])
t=1/np.sqrt(3); s=np.sqrt(2/3); U=t*np.eye(6); U[2,5]=s; U[5,2]=-s
K=np.array([[U[i,a]*U[j,b]+U[i,b]*U[j,a] for a,b in product(range(3),range(3,6))] for i,j in product(range(3),range(3,6))]); target=np.diag([1]*8+[-1])/3
assert np.max(abs(K-target))<1e-14
metrics=[]
for t1,t2,t3 in ((.01,1,100),(.001,1,500),(1,10,1000),(.0001,1,10000)):
    a0=t1;b=np.sqrt(t2*(t1+t2)/2); M=np.array([[0,a0,b],[a0,0,b],[b,b,0]])
    ev,Q=np.linalg.eigh(M); k=np.ones(3);k[np.argmax(ev)]=(t1+t2)/t3
    C=(Q*(1/np.sqrt(k)))@Q.T; Kmetric=(Q*k)@Q.T
    target=np.linalg.svd(C@M@C,compute_uv=False)[::-1]
    assert np.max(abs(target-[t1,t2,t3]))<1e-8
    metrics.append([t1,t2,t3,float(np.linalg.cond(Kmetric)),target.tolist()])
from fractions import Fraction as F
res=[]
for v,k,r,s in ((40,12,2,-4),(45,12,3,-3)):
    b=(F(1,k-r)-F(1,k-s))/(r-s); aa=F(1,k-r)-r*b
    res.append([v,str(2*(aa-b)),str(2*aa)])
print(json.dumps(dict(alpha_inverse=str(a),sigma=str((a-obs)/D('0.000000021')),impedance=str(Z),max_curl_error=max(errs),carry=carry,heat=rows,optical_error=float(np.max(abs(K-np.diag([1]*8+[-1])/3))),metrics=metrics,resistance=res),indent=2))
