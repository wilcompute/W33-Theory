"""Local lattice gauge kernel and a mass obstruction for the angular field."""
from itertools import product
from pathlib import Path
import sympy as sp
import numpy as np
import json

def run():
    eta=sp.diag(-1,1,1,1)
    basis=[]
    for i in range(4):
        for j in range(i,4):
            B=sp.zeros(4)
            B[i,j]=B[j,i]=1
            basis.append(B)
    def tensors(k,h):
        # Lower indices on k,h. Four self-adjoint second-order structures.
        k=sp.Matrix(k)
        p=eta*k
        q=k.dot(p)
        tr=(eta*h).trace()
        return [q*h,k*p.T*h+h*p*k.T,k*k.T*tr+eta*p.dot(h*p),eta*q*tr]
    def mat(h):return sp.Matrix([h[i,j] for i in range(4) for j in range(i,4)])
    rows=[]
    for k in [sp.Matrix(u) for u in product(range(2),repeat=4)]:
        for v in sp.eye(4).columnspace():
            h=k*v.T+v*k.T
            rows.append(sp.Matrix.hstack(*map(mat,tensors(k,h)),mat(h),mat(eta*(eta*h).trace())))
    A=sp.Matrix.vstack(*rows)
    sol=sp.Matrix([1,-1,1,-1,0,0])
    assert A.rank()==5 and A*sol==sp.zeros(A.rows,1)
    def operator(k,h):
        a,b,c,d=tensors(k,h)
        return a-b+c-d
    def rank(k):
        return sp.Matrix.hstack(*[mat(operator(k,h)) for h in basis]).rank()
    assert [rank(k) for k in [[1,2,3,4],[5,3,4,0],[0,0,0,0]]]==[6,4,0]
    # Two representatives in the quotient of the null kernel by gauge
    k=sp.Matrix([1,0,0,1])
    plus=sp.diag(0,1,-1,0)
    cross=sp.zeros(4)
    cross[1,2]=cross[2,1]=1
    gauge=[mat(k*v.T+v*k.T) for v in sp.eye(4).columnspace()]
    assert sp.Matrix.hstack(*gauge,mat(plus),mat(cross)).rank()==6
    J=sp.zeros(4)
    J[1,2]=-1
    J[2,1]=1
    assert J*plus-plus*J==2*cross and J*cross-cross*J==-2*plus
    assert all(operator(k,h)==sp.zeros(4) for h in (plus,cross))
    dispersion={}
    for L in [4,8,16,32]:
        grid=np.indices((L,L,L)).reshape(3,-1)*2*np.pi/L
        q=2*np.sin(grid/2)
        f=np.linalg.norm(q,axis=0)
        assert np.count_nonzero(f<1e-9)==1
        assert np.count_nonzero(np.linalg.norm(np.sin(grid),axis=0)<1e-9)==8
        speed=np.linalg.norm(np.sin(grid[:,1:]),axis=0)/f[1:]
        assert speed.max()<=1+1e-12
        dispersion[L]=[float(f[1:].min()),float(speed.max())]
    return dict(coefficients=list(map(int,sol)),off_shell_rank=6,on_shell_rank=4,
                physical=2,dispersion=dispersion,angular_mass_squared_unit_kinetic=float(162*sp.log(9)-144))
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
