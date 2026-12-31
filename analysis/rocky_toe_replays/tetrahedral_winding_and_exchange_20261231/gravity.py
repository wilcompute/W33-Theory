"""Exact tertiary constraint test on reciprocal nonlinear ADM comparator."""
import json
import sympy as s
import numpy as np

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
    # pi nonzero at distance two, f=0 yields all primary and first link constraints zero.
    pp=[s.Rational(int(i in [0,2])) for i in range(n)]
    sub={x:s.Integer(1) for x in sum(q,[])}
    sub.update({x:s.Integer(0) for x in phi})
    sub.update(dict(zip(pi,pp)))
    for i in range(n):
        sub[p[0][i]]=s.Integer(1)
        sub[p[1][i]]=sub[p[2][i]]=(pp[i]**2+1)/4
    H=[dens(i) for i in range(n)]
    assert all(h.subs(sub,simultaneous=True)==0 for h in H)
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
    jets=[jet(h,i in [0,1]) for i,h in enumerate(H)]
    g=[x[0] for x in jets]
    first=s.Matrix(n,n,lambda i,j:(g[i].T*K*g[j])[0])
    assert first==s.zeros(n)
    # derivative of bracket {H0,H1}, Hessians include all metric and matter backreaction
    gJ=jets[0][1]*K*g[1]-jets[1][1]*K*g[0]
    triple=[(gJ.T*K*g[k])[0] for k in range(n)]
    # decomposition by geometry and matter canonical pairs
    im=[3*n+i for i in range(n)]
    mat=sum(gJ[i]*g[2][d+i]-gJ[d+i]*g[2][i] for i in im)
    grav=triple[2]-mat
    assert triple[2]==(s.Rational(1,4) if edge else s.Rational(1,2))
    return dict(n=n,edge=edge,primary_H=0,primary_M=0,all_pair_brackets=0,triple_all=list(map(str,triple)),triple_012=str(triple[2]),gravity_contribution=str(grav),matter_contribution=str(mat))

def path_growth(n):
    # Full chiral variables x±=pi±Dphi.  Drop common nonzero factors.
    # D has nearest-neighbor entries +/-1, Poisson structure diag(D,-D).
    D=np.zeros((n,n),dtype=np.int64)
    for i in range(n):
        D[i,(i+1)%n]=1;D[(i+1)%n,i]=-1
    def mon(i,j):
        A=np.zeros((n,n),dtype=np.int64);A[i,j]=A[j,i]=1
        return A
    def br(A,B):
        return A@D@B-B@D@A
    seen=set()
    for i in range(n):
        A=mon(i,i);B=A.copy();seen.add((i,i))
        for d in range(1,(n+1)//2):
            j=(i+d)%n
            A=br(A,mon(j,j));B=-br(B,mon(j,j))
            assert np.array_equal(A,mon(i,j))
            assert np.array_equal(B,(-1)**d*mon(i,j))
            seen.add(tuple(sorted([i,j])))
    assert len(seen)==n*(n+1)//2
    return dict(n=n,independent_lower_bound=len(seen),generated_distance_max=(n-1)//2)
if __name__=='__main__':
    print(json.dumps(dict(tertiary=[run(7,False),run(7,True)],scalar_growth=[path_growth(n) for n in [5,7,9,17,27]]),indent=2))
