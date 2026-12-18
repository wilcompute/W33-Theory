"""Two copies of a direct rotation, followed by dual-rail coincidence detection."""
from toe_20261218_triality import U,drive,Y,np,Path,json
from itertools import combinations,product
from collections import Counter
import sympy as sp
cases=Counter()
for i,j in combinations(range(10),2):
    W=drive(i,j)
    c=np.sqrt((1+Y[i]@Y[j])/2)
    s=np.sqrt(1-c*c)
    F=np.column_stack([U[i],(W@U[i]-c*U[i])/s])
    assert np.allclose(F.conj().T@F,np.eye(4))
    Q=F.conj().T@W@F
    assert np.allclose(Q,np.kron([[c,-s],[s,c]],np.eye(2)))
    T=np.kron(np.eye(2),Q)
    rails=list(product([4,0],[5,2]))
    direct=np.array([[T[a,u]*T[b,v] for u,v in rails] for a,b in rails])
    swap=np.array([[T[a,v]*T[b,u] for u,v in rails] for a,b in rails])
    assert np.allclose(direct,c*c*np.eye(4))
    assert np.allclose(swap,np.diag([0,0,0,-s*s]))
    K=direct+swap
    cases['CZ' if np.allclose(3*K,np.diag([1,1,1,-1])) else 'filter']+=1
assert cases=={'CZ':30,'filter':15}
x=sp.symbols('mu',real=True)
v=sp.ones(4,1);w=sp.Matrix([0,0,0,-2])
R=(v*v.T+w*w.T+x*(v*w.T+w*v.T))/36
P=R.trace()
F=sp.factor(((v+w).T*R*(v+w))[0]/(4*P))
pt=sp.Matrix(4,4,lambda i,j:R[2*(i//2)+j%2,2*(j//2)+i%2])
assert sp.simplify(pt.det()+16*x*x/36**4)==0
out=dict(counts=cases,plus_success=str(P),fidelity=str(F),normalized_PT_det=str(sp.factor(pt.det()/P**4)))
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
