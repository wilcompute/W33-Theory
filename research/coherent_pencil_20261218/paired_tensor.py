"""Paired tensor waves from a six-state cell, and the obstruction to a lone TT doublet."""
import numpy as np,json
from itertools import combinations,product
from soft_exchange import V,L,R,E,additive
def basis():
    f=np.eye(3)
    a=[(np.outer(f[i],f[j])+np.outer(f[j],f[i]))/np.sqrt(2) for i,j in combinations(range(3),2)]
    return np.array(a+[np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)])
Q=basis()
def cell():
    s=np.ones(4)/2
    U=((L+R)@s).T/2j
    assert np.allclose(U.T@U,np.eye(3))
    quint=np.column_stack([(U@q@U.T).ravel() for q in Q])
    A=np.column_stack([np.kron(s,s),quint])
    M=np.array([A.conj().T@additive(v)@A for v in V])
    assert np.allclose(sum(m@m for m in M),np.diag([0]+[6]*5))
    return M
def div(p):return np.einsum('aij,j->ia',Q,p)
def null(p):
    _,s,u=np.linalg.svd(div(p))
    assert min(s)>1e-10
    return u.conj().T[:,3:]
def test():
    M=cell()
    z=null([0,0,1])
    assert np.allclose(np.linalg.eigvalsh(z.conj().T@M[2,1:,1:]@z),[-2,2])
    x=null([1,0,0])
    change=np.linalg.norm(z@z.T-x@x.T)
    rows=[]
    for k in [1,.1,.01,.001]:
        p=np.expm1(1j*np.array([0.,0.,k]))
        D=div(p)
        # H = (Pi^2 + X^T K X)/2, Delta=1, nearest-neighbor critical J=1/12.
        K=np.eye(5)*np.vdot(p,p).real/6+2*D.conj().T@D
        speeds=np.sqrt(np.linalg.eigvalsh(K))/k
        rows.append([k,speeds.tolist()])
    assert np.allclose(np.square(rows[-1][1]),[1/6,1/6,7/6,7/6,1.5])
    for k in product(np.arange(7)*2*np.pi/7,repeat=3):
        if any(k):null(np.expm1(1j*np.array(k)))
    return dict(projector_difference=change,velocity=rows)
if __name__=='__main__':print(json.dumps(test(),indent=2))
