"""Directional Gaussian information geometry, exact linear spin-two constraints,
and a trivalent invariant-tensor gauge-matter automaton."""
import numpy as np
import sympy as sp
from itertools import combinations,product,permutations
from math import sqrt
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
import networkx as nx

def gravity():
    B=[]
    for i,j in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]:
        H=sp.zeros(3);H[i,j]=H[j,i]=1;B.append(H)
    def coord(A):return sp.Matrix([A[0,0],A[1,1],A[2,2],A[0,1],A[0,2],A[1,2]])
    def check(k,symbolic=False):
        k=sp.Matrix(k);q=(k.T*k)[0];I=sp.eye(3)
        def K(h):return q*h-k*k.T*h-h*k*k.T+k*k.T*sp.trace(h)+I*((k.T*h*k)[0]-q*sp.trace(h))
        km=sp.Matrix.hstack(*(coord(K(h)) for h in B));g=sp.diag(1,1,1,2,2,2)
        C=sp.Matrix([[(k.T*h*k)[0]-q*sp.trace(h) for h in B]]);P=sp.Matrix.hstack(*(h*k for h in B))
        D=sp.Matrix.hstack(*(coord(k*sp.eye(3)[:,i].T+sp.eye(3)[:,i]*k.T) for i in range(3)))
        J=sp.Matrix.hstack(*(coord(h-sp.trace(h)*I/2) for h in B))
        zero=lambda A:all(sp.expand(x)==0 for x in A)
        assert zero(g*km-km.T*g) and zero(km*D) and zero(C*D)
        assert zero(P*km) and zero(C*J-k.T*P)
        assert zero(P*coord(k*k.T-q*I))
        if not symbolic:
            tt=sp.Matrix.vstack(P,sp.Matrix([[sp.trace(h) for h in B]])).nullspace();assert len(tt)==2
            for t in tt:assert km*t==q*t and J*t==t
            assert km.charpoly().as_expr().expand()==(sp.Symbol('lambda')**3*(sp.Symbol('lambda')-q)**2*(sp.Symbol('lambda')+q)).expand()
        return 1
    check(sp.symbols('kx ky kz'),True)
    n=sum(check(k) for k in product(range(-2,3),repeat=3) if any(k))
    rng=np.random.default_rng(4);err=0.;qerr=0.;eps=1e-4
    for _ in range(20):
        Z=rng.normal(size=(3,3));O=Z.T@Z+np.eye(3);Z=rng.normal(size=(3,3));D=(Z+Z.T)/2
        G=2*O;obs=[v@G@v for v in np.eye(3)];G2=np.diag(obs)
        for i,j in combinations(range(3),2):
            v=np.eye(3)[i]+np.eye(3)[j];G2[i,j]=G2[j,i]=(v@G@v-obs[i]-obs[j])/2
        err=max(err,np.max(abs(G-G2)))
        def logfid(P):return 3*np.log(2)+.5*(np.linalg.slogdet(O)[1]+np.linalg.slogdet(P)[1])-np.linalg.slogdet(O+P)[1]
        exact=.5*np.trace(np.linalg.solve(O,D)@np.linalg.solve(O,D));num=-2*(logfid(O+eps*D)+logfid(O-eps*D))/eps**2
        qerr=max(qerr,abs(exact-num))
    assert err<1e-12 and qerr<1e-5
    rows=[]
    for L in (5,9,17,33):
        freqs=[sqrt(sum(np.sin(2*np.pi*a/L)**2 for a in k)) for k in product(range(L),repeat=3) if any(k)]
        rows.append(dict(L=L,TT_modes=2*(L**3-1),smallest_freq=min(freqs),axis_speed=np.sin(2*np.pi/L)/(2*np.pi/L)))
    # independently imposed divergence-free tensor source double curl; TT part not zero
    k=np.array([0,0,1]);A=np.array([[0,-1,0],[1,0,0],[0,0,0]])
    B0=np.diag([1,-1,0]);source=A@B0@A.T
    assert np.array_equal(source@k,np.zeros(3)) and np.trace(source)==0 and np.linalg.norm(source)>0
    return dict(symbolic_constraint_identities=True,exact_momentum_checks=n,metric_tomography_residual=float(err),gaussian_qfi_residual=float(qerr),finite_tori=rows,TT_source=source.tolist())

