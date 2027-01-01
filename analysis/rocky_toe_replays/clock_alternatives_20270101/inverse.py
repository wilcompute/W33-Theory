"""Reconstruct duality using only the signed clock action and a distinguished slot."""
from six import I,sets,it,json,p,actions,lift
import sympy as s
basis=[]
for a,b in it.combinations(range(6),2):
    M=s.zeros(6);M[a,b]=1;M[b,a]=-1;basis.append(M)
rows=[]
for case in json.loads((p/'exact.json').read_text()):
    C=s.Matrix(case['conference'])
    rotations=[(s.Matrix(lift(__import__('numpy').array(C.tolist(),int),a,h)),P)
               for a,h,P in actions if h==1]
    def solve(group):
        def col(M):return (M-sum((R*M*R.T for R in group),s.zeros(6))/len(group)).reshape(36,1)
        return s.Matrix.hstack(*map(col,basis)).nullspace()
    assert not solve([R for R,P in rotations])
    for i in range(5):
        N=solve([R for R,P in rotations if P[i,i]])
        assert len(N)==1
        L=sum((v*M for v,M in zip(N[0],basis)),s.zeros(6))
        assert L*L==-4*s.eye(6)
        assert L in (s.Matrix(case['twice_lorentz'][i]),-s.Matrix(case['twice_lorentz'][i]))
        rows.append([i,len(N)])
# Principal Maxwell equations in an orthonormal frame. Components are
# (01,02,03,12,13,23), star has the negative sign on time-containing inputs.
pairs=list(it.combinations(range(4),2))
J=s.Matrix([[s.LeviCivita(*a,*b)*(-1 if 0 in b else 1) for b in pairs] for a in pairs])
def modes(q):
    W=s.Matrix([[sum(q[i]*s.LeviCivita(i,*a,j) for i in range(4)) for a in pairs] for j in range(4)])
    return 6-W.col_join(W*J).rank()
examples=[modes(u) for u in ([5,3,4,0],[1,0,0,0],[0,1,0,0],[1,1,1,0],[1,0,0,1])]
assert examples==[2,0,0,0,2]
print(rows,examples)
(p/'inverse.json').write_text(json.dumps(dict(skew=rows,waves=examples),indent=1)+'\n')
