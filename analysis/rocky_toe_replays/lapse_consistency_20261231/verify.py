import sympy as s

import sympy as s

def run(n=7,edge=False):
    q=[[s.Symbol(f'q{k}_{i}',positive=True) for i in range(n)] for k in range(3)]
    p=[[s.Symbol(f'p{k}_{i}',real=True) for i in range(n)] for k in range(3)]
    phi=list(s.symbols(f'f0:{n}',real=True));pi=list(s.symbols(f'j0:{n}',real=True))
    Q=sum(q,[])+phi;P=sum(p,[])+pi;X=Q+P;d=len(Q)
    K=s.zeros(2*d);K[:d,d:]=s.eye(d);K[d:,:d]=-s.eye(d)
    def dens(i):
        m=(i-1)%n;r=(i+1)%n
        a,b,c=(q[k][i] for k in range(3)); A,B,C=map(s.sqrt,(a,b,c));v=A*B*C
        ds=[(s.sqrt(q[k][r])-s.sqrt(q[k][m]))/2 for k in range(3)]
        ls=[s.sqrt(q[k][r])+s.sqrt(q[k][m])-2*s.sqrt(q[k][i]) for k in range(3)]
        DA,DB,DC=ds
        R=-2*(ls[1]/(A*A*B)-DA*DB/(A**3*B)+ls[2]/(A*A*C)-DA*DC/(A**3*C)+DB*DC/(A*A*B*C))
        qp=[q[k][i]*p[k][i] for k in range(3)]
        kin=(sum(x*x for x in qp)-sum(qp)**2/2)/v
        f=(phi[r]-phi[m])/2
        grad=f*f if not edge else ((phi[r]-phi[i])**2+(phi[i]-phi[m])**2)/2
        rho=pi[i]**2/(2*v)+v*grad/(2*a)
        return kin-v*R+rho
    pp=list(s.symbols('u:7'))
    sub={x:s.Integer(1) for x in sum(q,[])}
    sub.update({x:s.Integer(0) for x in phi})
    sub.update(dict(zip(pi,pp)))
    for i in range(n):
        sub[p[0][i]]=s.Integer(1)
        sub[p[1][i]]=sub[p[2][i]]=(pp[i]**2+1)/4
    H=[dens(i) for i in range(n)]
    assert all(s.expand(h.xreplace(sub))==0 for h in H)
    # Calculate exact sparse first and second differential with simultaneous substitution.
    def jet(h,need_hess):
        ix=[i for i,x in enumerate(X) if x in h.free_symbols]
        g=s.zeros(2*d,1); B=s.zeros(2*d)
        for i in ix:
            dh=s.diff(h,X[i]);g[i]=dh.xreplace(sub)
            if need_hess:
                for j in ix:
                    if j>=i and X[j] in dh.free_symbols:
                        B[i,j]=B[j,i]=s.diff(dh,X[j]).xreplace(sub)
        return g,B
    jets=[jet(h,i<2) for i,h in enumerate(H)]
    V=K*s.Matrix.hstack(*(g for g,b in jets))
    assert (s.Matrix.hstack(*(g for g,b in jets)).T*V).applyfunc(s.expand)==s.zeros(n)
    def M(i):
        D=lambda x:(x[(i+1)%n]-x[i-1])/2
        return -p[0][i]*D(q[0])-2*q[0][i]*D(p[0])+sum(p[k][i]*D(q[k]) for k in (1,2))+pi[i]*D(phi)
    F=s.Matrix.hstack(*(jet(M(i),False)[0] for i in range(n)))
    J=jets[0][1]*V[:,1]-jets[1][1]*V[:,0]
    def check(A,B):
        assert (A-B).applyfunc(s.expand)==s.zeros(*A.shape)
    check(F.T*V, momentum(pp)/4)
    check(F.T*K*F,s.zeros(n))
    check(J.T*K*F,s.Matrix([[2,2,-3,1,0,1,-3]])/4)
    check(8*J.T*V,T(pp,int(edge))[0,:])

def momentum(u):
    n=len(u)
    B=s.zeros(n)
    for i in range(n):
        B[i,i-1]=(u[i]-u[i-1])**2
        B[i,(i+1)%n]=-(u[i]-u[(i+1)%n])**2
    return B

def T(u,e):
 n=len(u)
 A=s.zeros(n)
 for i,a in enumerate(u):
    b,c,d=u[(i+1)%n],u[(i+2)%n],u[i-1]
    A[i,i],A[i,(i+1)%n],A[i,(i+2)%n],A[i,i-1]=[12-2*e*a*(a+2*b),-12+2*e*b*(b+2*a),4-a*a-c*c+2*(1-e)*a*c,-4+b*b+d*d-2*(1-e)*b*d]
 return A

def pulse():
    t,m,z=s.symbols('t m z')
    a,b,c,d,f=v=s.symbols('a b c d f')
    P=lambda j:c+d*j+f*j*j
    N=[a,b,P(0),P(1),P(2),P(m),P(m+1),P(m+2)]
    u=[z,2*z,0,0,0,0,0,0]
    A=(T(u,t)*s.Matrix(N)).extract([6,7,0,1,2],[0]).jacobian(v)
    det=s.factor(A.det())
    print("boundary determinant at unit amplitude",s.factor(det.subs(z,1)))
    # z^2=1/(1+y) covers all 0<|z|<=1. Clear a positive denominator.
    y=s.Symbol('y')
    coeff=s.Poly(s.cancel(det.subs(z**2,1/(1+y))*(1+y)**5),m,t,y)
    assert min(coeff.coeffs())>0 and coeff.eval({m:0,t:0,y:0})>0
    for e,w in [(0,[148,153,148,133,144,144,133]),(1,[148,109,148,117,120,120,117])]:
        u=[1,0,1,0,0,0,0]
        A=T(u,e)
        assert A.rank()==6 and A*s.Matrix(w)==s.zeros(7,1)
        assert A.col_join(momentum(u)).rank()==7
    assert s.expand(T([1,2,0,0,0,0,0],t).det(method='domain-ge')-4608*(200*t*t+138*t+27))==0

def shifts():
    n,t=s.symbols('n t')
    expected=-2*(n**3-7*n-6+t*(n**4+n**3-4*n*n-4*n+12))
    def col(a,b,c,d,e):
        return 4*t*c*(b-d)+e**2-a**2+2*(1-t)*c*(a-e)
    j=s.Symbol('j')
    assert s.expand(col(j-2,j-1,j,j+1,j+2))==0
    rows=[(n-2,n,0,1,2),(n,0,1,2,3),(n-5,n-4,n-3,n-2,n),
          (n-4,n-3,n-2,n,0),(n-3,n-2,n,0,1)]
    assert s.expand(sum(w*col(*r) for w,r in zip([4,n*n,4,n*n,1],rows))-expected)==0
    for k in range(5,34):
        u=list(range(k-1))+[k]
        B=momentum(u)
        if k%2:
            N=s.Matrix([4,k*k]*((k-1)//2)+[1])
            assert B*N==s.zeros(k,1) and B.rank()==k-1
            assert s.expand(sum(T(u,t)*N)-expected.subs(n,k))==0
        else:
            assert B.rank()==k
    print("odd ring shift-independent residual",expected)

if __name__=='__main__':
    for e in (False,True):
        run(edge=e)
    pulse()
    shifts()
    print("All exact checks passed.")
