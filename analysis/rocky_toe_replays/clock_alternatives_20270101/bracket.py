"""Local lapses on the unitary exchange probe, plus a finite-range obstruction."""
from pathlib import Path
import sys,json,numpy as np
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'record_space_20270101'))
from cone import coin,X
w=np.array([.52,.31,.17])
def H(k,h):
    U=np.exp(-1j*h*(X@k))[:,None]*coin(w)
    return (U.conj().T-U)/(2j*h)
def test(k,a,b,h):
    i,j,l,f=[H(v,h) for v in [k,k+a,k+b,k+a+b]]
    for v,y in zip([k,k+a,k+b,k+a+b],[i,j,l,f]):
        assert np.allclose(y@y,np.eye(4)*(w@np.sin(h*v)**2/h**2))
    bracket=((f+l)@(l+i)-(f+j)@(j+i))/4
    spin=((f-l)@(l-i)-(f-j)@(j-i))/4
    move=(l@l-j@j)/2
    assert np.max(abs(bracket-move-spin))<1e-10
    def G(v):
        z=-(X@v)[:,None]*coin(w)
        return (z+z.T.conj())/2
    S=(G(a)@G(b)-G(b)@G(a))/4
    T=(w*(b-a))@(k+(a+b)/2)
    return [float(abs(move[0,0]-T)),float(np.linalg.norm(spin-S)),float(np.linalg.norm(S))]
rng=np.random.default_rng(123)
tests=rng.normal(size=(120,3,3))
rows=[]
for h in [.2,.1,.05,.025,.0125,.00625]:
    e=np.array([test(*t,h) for t in tests])
    rows.append([h,*np.sqrt(np.mean(e**2,0))])
assert rows[-1][1]<rows[-2][1]*.26 and rows[-1][2]<rows[-2][2]*.52
# one-axis restriction. Multiplication by arbitrary scalar lapses.
L=19
P=np.roll(np.eye(L),2,axis=0)
K=(2*np.eye(L)-P-P.T)*w[0]/4
def B():
    a,b=[np.diag(rng.normal(size=L)) for _ in range(2)]
    return (a@K@b-b@K@a)/2
A,D=B(),B()
J=A@D-D@A
leak=np.linalg.norm(J*(np.linalg.matrix_power(P,2)+np.linalg.matrix_power(P.T,2)))
assert leak>1e-6
# K with +2 and -2 entries connects an odd cycle. Each individual skew edge is a bracket.
def edge(a,b):
    T=np.zeros((L,L));T[a,b]=1;T[b,a]=-1
    return T
for i in range(L):
    for j in range(2,L):
        a,b,c=i,(i+2*(j-1))%L,(i+2*j)%L
        V,W=edge(a,b),edge(b,c)
        assert np.array_equal(V@W-W@V,edge(a,c))
print(rows,leak)
(p/'bracket.json').write_text(json.dumps(dict(rms=rows,leak=leak,lie_dim=L*(L-1)//2),indent=1)+'\n')
