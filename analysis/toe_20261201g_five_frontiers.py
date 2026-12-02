"""Independent five-front probes; run with Python 3 + numpy + scipy.
All determinant phases are finite mesh comparisons, not a reconstructed measure."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="2"
os.environ["OMP_NUM_THREADS"]="2"
import numpy as np
from scipy.linalg import eigh, expm
import itertools as it, json
from math import pi, sqrt
def markov():
    def f(x):
        return ((1+x)*np.log1p(x)+(1-x)*np.log1p(-x))/2
    rows=[]
    for beta in [.2,.1,.05,.025]:
        t=np.tanh(sqrt(2)*beta)/sqrt(2)
        I=f(sqrt(2)*t)-2*f(t)
        rows.append([beta,float(I),float(I/beta**4)])
    assert abs(rows[-1][2]-1/6)<.001
    counts={}
    for n,edges in [(3,[(0,1),(1,2)]),(4,[(0,1),(1,2),(2,3)]),(4,[(0,1),(1,2),(2,3),(0,3)]),(4,list(it.combinations(range(4),2)))]:
        allowed=0
        for s in it.product(range(4),repeat=n):
            support=[j for j,x in enumerate(s) if x]
            allowed+=all(e in edges for e in it.combinations(support,2))
        counts[str((n,len(edges)))]=allowed-1
    assert list(counts.values())==[27,39,48,255]
    rng=np.random.default_rng(12)
    p=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    I2=np.eye(2)
    def ent(r):
        v=np.linalg.eigvalsh(r)
        return float(-sum(v*np.log(v)))
    def cmi(r):
        R=r.reshape([2]*6)
        ab=np.trace(R,axis1=2,axis2=5).reshape(4,4)
        bc=np.trace(R,axis1=0,axis2=3).reshape(4,4)
        b=np.trace(ab.reshape([2]*4),axis1=0,axis2=2)
        return ent(ab)+ent(bc)-ent(b)-ent(r)
    tests=[]
    for i in range(6):
        H=sum(rng.normal()*np.kron(np.kron(a,b),I2) for a in p for b in p)
        K=sum(rng.normal()*np.kron(np.kron(I2,a),b) for a in p for b in p)
        H/=np.linalg.norm(H,2);K/=np.linalg.norm(K,2)
        pred=float(np.linalg.norm(H@K-K@H,'fro')**2/(8*24))
        vals=[]
        for t in [.04,.02,.01]:
            r=expm(-t*(H+K));r/=np.trace(r)
            vals.append(cmi(r)/t**4)
        assert abs(vals[-1]/pred-1)<.01
        tests.append(dict(predicted=pred,betas=[.04,.02,.01],numerical=vals))
    return dict(quartic_CMI=rows,clique_Hessian_kernel_traceless=counts,random_pair_commutator_tests=tests)
def exceptional():
    rows=[]
    for n in range(1,7):
        b0=24-6*n
        # with full rank adjoint Yukawa, NSVZ numerator=(12-3n)*R_A
        rows.append(dict(pairs=n,b0=b0,RA_coefficient=12-3*n,RA_forced_zero=n!=4))
    assert rows[3]["b0"]==rows[3]["RA_coefficient"]==0
    return rows
def category():
    # discriminant form E6_1 x A2_1, q=(2a^2+b^2)/3 mod 1
    group=list(it.product(range(3),repeat=2))
    q=lambda v:(2*v[0]**2+v[1]**2)%3
    b=lambda v,w:(q(tuple((x+y)%3 for x,y in zip(v,w)))-q(v)-q(w))%3
    L=[(0,0),(1,1),(2,2)]
    L2=[(0,0),(1,2),(2,1)]
    orth=lambda H:[v for v in group if all(b(v,w)==0 for w in H)]
    assert all(q(v)==0 for v in L+L2) and orth(L)==L and orth(L2)==L2
    gauss=sum(np.exp(2j*pi*q(v)/3) for v in group)/3
    assert abs(gauss-1)<1e-12
    # The exact hyperbolic discriminant form of the untwisted Z3 double.
    iso=lambda v:((v[1]+v[0])%3,(v[1]-v[0])%3)
    assert len(set(map(iso,group)))==9
    assert all(q(v)==iso(v)[0]*iso(v)[1]%3 for v in group)
    return dict(isometry_to_Z3_double=[[v,iso(v)] for v in group],bosons=[v for v in group if q(v)==0],lagrangians=[L,L2],surviving_local_sectors=1,gauss=[gauss.real,gauss.imag],c_E6=6,c_A2=2,c_total=8)
def control():
    d=9; w=np.exp(2j*pi/3); I=np.eye(d); target=np.diag([w**(j*k) for j in range(3) for k in range(3)])
    L=np.diag([1,w,w]); local=w**2*np.kron(L,L)
    def pulses(n):
        out=[]
        for j in range(3):
            S=np.roll(np.eye(3),-j,axis=0)
            if n:
                a=1/3; p=np.full(3,(1+a/(3*n))/3);p[0]=(1-2*a/(3*n))/3
                v=[S@(np.sqrt(p)*w**(k*np.arange(3))) for k in range(3)]
                for z in (v if n==1 else v+v[::-1]):
                    u=np.zeros(9,complex);u[3*j:3*j+3]=z
                    out.append((np.outer(u,u.conj()),2*pi))
            u=np.zeros(9);u[3*j+(-j)%3]=1
            out.append((np.outer(u,u),2*pi/3))
        return out
    def infid(n,e,sigma):
        M=np.eye(d*d,dtype=complex)
        for P,theta in pulses(n):
            Q=I-P
            phase=np.exp(1j*theta*(1+e)-.5*(theta*sigma)**2)
            E=np.kron(P.conj(),P)+np.kron(Q.conj(),Q)+phase*np.kron(Q.conj(),P)+phase.conjugate()*np.kron(P.conj(),Q)
            M=E@M
        V=target.conj().T@local
        z=np.trace(np.kron(V.conj(),V)@M).real
        return float(max(0,(d*d-z)/(d*(d+1))))
    rows=[]
    for e in [.01,.03]:
        for s in [0,1e-5,1e-4,1e-3,.003,.01]:
            vals=[infid(n,e,s) for n in range(3)]
            rows.append(dict(common=e,independent=s,infidelity=vals,best=int(np.argmin(vals))))
    # small independent fractional jitter coefficients
    coef=[sum(t*t for P,t in pulses(n))*(d-1)/(d*(d+1)) for n in range(3)]
    assert np.allclose(np.array(coef)/coef[0],[1,28,55])
    for n in range(3):
        assert abs(infid(n,0,1e-4)/1e-8/coef[n]-1)<1e-4
    return dict(coefficients=coef,ratios=[1,28,55],rows=rows)
def overlap():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I2=np.eye(2)
    g=[np.kron(X,X),np.kron(X,Y),np.kron(X,Z),np.kron(Y,I2)]
    g5=g[0]@g[1]@g[2]@g[3]
    sites=list(it.product(range(2),repeat=4));lookup={x:i for i,x in enumerate(sites)}
    pairs=list(it.combinations(range(5),2))
    def rep(U,r):
        if r==5:return U.conj()
        return np.array([[U[i,k]*U[j,l]-U[i,l]*U[j,k] for k,l in pairs] for i,j in pairs])
    rng=np.random.default_rng(1261201)
    def gen():
        T=np.zeros((5,5),complex)
        for s,n in [(0,3),(3,2)]:
            z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            T[s:s+n,s:s+n]=(z+z.conj().T)/2
        T-=np.trace(T)/5*np.eye(5)
        return T/np.linalg.norm(T,2)
    links=np.array([[expm(.15j*gen()) for mu in range(4)] for v in sites])
    A=np.zeros((5,5));A[0,1]=A[1,0]=1
    B=np.diag([1,-1,0,0,0])
    C=np.zeros((5,5));C[3,4]=C[4,3]=1
    # varied first two links carry noncommuting SU3 and SU2 factors plus generic quotient background.
    B=B+.5*C
    assert np.linalg.norm(A@B-B@A)>1
    def fields(x,y):
        U=links.copy();U[0,0]=expm(1j*x*A)@expm(1j*y*B)@U[0,0]
        return U
    def kernel(U,m,r):
        D=4*r;H=np.kron(np.eye(16),np.kron((4-m)*g5,np.eye(r))).astype(complex)
        for j,v in enumerate(sites):
            for mu in range(4):
                k=lookup[tuple((z+(i==mu))%2 for i,z in enumerate(v))]
                T=-.5*np.kron(g5@(np.eye(4)-g[mu]),rep(U[j,mu],r))
                H[j*D:(j+1)*D,k*D:(k+1)*D]+=T
                H[k*D:(k+1)*D,j*D:(j+1)*D]+=T.conj().T
        return H
    def phase(M):
        return np.linalg.slogdet(M)[0]
    corners=[(0,0),(.12,0),(.12,.12),(0,.12)]
    allrows=[]
    for r in (5,10):
        frames=[]; gaps=[]; ranks=[]
        for m in (1.1,1.5):
            layer=[]
            for x,y in corners:
                H=kernel(fields(x,y),m,r)
                ev,V=eigh(H,check_finite=False)
                layer.append(V[:,ev>0]);gaps.append(float(min(abs(ev))));ranks.append(int(sum(ev>0)))
            frames.append(layer)
        assert len(set(ranks))==1
        def edge(u,v):return phase(u.conj().T@v)
        def loop(layer):return np.prod([edge(layer[i],layer[(i+1)%4]) for i in range(4)])
        p0,p1=map(loop,frames);ribbon=1+0j
        for i in range(4):
            j=(i+1)%4
            a,b,c,d=frames[0][i],frames[1][i],frames[1][j],frames[0][j]
            ribbon*=edge(a,b)*edge(b,c)*edge(c,d)*edge(d,a)
        residual=abs(ribbon-p1/p0)
        assert residual<1e-10
        # A single changed directed link connects two distinct sites.
        # Its Hermitian kernel difference is off-diagonal [0,T;T*,0],
        # with norm ||T|| <= ||delta U_R||, since ||g5(1-gmu)/2||=1.
        # On the continuous box nearest x,y corners <=.06, mass endpoint <=.2.
        def gen_norm(T):
            ev=np.linalg.eigvalsh(T)
            return float(max(abs(ev))) if r==5 else max(abs(float(ev[i]+ev[j])) for i,j in pairs)
        bound=.2+.06*(gen_norm(A)+gen_norm(B))
        assert min(gaps)-bound>0
        # Every used frame overlap must be nonsingular, verified numerically.
        min_svd=min(float(np.linalg.svd(frames[k][i].conj().T@frames[k][(i+1)%4],compute_uv=False)[-1]) for k in range(2) for i in range(4))
        min_svd=min(min_svd,min(float(np.linalg.svd(frames[0][i].conj().T@frames[1][i],compute_uv=False)[-1]) for i in range(4)))
        assert min_svd>0.9
        # gauge covariance at one vertex, including the mixed-color kernel.
        U=fields(.12,.12);G=[expm(.19j*gen()) for v in sites];Ug=U.copy()
        for j,v in enumerate(sites):
            for mu in range(4):
                k=lookup[tuple((z+(i==mu))%2 for i,z in enumerate(v))]
                Ug[j,mu]=G[j]@U[j,mu]@G[k].conj().T
        T=np.zeros((64*r,64*r),complex)
        for j in range(16):T[j*4*r:(j+1)*4*r,j*4*r:(j+1)*4*r]=np.kron(np.eye(4),rep(G[j],r))
        cov=np.max(abs(kernel(Ug,1.1,r)-T@kernel(U,1.1,r)@T.conj().T))
        assert cov<1e-12
        allrows.append(dict(rep=r,rank=ranks[0],min_sample_gap=min(gaps),gap_Lipschitz_lower=float(min(gaps)-bound),generator_norms=[gen_norm(A),gen_norm(B)],min_frame_overlap=min_svd,loop_phases=[float(np.angle(p0)),float(np.angle(p1))],ribbon_phase=float(np.angle(ribbon)),stokes_residual=float(residual),gauge_covariance_error=float(cov)))
        print("OVERLAP",json.dumps(allrows[-1]),flush=True)
    return dict(rows=allrows,combined_loop_phases=np.sum([z["loop_phases"] for z in allrows],axis=0).tolist(),scope="4D hypercubic comparator; finite mass homotopy, no refinement/global measure")
if __name__=="__main__":
    out=dict(markov=markov(),exceptional=exceptional(),category=category(),control=control())
    print("SMALL",json.dumps(out),flush=True)
    out["overlap"]=overlap()
    print("RESULT",json.dumps(out),flush=True)
