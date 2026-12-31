"""Exact certificates for unrestricted and factor-preserving link privacy."""
from routes import rows
from bridge import sectors
import sympy as s

def test():
    objects=rows()
    I=s.eye(2)
    effects=[sectors(v[0]) for v,_ in objects]
    E=[s.diag(*[s.kronecker_product(s.eye(len(v)),e[i]) for (v,_),e in zip(objects,effects)]) for i in range(4)]
    C=E[2]+E[3]; W=E[1]+E[3]
    A=10*s.eye(20)-12*C
    B=12*W-2*s.eye(20)
    assert A==s.diag(s.eye(8),s.zeros(12)) and B==s.diag(I,s.zeros(6),s.eye(6),s.zeros(6))
    assert (s.eye(20)-A).rank()==12
    D=[18*(e[3]-e[3].trace()*I/2) for e in effects]
    assert sum(D,s.zeros(2))==s.zeros(2)
    V=s.zeros(20,8)
    for j in range(3):
        for r,sign in [(1,1),(2,-1)]:
            z=D[r].eigenvects()
            for lam,_,(v,) in z:
                i=2*j+int(lam*sign==1)
                a=2+6*(r-1)+2*j
                V[a:a+2,i]=v.normalized()/s.sqrt(2)
    for j in range(2):
        V[j,6+j]=1/s.sqrt(2)
        V[14+2*j,6+j]=1/s.sqrt(2)
    assert s.simplify(V.T*V)==s.eye(8)
    result=[]
    for e in E:
        M=s.simplify(V.T*e*V)
        assert M==M[0,0]*s.eye(8)
        result.append(str(M[0,0]))
    # k > 8 forces both rank-eight compressions zero, leaving six dimensions.
    assert len((A+B).nullspace())==6
    # Compare the extremal capacities with a common spectrum.
    u,v,b=s.symbols('u v b')
    levels=s.Matrix([b,b+3*v,b+3*u,b+3*u+3*v])
    full=s.Matrix([s.Rational(q) for q in result])
    fact=s.Matrix([sum(m[i].trace() for m in effects[1:])/6 for i in range(4)])
    delta=full-fact
    assert delta==s.Matrix([1,0,-2,1])/72
    assert s.simplify(delta.dot(levels)-(v-u)/24)==0
    assert s.simplify(delta.dot(levels.applyfunc(lambda x:x*x)).subs(v,u)-u**2/4)==0
    return dict(delta=list(map(str,delta)),weights=result,upper_bound=8,rank=V.rank(),product_bound=6)
if __name__=='__main__':
    import json
    print(json.dumps(test(),indent=2))
