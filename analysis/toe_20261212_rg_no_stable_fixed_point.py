"""Exact dual certificate of universal one-loop instability, if inequality passes."""
from pathlib import Path
import sympy as s
import numpy as np
import json
data=Path(__file__).resolve().parents[1]/'data'
j=json.loads((data/'toe_20261212_eight_invariant_rg_algebra.json').read_text(encoding='utf-8-sig'))
j2=json.loads((data/'toe_20261212_rg_gradient_certificate.json').read_text())
G=s.Matrix(j2['metric']).applyfunc(s.Rational);Gi=G.inv()
B=[list(map(s.Rational,v)) for v in j['beta_structure_constants']]
L=[s.Matrix(8,8,lambda k,l:B[8*i+l][k]) for i in range(8)]
assert all(G*A==A.T*G for A in L)
# Orthogonalizing the metric numerically is only used to FIND a rational test.
Gn=np.array(G,float);ev,U=np.linalg.eigh(Gn);S=(U*np.sqrt(ev))@U.T;Si=(U/np.sqrt(ev))@U.T
Ls=np.array([S@np.array(A,float)@Si for A in L])
M=np.einsum('ik,ijl->kjl',Si,Ls);M=(M+M.transpose(0,2,1))/2
W=np.eye(8)/8
for it in range(5000):
    v=np.einsum('ijk,jk->i',M,W);grad=np.einsum('i,ijk->jk',v,M)
    _,V=np.linalg.eigh(grad);Q=np.outer(V[:,0],V[:,0]);dv=np.einsum('ijk,jk->i',M,Q-W)
    step=np.clip(-v@dv/max(dv@dv,1e-30),0,1);W+=step*(Q-W)
    if 60*v@v<.8:break
print('dual numerical',it,60*v@v,flush=True)
ev,U=np.linalg.eigh(W);q=Si@U@np.diag(np.sqrt(np.maximum(ev,0)))
R=s.Matrix(np.rint(q*1e8).astype(int).tolist())
a=s.trace(R.T*G*R);b=s.Matrix([2*s.trace(R.T*G*A*R) for A in L])
ratio=s.factor(15*(b.T*Gi*b)[0]/a**2)
# Universal bound ||lambda||_F² <= N/8 for real fixed points, lambda scaled by epsilon.
# Stable would imply a <= b.g, but Cauchy gives b.g <= a sqrt(ratio).
assert ratio<1
out=dict(integer_test_vectors=[list(map(int,R[:,i])) for i in range(8)],
         ratio_squared=str(ratio),ratio_squared_float=float(ratio),
         upper_bound_weighted_J_eigenvalue=float(s.sqrt(ratio)-1),
         theorem='all real one-loop fixed points in eight-invariant scalar subspace have a negative beta-Jacobian eigenvalue',norm_bound='N/8=15')
print(out,flush=True)
(data/'toe_20261212_rg_no_stable_fixed_point.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