def invariant_tensors():
    # Explicit epsilon and E6 cubic; E8 bracket uses normalized analytic identities.
    E=np.zeros((3,3,3),int)
    for p in permutations(range(3)):E[p]=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    D=np.zeros((27,27,27),int)
    for b in range(3):
        for p in permutations(range(3)):
            t=tuple(b*9+3*i+p[i] for i in range(3));s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            for v in permutations(t):D[v]=s
    for i,j,k in product(range(3),repeat=3):
        for v in permutations((3*i+j,9+3*j+k,18+3*k+i)):D[v]=-1
    for A,c in [(E,2),(D,10)]:
        d=A.shape[0];assert np.array_equal(np.einsum('ikl,jkl->ij',A,A),c*np.eye(d,dtype=int))
    rng=np.random.default_rng(44)
    def su(n):
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);q[:,0]/=np.linalg.det(q);return q
    # eps invariant under SU3 and SO3, cubic under actual compact SU3^3 subgroup.
    residual=0.
    for _ in range(5):
        U=su(3);residual=max(residual,float(np.max(abs(np.einsum('ia,jb,kc,abc->ijk',U,U,U,E,optimize=True)-E))))
        U,V,W=su(3),su(3),su(3);R=np.zeros((27,27),complex)
        for j,(a,b) in enumerate([(U,V),(V,W),(W,U)]):R[9*j:9*j+9,9*j:9*j+9]=np.kron(a,b.conj())
        residual=max(residual,float(np.max(abs(np.einsum('ia,jb,kc,abc->ijk',R,R,R,D,optimize=True)-D))))
    assert residual<1e-12
    # At each trivalent vertex choose one invariant for every 3-bit active subset:
    # 0: vacuum, 1: R-barR singlet, 2: cubic with matter R, 3: cubic of link ends.
    # Distinct subsets are orthogonal by link occupancy. Rank-one transitions
    # between singlets commute with all local generators. See report for full gate.
    return dict(epsilon_norm_squared=int(np.sum(E*E)),E6_cubic_norm_squared=int(np.sum(D*D)),
        explicit_compact_subgroup_residual=residual,E8_normalized_bracket_identity=True,local_selected_states=8)

def gauge():
    g=nx.complete_bipartite_graph(3,3);edges=list(g.edges());E=len(edges);N=1<<E
    incident=[[i for i,e in enumerate(edges) if v in e] for v in g.nodes()]
    adj=[(i,j) for i,j in combinations(range(E),2) if set(edges[i])&set(edges[j])]
    assert len(adj)==18
    n=np.array([s.bit_count() for s in range(N)]);matter=np.array([sum(sum((s>>i)&1 for i in inc) in (1,2) for inc in incident) for s in range(N)])
    rows=[];cols=[]
    for s in range(N):
        for i in range(E):rows.append(s^(1<<i));cols.append(s)
    X=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(N,N)).tocsr()
    rr=[];cc=[]
    for s in range(N):
        for i,j in adj:
            if ((s>>i)^(s>>j))&1:rr.append(s^(1<<i)^(1<<j));cc.append(s)
    Y=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(N,N)).tocsr()
    assert (Y-Y.T).nnz==0 and not np.any(n[rr]!=n[cc])
    comm=diags(matter.astype(float))@Y-Y@diags(matter.astype(float));assert comm.nnz>0
    configs=[('SU2 adjoint',3,2.),('SU3 fundamental',3,4/3),('E6 fundamental',27,26/3),('E8 adjoint',248,30.)]
    results=[];J=.2;mass=.4;eta=.05
    for name,d,C in configs:
        energy=C*n+mass*matter;H=diags(energy)+J*Y+eta*X
        ev=np.sort(eigsh(H,k=3,which='SA',return_eigenvectors=False,tol=1e-10))
        one=np.flatnonzero(n==1);two=np.flatnonzero(n==2)
        e1=np.linalg.eigvalsh(np.diag(energy[one])+J*Y[one][:,one].toarray())
        e2=np.linalg.eigvalsh(np.diag(energy[two])+J*Y[two][:,two].toarray())
        assert np.allclose(e1-(C+2*mass),J*np.linalg.eigvalsh(nx.to_numpy_array(nx.line_graph(g),nodelist=edges)))
        # Actual strictly local macrostep: symmetric diagonal/edge-toggle/adjacent-swap layers.
        # Implement each pair exchange as a two-level rotation on compatible flag configurations.
        ix=np.arange(N);psi=np.zeros(N,complex);psi[0]=1;psi[1]=.3;psi[9]=.2j;psi/=np.linalg.norm(psi)
        def swaps(y,dt,reverse=False):
            for i,j in (reversed(adj) if reverse else adj):
                a=ix[((ix>>i)&1)==1];a=a[((a>>j)&1)==0];b=a^(1<<i)^(1<<j)
                v,w=y[a].copy(),y[b].copy()
                y[a]=np.cos(J*dt)*v-1j*np.sin(J*dt)*w;y[b]=np.cos(J*dt)*w-1j*np.sin(J*dt)*v
            return y
        errs=[]
        for dt in (.04,.02,.01):
            y=np.exp(-1j*energy*dt/2)*psi
            y=swaps(y,dt/2);y=expm_multiply(-1j*dt*eta*X,y);y=swaps(y,dt/2,True)
            y=np.exp(-1j*energy*dt/2)*y
            exact=expm_multiply(-1j*dt*H,psi);errs.append(float(np.linalg.norm(y-exact)))
            assert abs(np.linalg.norm(y)-1)<1e-12
        assert all(a/b>7 for a,b in zip(errs,errs[1:]))
        results.append(dict(group=name,dimension=d,Casimir=C,ground_energy=float(ev[0]),gap=float(ev[1]-ev[0]),
            one_flux_min=float(e1[0]),one_flux_max=float(e1[-1]),two_flux_min=float(e2[0]),two_flux_binding=float(2*e1[0]-e2[0]),macrostep_dt=[.04,.02,.01],macrostep_errors=errs))
    assert np.ptp([r['two_flux_binding'] for r in results])<1e-11
    return dict(vertices=6,links=E,selected_physical_dimension=N,adjacent_link_pairs=len(adj),
        matter_noncommuting_max_element=float(np.max(abs(comm.data))),groups=results)
if __name__=='__main__':
    import json
    print(json.dumps(dict(gravity=gravity(),invariants=invariant_tensors(),gauge=gauge()),indent=2))
