"""Cut/cycle Kato holonomy of tetrahedral exchange weights. Python numpy/scipy/sympy."""
import itertools as it,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import sympy as s
E=list(it.combinations(range(4),2));B=s.Matrix(3,6,lambda i,j:int(i==E[j][0])-int(i==E[j][1]))
D=[s.diag(*[int(i==j) for i in range(6)]) for j in range(6)]
pairs=list(it.combinations(range(6),2))
def exact(z):
    C=B*s.diag(*z);P=C.T*(C*C.T).inv()*C;Q=s.eye(6)-P
    R=[];I=[];rp=[];rq=[]
    for e,f in pairs:
        a,b=D[e],D[f];X=P*a*Q*b*P;Y=Q*a*P*b*Q
        rp.append(X-X.T);rq.append(Y-Y.T);R.append(s.Matrix(list(rp[-1]+rq[-1])))
    for e,f in it.product(range(6),repeat=2):
        a,b=D[e],D[f];X=P*a*Q*b*P;Y=Q*a*P*b*Q
        I.append(s.Matrix(list(X+X.T-Y-Y.T)))
    R=s.Matrix.hstack(*R);I=s.Matrix.hstack(*I)
    return P,Q,R,I,rp,rq
P,Q,R,I,rp,rq=exact([1]*6);_,cols=R.rref();assert len(cols)==6
# Find closed loops whose leading generators are the first nonzero individual cut/cycle curvature.
k=next(i for i in range(15) if rp[i]!=s.zeros(6))
targets=[rp[k],rq[k]]
coeffs=[]
for M in targets:
    sub=R[:,list(cols)];c=sub.gauss_jordan_solve(s.Matrix(list(M)))[0];assert sub*c==s.Matrix(list(M));coeffs.append(c)
assert targets[0]!=s.zeros(6) and targets[1]!=s.zeros(6)
# full Lie rank in complex family: real skew (6) + imaginary symmetric traceless relative (11).
# rank over rationals; a single unequal exchange amplitude restores full curvature span.
P2,Q2,R2,I2,_,_=exact([1,1,2,1,1,1])
ranks=[R.rank(),I.rank(),R2.rank(),I2.rank()];assert ranks==[6,9,6,11]
BN=np.array(B,float);P0=np.array(P,float);Q0=np.array(Q,float);eye=np.eye(6)
def projector(x):
    C=BN*np.exp(x)[None,:];return C.T@np.linalg.solve(C@C.T,C)
def segment(x,x1,W):
    v=x1-x;D=np.diag(v)
    def fun(t,y):
        p=projector(x+t*v);q=eye-p;dp=q@D@p+p@D@q
        return ((dp@p-p@dp)@y.reshape(6,6)).ravel()
    return solve_ivp(fun,[0,1],W.ravel(),rtol=2e-11,atol=2e-13).y[:,-1].reshape(6,6)
def loop(e,f,a,W):
    x0=np.zeros(6);xe=x0.copy();xe[e]=a;xf=x0.copy();xf[f]=a
    for x,y in zip([x0,xe,xe+xf,xf],[xe,xe+xf,xf,x0]):W=segment(x,y,W)
    return W
rows=[]
for target,c in zip(targets,coeffs):
    tar=np.array(target,float)
    for eps in [.08,.04,.02,.01]:
        W=eye.copy()
        for idx,a in zip(cols,c):
            if a==0:continue
            e,f=pairs[idx]
            if a<0:e,f=f,e
            W=loop(e,f,eps*np.sqrt(abs(float(a))),W)
        # Kato transport around closed loop has minus curvature sign.
        err=np.linalg.norm((W-eye)/eps**2+tar)
        desired=P0 if np.linalg.norm(P0@tar)>0.01 else Q0
        other=eye-desired
        leakage=np.linalg.norm(other@(W-eye)@other)/eps**2
        rows.append(dict(target='cut' if desired is P0 else 'cycle',eps=eps,error=err,other_scaled=leakage,orthogonality=float(np.max(abs(W.T@W-eye))),band_mixing=float(np.max(abs(P0@W@Q0)))))
    assert rows[-1]['error']<rows[-4]['error'] and rows[-1]['error']<.02
result=dict(edges=E,ranks=dict(equal_real=ranks[0],equal_complex_mixed=ranks[1],unequal_real=ranks[2],unequal_complex_mixed=ranks[3]),selected_curvature_pairs=[pairs[i] for i in cols],target_coefficients=[[str(x) for x in c] for c in coeffs],finite_loops=rows)
p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
