"""All matrix identities over Q(sqrt(5)), using unnormalized harmonic areas."""
from six import sets,it,ok,json,p
import sympy as s
I=s.eye(5)
q=s.sqrt(5)
W=I-s.ones(5)/5
pairs=list(it.combinations(range(5),2))
def clean(A):return A.applyfunc(s.expand)
def area(g):
    P=clean((g+g.T+(1+q)*I/2)*W/q)
    assert clean(P*P-P)==s.zeros(5)
    A=clean((g-g.T)*P)
    return [A[i,j] for i,j in pairs]
def square(R):
    return s.Matrix([[R.extract(a,b).det() for b in pairs] for a in pairs])
planes=[]
for H in sets:
    g=I.extract(list(H[0]),range(5))
    planes.append([area(g),area(g*g)])
star=s.Matrix([[sum(s.LeviCivita(*a,*b,i) for i in range(5))/q for b in pairs] for a in pairs])
assert clean(star*star-square(W))==s.zeros(10)
norm=(5+q)/2
sol=[]
for t in it.product(range(2),repeat=6):
    B=s.Matrix([v[j] for v,j in zip(planes,t)])
    if clean(B*B.T-norm*s.eye(6))==s.zeros(6):sol.append(t)
assert len(sol)==2
def transform(M):return clean(B*M*B.T*(5-q)/10)
out=[]
for t in sol:
    B=s.Matrix([v[j] for v,j in zip(planes,t)])
    H=transform(star)
    C=clean(q*H)
    assert C*C==5*s.eye(6)
    D=s.diag(1,*list(C[0,1:]))
    assert any(D*C*D==s.Matrix(c) for c in ok)
    edges=set()
    J=[]
    for i in range(5):
        n=W[:,i]
        R=I-s.Rational(5,2)*n*n.T
        K=transform(square(R))
        assert clean(K*K)==s.eye(6) and clean(K*H+H*K)==s.zeros(6)
        L=clean(2*H*K)
        assert L.T==-L and L*L==-4*s.eye(6) and set(L)=={-1,0,1}
        E={(a,b) for a,b in it.combinations(range(6),2) if L[a,b]==0}
        assert len(E)==3 and len(set(sum(E,())))==6 and E.isdisjoint(edges)
        edges.update(E)
        J.append(L.tolist())
    assert len(edges)==15
    out.append(dict(choice=t,conference=C.tolist(),twice_lorentz=J))
print(len(sol),len(edges))
(p/'exact.json').write_text(json.dumps(out,default=int,indent=1)+'\n')
