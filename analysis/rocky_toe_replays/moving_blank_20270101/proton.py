import sys,itertools as it,json
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'clock_alternatives_20270101'))
from branch import x,M,coeff,s
from random import Random
def make(seed):
    rng=Random(seed)
    def rnd(d,c):return sum(rng.choice([-3,-2,-1,1,2,3])*v for v in M(d,c))
    A=s.zeros(4)
    for i,j in it.combinations(range(4),2):
        A[i,j]=rnd(2,-1-i-j)
        if (i,j)==(0,2):A[i,j]-=A[i,j].coeff(x[0],2)*x[0]**2
        A[j,i]=-A[i,j]
    y=rnd(3,1)
    f=list(A*s.Matrix(x))+[y-y.coeff(x[0]**2*x[3])*x[0]**2*x[3]]
    return f,sum(v**5 for v in x)
ch=[0,4,3,2,1,0]
def block(f,F,d,t):
    T=M(d,t)
    lab=[(i,m) for i,c in enumerate(ch) for m in M(d-(5 if i==5 else 3),t-c)]
    rows=[coeff((f+[F])[i]*m,T) for i,m in lab]
    return T,lab,s.Matrix(rows)
def certify(seed):
    f,F=make(seed)
    a,b,c,d=x
    H=a**3
    light=M(3,3)[1:]
    T,lab,R=block(f,F,6,1)
    assert R.rank()==len(T)==17 and len(lab)==21
    z={}
    for t in range(5):
        S,_,A=block(f,F,6,t)
        n=A.nullspace()
        assert len(n)==int(t in (0,4))
        if n:
            z[t]=dict(zip(S,n[0]))
            assert all(not z[t][m] for m in S if m not in [a**4*b*d,a**4*c**2,a**3*d**3,a**5*d,d**6])
    assert s.groebner(f+[F],*x,order='grevlex',domain=s.QQ).is_zero_dimensional
    D=s.expand(f[3]).coeff(a*b*d)
    B=s.expand(f[0]).coeff(b*d**2)
    L=z[0][a**4*b*d]
    U=z[4][a**5*d]
    assert D*L*U
    def phi(i,v):
        return [lambda:L*z[4][v],lambda:-U*z[0][v],lambda:0,lambda:0,lambda:0][i]()
    for m in M(5,3):
        assert sum(phi(i,x[i]*m) for i in range(4))==0
    for m in M(3,3):
        w=s.Matrix([phi(i,v*m) if i<5 else 0 for i,v in lab])
        assert all(w.dot(y)==0 for y in R.T.nullspace())
        if m!=H:assert w.is_zero_matrix
    X=s.expand(D*f[0]*a**2*d-B*f[3]*a*d**2)
    assert all(v in {r*t for r in light for t in M(3,3)} for v in T if X.coeff(v))
    YY=[]
    for t in (4,0):
        Y=s.Matrix([[z[t][i*j] for j in M(3,t-3)] for i in M(3,3)])
        assert Y.rank()==1 and Y[1:,:].is_zero_matrix
        YY.append(Y.tolist())
    nu=s.Matrix([[z[4][i*j] for j in M(3,4)] for i in M(3,0)])
    assert nu.is_zero_matrix
    # Independently evaluate the same combination via arbitrary pivot lifts.
    I=list(R.T.rref()[1])
    V=R[I,:].T.inv()
    w=s.Matrix([phi(i,v*H) if i<5 else 0 for i,v in lab])
    val=w[I,:].dot(V*s.Matrix(coeff(X,T)))
    assert val==D*L*U
    return dict(seed=seed,cubics=list(map(str,f)),tables=YY,X=str(X),witness=str(val))
if __name__=='__main__':
    row=certify(2)
    print(row)
    (p/'proton.json').write_text(json.dumps(row,default=str,indent=1)+'\n')
