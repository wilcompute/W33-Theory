"""Can the affine instanton descend while staying in the Gram cone?"""
from toe_20261217_cone20 import P,D,N
from pathlib import Path
import numpy as np,json,cvxpy as cp
from scipy.linalg import null_space
w=np.array(json.loads(Path(__file__).with_name('toe_20261218_rank27.json').read_text())['weights'])
H=N.T@(P-(w@D).reshape(-1,40,40)//4)@N/72
Z=np.linalg.svd((H-np.eye(15)/3).reshape(27,-1),full_matrices=False)[2][:20]
j=np.where(w@w[0]==6)[0][0]
A,B=H[0],H[j]
K=null_space(A+B,rcond=1e-8)
print('kernel',K.shape)
rows=[]
for a in [.25,.5]:
    u=(1-a)*A+a*B
    f=(2*u-np.eye(15))@(u@u-u)-.75*a*(1-a)*(1-2*a)*(B-A)
    x=cp.Variable(20)
    V=cp.reshape(x@Z,(15,15),order='C')
    prob=cp.Problem(cp.Minimize(x@(Z@f.ravel())),[cp.norm(x)<=1,K.T@V@K>>0])
    val=prob.solve(solver='CLARABEL')
    print(a,val)
    rows.append(dict(t=a,value=val))
# optimize a PSD quadratic Bezier trial arc for the zero-energy Jacobi action
from scipy.optimize import minimize
q,r=np.polynomial.legendre.leggauss(32)
u=(q[:,None,None]+1)/2
def action(z):
    C=(A+B)/2+(z@Z).reshape(15,15)
    M=(1-u)**2*A+2*u*(1-u)*C+u*u*B
    d=2*((1-u)*(C-A)+u*(B-C))
    return float((r/2)@(np.linalg.norm(d,axis=(1,2))*np.linalg.norm(M@M-M,axis=(1,2))))
# Search the convex hull of the 27 vertices.
U=(H-(A+B)/2).reshape(27,-1)@Z.T
res=minimize(lambda y:action(y@U),np.ones(27)/27,bounds=[(0,1)]*27,constraints=dict(type='eq',fun=lambda y:y.sum()-1),method='SLSQP',options=dict(ftol=1e-12))
print(res.success,res.fun,res.x)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(feasible_derivatives=rows,arc=res.fun,weights=res.x.tolist()),indent=2)+'\n')
