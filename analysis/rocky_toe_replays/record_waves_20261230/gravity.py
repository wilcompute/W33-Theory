import numpy as np, json, math
def outer(x,y): return np.outer(x,y)
def comm(a,b): return a@b-b@a
def shift(f,a=1.):
    n=len(f); I=np.eye(n); d=np.zeros((n,n))
    for i in range(n):
        j=(i+1)%n
        d+=f[i]*outer(I[i]+I[j],I[j]-I[i])/(2*a)
    return d
def K(N,a=1.,mass=.7):
    n=len(N); I=np.eye(n); k=np.diag(a*mass**2*N)
    for i in range(n):
        j=(i+1)%n; e=I[j]-I[i]
        k+=(N[i]+N[j])*outer(e,e)/(2*a)
    return k
def maxabs(x): return float(np.max(np.abs(x)))
def rk(M,p=1009):
    B={}
    for v in M:
        x=np.asarray(v,dtype=np.int64).flatten()%p
        for i,b in sorted(B.items()):
            x=(x-x[i]*b)%p
        nz=np.flatnonzero(x)
        if len(nz):
            i=int(nz[0]); x=x*pow(int(x[i]),-1,p)%p; B[i]=x
    return len(B)
def closure(n):
    I=np.eye(n,dtype=np.int64); U=np.array([I[i]+I[(i+1)%n] for i in range(n)]).T
    V=np.array([I[(i+1)%n]-I[i] for i in range(n)]).T
    # Mixed generators unscaled: D_i=u_i v_i^T, S_ij J=u_i v_j^T+u_j v_i^T
    g=[outer(U[:,i],V[:,i]) for i in range(n)]
    F=lambda i,j:outer(U[:,i],V[:,j])+outer(U[:,j],V[:,i])
    checks=0
    C={(i,i):g[i] for i in range(n)}
    for i in range(n):
        for j in range(i+1,n):
            s=int(V[:,i]@U[:,j])
            if s:
                b=comm(g[i],g[j]); assert np.array_equal(b,s*F(i,j)); C[i,j]=s*b; checks+=1
    # Construct longer chord generators from previous chord plus one local generator.
    while len(C)<n*(n+1)//2:
        changed=False
        for (i,j),b in list(C.items()):
            if i==j: continue
            for k in range(n):
                if k in (i,j): continue
                s=int(V[:,j]@U[:,k]); t=int(V[:,i]@U[:,k])
                if not s: continue
                ik=tuple(sorted((i,k))); jk=tuple(sorted((j,k)))
                if ik in C: continue
                if t and jk not in C: continue
                new=s*(comm(b,g[k])-(t*C[jk] if t else 0))
                assert np.array_equal(new,F(*ik))
                C[ik]=new; changed=True; checks+=1
        assert changed
    matrices=list(C.values()); expected=n*(n+1)//2-1
    rank=rk(matrices); assert rank==expected
    # J defined by U^T J=V^T, integer skew and kernel constants
    J=np.linalg.solve(U.T,V.T)
    assert maxabs(J+J.T)<1e-10 and maxabs(J@np.ones(n))<1e-10
    rj=np.linalg.matrix_rank(J); assert rj==n-1
    # all commutators are in the span, independent modular rank witness
    products=[comm(x,y) for i,x in enumerate(matrices) for y in matrices[i+1:]]
    assert rk(matrices+products)==rank
    return dict(sites=n,rank=rank,upper_bound=expected,constructive_chords=checks,closure_brackets=len(products))
def run():
    rng=np.random.default_rng(31415); nn=0.; mixed=0.; num=0
    for n in [5,7,9,11,17]:
        for trial in range(20):
            N=rng.integers(-4,5,n).astype(float); M=rng.integers(-4,5,n).astype(float)
            f=rng.integers(-3,4,n).astype(float); a=.5 if trial%2 else 1.
            A=shift(f,a)
            B=np.diag(M/a)@K(N,a)-np.diag(N/a)@K(M,a)
            v=(N*np.roll(M,-1)-M*np.roll(N,-1))/a
            nn=max(nn,maxabs(B-shift(v,a)))
            P=A@np.diag(N/a)+np.diag(N/a)@A.T
            for i in range(n):
                j=(i+1)%n
                mixed=max(mixed,abs(P[i,j]-f[i]*(N[j]-N[i])/(2*a*a)))
            num+=1
    assert nn<1e-10 and mixed<1e-10
    n=7; e=np.eye(n)
    A=shift(2*e[0]); B=shift(2*e[1]); C=comm(A,B)
    assert C[0,2]==1 and C[2,0]==-1
    N=e[1]; P=A@np.diag(N)+np.diag(N)@A.T; assert P[0,1]==1
    rows=[]
    for n in [16,32,64,128,256]:
        a=2*np.pi/n; x=np.arange(n)*a; h=x+a/2
        q=np.sin(2*x)+.3*np.cos(3*x); p=a*(.7*np.cos(x)+.2*np.sin(4*x))
        N=1.4+.6*np.sin(x); M=.4+.7*np.cos(2*x)
        Np=.6*np.cos(x); Mp=-1.4*np.sin(2*x)
        qx=2*np.cos(2*x)-.9*np.sin(3*x)
        exact_nn=np.sum(p*(N*Mp-M*Np)*qx)
        exact_ss=np.sum(p*(np.sin(x)*(-2*np.sin(2*x))-np.cos(2*x)*np.cos(x))*qx)
        v=np.sin(h); w=np.cos(2*h)
        dnn=float(p@(np.diag(M/a)@K(N,a)-np.diag(N/a)@K(M,a))@q)
        dss=float(p@comm(shift(v,a),shift(w,a))@q)
        rows.append(dict(sites=n,nn_error=abs(dnn-exact_nn),ss_error=abs(dss-exact_ss),nn=dnn,ss=dss,continuum_nn=exact_nn,continuum_ss=exact_ss))
    print(json.dumps(dict(normal_normal_tests=num,normal_normal_max_error=nn,mixed_kinetic_max_error=mixed,next_neighbor_witness=C.tolist(),offdiag_kinetic_witness=P.tolist(),closure=[closure(n) for n in [5,7,9,11]],smooth_refinement=rows),indent=2))
if __name__=='__main__':run()
