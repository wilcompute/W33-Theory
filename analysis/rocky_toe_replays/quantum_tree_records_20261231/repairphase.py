"""Exact protection/response compatibility test for the K4 tree/cotree code."""
import itertools as it
import json
import numpy as np
import sympy as sp
from scipy.linalg import expm
edges=list(it.combinations(range(4),2)); v=sp.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
D=sp.Matrix.hstack(*[(v[i,:]-v[j,:]).T for i,j in edges])
S=sp.zeros(6)
for i,e in enumerate(edges):S[i,edges.index(tuple(j for j in range(4) if j not in e))]=[1,-1,1,1,-1,1][i]
basis=list(it.combinations(range(6),3));C=sp.Matrix([[D[:,list(e)].det()/64,(D*S)[:,list(e)].det()/64] for e in basis])
assert C.T*C==sp.eye(2)
check=0
for i,j in it.combinations(range(6),2):
    p=sp.diag(*[int(i in t and j in t) for t in basis]);K=C.T*p*C
    expected=sp.Rational(1,4) if not set(edges[i])&set(edges[j]) else sp.Rational(3,16)
    assert K==expected*sp.eye(2);check+=4
# An additional exact all-weight relation is not assumed: compression here is uniform only.
def P(u):return sp.diag(*[sum(u[i]*u[j] for i,j in it.combinations(t,2)) for t in basis])
rows=[]
for u in [[1]*6,[1,0,0,0,0,-1],[1,-1,0,0,0,0],[1,-1,2,-2,3,-3],[1,2,3,4,5,6]]:
    p=P(u);M=C.T*p*C;c=M[0,0];assert M==c*sp.eye(2)
    W=C.T*p*p*C-M*M # squared norm of first-order leakage map
    assert sp.simplify(W-W.T)==sp.zeros(2)
    rows.append(dict(u=u,ADM=str(-c/2),leakage=str(W),leakage_spectrum={str(k):int(v) for k,v in W.eigenvals().items()}))
# Protect with two-body parent: H0=N_P(3-N_P)=2(I-CC†) in the N=3 sector.
cn=np.array(C,dtype=float);p=np.array(P([1,-1,2,-2,3,-3]),dtype=float);lam=float((C.T*P([1,-1,2,-2,3,-3])*C)[0,0]);I=np.eye(20);G=cn@cn.T
rows2=[]
for delta in [10,30,100,300,1000]:
    t=.4
    U=expm(-1j*t*(2*delta*(I-G)+p))@cn
    err=np.linalg.norm(U-np.exp(-1j*t*lam)*cn,2)
    leak=np.linalg.norm((I-G)@U,2)**2
    rows2.append(dict(penalty=delta,error=float(err),max_leak=float(leak)))
assert rows2[-1]['error']<rows2[0]['error']/30
print(json.dumps(dict(pair_checks=check,rows=rows,protected_dynamics=rows2),indent=2))
