#!/usr/bin/env python3
"""Finite 2T gauge dynamics, protected reference and autonomous Wilson discrimination.
Run with OPENBLAS_NUM_THREADS=1 python gauge.py. NumPy/SciPy only.
"""
import itertools,json
from functools import reduce
import numpy as np
from scipy import sparse
from scipy.linalg import eigh
I=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]).astype(complex)
Pa=[I,X,Y,Z];kron=lambda seq:reduce(np.kron,seq)
def unit(q):
    return q[0]*I-1j*(q[1]*X+q[2]*Y+q[3]*Z)
# Unit Hurwitz quaternions, a faithful finite SU(2) subgroup.
Q=[]
for i in range(4):
    q=np.eye(4)[i]; Q.extend([q,-q])
Q.extend(np.array(s)/2 for s in itertools.product([-1.,1.],repeat=4))
U=np.array([unit(q) for q in Q]);n=len(U)
def index(A):return int(np.argmin(np.linalg.norm(U-A,axis=(1,2))))
M=np.array([[index(a@b) for b in U] for a in U]);Iv=np.array([index(a.conj().T) for a in U]);ident=index(I)
assert max(np.linalg.norm(U[M[i,j]]-U[i]@U[j]) for i,j in itertools.product(range(n),repeat=2))<1e-13
def code():
    P=np.eye(32,dtype=complex);D=dict(zip("IXYZ",Pa))
    for w in ["XZZXI","IXZZX","XIXZZ","ZXIXZ"]: P=(np.eye(32)+kron([D[c] for c in w]))/2@P
    XL=kron([X]*5);ZL=kron([Z]*5)
    v=(P@(np.eye(32)+ZL)/2)[:,0];v/=np.linalg.norm(v)
    V=np.column_stack([v,XL@v]);assert np.linalg.norm(P-V@V.conj().T)<1e-13
    intertwine=max(np.linalg.norm(kron([g]*5)@V-V@g) for g in U)
    assert intertwine<1e-13
    errors=[np.eye(32)]
    for j in range(5):
        for p in Pa[1:]:errors.append(kron([p if i==j else I for i in range(5)]))
    kle=np.array([[np.linalg.norm(V.conj().T@a.conj().T@b@V-(np.trace(V.conj().T@a.conj().T@b@V)/2)*I) for b in errors] for a in errors])
    assert kle.max()<1e-13
    W=np.zeros((6,4),int)
    for w in itertools.product(range(4),repeat=5):
        A=V.conj().T@kron([Pa[c] for c in w])@V
        W[sum(c!=0 for c in w)]+=np.rint([np.trace(p@A).real/2 for p in Pa]).astype(int)
    assert np.array_equal(W,np.array([[1,0,0,0],[0,0,0,0],[0,0,0,0],[0,-10,-10,-10],[15,0,0,0],[0,6,6,6]]))
    leakage=[];err=0.
    for theta in np.linspace(0,2*np.pi/3,121):
        c=np.cos(theta/2);s=np.sin(theta/2);A=c*I-1j*s*(X+Y+Z)/np.sqrt(3)
        B=V.conj().T@kron([A]*5)@V;z=s*s
        p=1-5*z*(4*z-3)**2/9
        err=max(err,np.linalg.norm(B.conj().T@B-p*I))
        leakage.append(float(1-p))
    assert err<1e-12
    # Concatenated projection: every inner code contributes a scalar
    # norm and an axis-form logical matrix; then the outer code applies
    # the same signed enumerator. Direct subblock check normalizes each
    # level to avoid underflow for deep codes.
    cat=[]
    for theta in (np.pi/6,np.pi/3,np.pi/2,2*np.pi/3):
        c=np.cos(theta/2); b=np.sin(theta/2)/np.sqrt(3); logp=0.
        for lev in range(1,7):
            ap=c**5+15*c*b**4
            bp=10*c*c*b**3+6*b**5
            # Exact direct tensor projection of normalized inner block.
            D0=c*I-1j*b*(X+Y+Z)
            assert np.linalg.norm(V.conj().T@kron([D0]*5)@V-(ap*I-1j*bp*(X+Y+Z)))<2e-14
            p=ap*ap+3*bp*bp;logp=5*logp+np.log(p)
            c,b=ap/np.sqrt(p),bp/np.sqrt(p)
            if abs(theta-np.pi/3)<1e-14:
                assert abs(logp-((5**lev-1)/4)*np.log(4/9))<1e-9
                assert abs(b/c-1/3)<1e-10
            cat.append(dict(theta=theta,level=lev,physical_qubits=5**lev,distance=3**lev,log10_survival=logp/np.log(10),normalized_axis_ratio=b/c))
    return dict(group_size=n,intertwiner_residual=intertwine,kl_checks=256,kl_residual_max=kle.max(),pauli_weight_sums=W.tolist(),continuation_checks=121,survival_identity_residual=err,max_leakage=max(leakage),concatenated_controls=cat)
def graph_H(g,graph,onsite=0.):
    d=max(max(a,b) for a,b,k in graph)+1; A=np.zeros((2*d,2*d),complex)
    for a,b,k in graph:
        V=I if k==-1 else g[k]
        A[2*b:2*b+2,2*a:2*a+2]+=V
        A[2*a:2*a+2,2*b:2*b+2]+=V.conj().T
    A[:2,:2]+=onsite*I
    return A
def root_amplitude(A,t):
    e,v=eigh(A);return (v[:2]*np.exp(-1j*t*e))@v[:2].conj().T
def moment(A,j):return np.trace(np.linalg.matrix_power(A,j)[:2,:2]).real/2
def autonomous():
    gs=[-1j*X,-1j*Y,-1j*Z];hs=[-g for g in gs]
    tr=lambda x:np.trace(x).real/2
    assert np.allclose([tr(a) for a in gs],[tr(a) for a in hs])
    assert np.allclose([tr(a@b) for a in gs for b in gs],[tr(a@b) for a in hs for b in hs])
    assert abs(tr(gs[2]@gs[1]@gs[0])-tr(hs[2]@hs[1]@hs[0]))==2
    # Three triangular petals, with only shared root: local Green functions
    # reduce each to scalar self energy, so orientations invisible at root.
    petals=[(0,1,-1),(1,2,0),(2,0,-1),(0,3,-1),(3,4,1),(4,0,-1),(0,5,-1),(5,6,2),(6,0,-1)]
    A=graph_H(gs,petals);B=graph_H(hs,petals)
    pe=np.max(abs(eigh(A,eigvals_only=True)-eigh(B,eigvals_only=True)))
    pa=max(np.linalg.norm(root_amplitude(A,t)-root_amplitude(B,t)) for t in np.linspace(0,4,41))
    assert max(pe,pa)<1e-12
    # K4 star tree, chord orientations 1->2->3->1.
    edges=[(0,j,-1) for j in (1,2,3)]+[(1,2,0),(2,3,1),(3,1,2)]
    ans=[]
    for eps in (0.,.4,1.0):
        A=graph_H(gs,edges,eps);B=graph_H(hs,edges,eps)
        delta=np.array([moment(A,k)-moment(B,k) for k in range(7)])
        assert np.max(abs(delta[:5]))<1e-12 and abs(abs(delta[5])-12)<1e-12 and abs(delta[6]-2*eps*delta[5])<1e-12
        pred=eps*delta[5]/90
        rows=[]
        for t in (.1,.07,.04,.02):
            a=root_amplitude(A,t);b=root_amplitude(B,t)
            # normalized trace gives initially unpolarized root spin probability.
            dp=np.trace(a.conj().T@a-b.conj().T@b).real/2
            rows.append([t,float(dp),float(dp/t**6)])
        assert abs(rows[-1][-1]-pred)<.001
        ans.append(dict(onsite=eps,root_moments_difference=delta.tolist(),predicted_t6_contrast=pred,tests=rows))
    # Local basis gauge transforms of the frozen connection.
    rng=np.random.default_rng(13153);A=graph_H(gs,edges,.4); gres=0.
    for j in range(24):
        gauge=sparse.block_diag([U[r] for r in rng.integers(n,size=4)]).toarray()
        B=gauge@A@gauge.conj().T
        gres=max(gres,abs(np.linalg.norm(root_amplitude(A,.7))**2-np.linalg.norm(root_amplitude(B,.7))**2))
    assert gres<1e-12
    return dict(petal_spectrum_residual=pe,petal_root_propagator_residual=pa,triple_half_traces=[tr(gs[2]@gs[1]@gs[0]),tr(hs[2]@hs[1]@hs[0])],K4_populations=ans,gauge_residual=gres)
def dynamical():
    # Two parallel links oriented 0->1, mobile spin at vertex v and stationary root spin.
    # Basis ((g1,g2),v, mobile spin, ref spin). Gauge-fixed h=g1^-1 g2.
    d=n*n*8; idx=lambda a,b,v,s,r:(((a*n+b)*2+v)*2+s)*2+r
    # Lift the gauge-fixed representation to full Hilbert by averaging vertex 1.
    cols=[];rows=[];vals=[]
    rid=lambda h,v,s,r:((h*2+v)*2+s)*2+r
    for h,v,s,r,a,s1 in itertools.product(range(n),range(2),range(2),range(2),range(n),range(2)):
        z=(U[a] if v else I)[s1,s]/np.sqrt(n)
        if abs(z)>0:
            rows.append(idx(a,M[a,h],v,s1,r));cols.append(rid(h,v,s,r));vals.append(z)
    L=sparse.csr_matrix((vals,(rows,cols)),shape=(d,n*8))
    # residual simultaneous root gauge in tree gauge
    P=np.zeros((n*8,n*8),complex)
    for a,h,v in itertools.product(range(n),range(n),range(2)):
        hh=M[M[a,h],Iv[a]];i=rid(hh,v,0,0);j=rid(h,v,0,0)
        P[i:i+4,j:j+4]+=np.kron(U[a],U[a])/n
    ev,B=eigh(P);assert np.max(np.minimum(abs(ev),abs(ev-1)))<1e-12
    B=B[:,ev>.5];B=L@B
    assert B.shape==(d,24) and np.linalg.norm(B.conj().T@B-np.eye(24))<1e-12
    # Explicit gauge transforms for each vertex, check the full embedded basis.
    def gauge(h,vertex):
        row=[];col=[];val=[]
        for a,b,v,s,r,ss,rr in itertools.product(range(n),range(n),range(2),range(2),range(2),range(2),range(2)):
            a1,b1=(M[a,Iv[h]],M[b,Iv[h]]) if vertex==0 else (M[h,a],M[h,b])
            z=(U[h] if vertex==v else I)[ss,s]*(U[h] if vertex==0 else I)[rr,r]
            if abs(z)>0:row.append(idx(a1,b1,v,ss,rr));col.append(idx(a,b,v,s,r));val.append(z)
        return sparse.csr_matrix((val,(row,col)),shape=(d,d))
    gres=max(np.linalg.norm(gauge(a,v)@B-B) for a in range(n) for v in range(2))
    # Controlled gauge-matter hop and local central-averaging electric projector.
    row=[];col=[];val=[]
    for a,b,s,r,ss in itertools.product(range(n),range(n),range(2),range(2),range(2)):
        z=(U[a]+U[b])[ss,s]
        if abs(z)>0:row.append(idx(a,b,1,ss,r));col.append(idx(a,b,0,s,r));val.append(z)
    T=sparse.csr_matrix((val,(row,col)),shape=(d,d));T=-(T+T.conj().T)
    J=np.eye(n)-np.ones((n,n))/n
    E=sparse.kron(sparse.kron(J,np.eye(n))+sparse.kron(np.eye(n),J),sparse.eye(8)).tocsr()
    w=np.repeat([np.trace(U[a].conj().T@U[b]).real/2 for a in range(n) for b in range(n)],8)
    W=sparse.diags(w);V=sparse.eye(d)-W
    reduce=lambda A:B.conj().T@(A@B)
    e,t,k=map(reduce,[E,T,V])
    closure=max(np.linalg.norm(A@B-B@reduce(A)) for A in [E,T,V])
    sym=max(float(np.linalg.norm((G@A-A@G).data)) for G in [gauge(index(-1j*X),0),gauge(index(-1j*Y),1),gauge(index((I-1j*(X+Y+Z))/2),0),gauge(index((I-1j*(X+Y+Z))/2),1)] for A in [E,T,V])
    assert max(gres,closure,sym)<1e-10
    comm=np.linalg.norm(e@t-t@e)
    assert comm>1e-4
    # Gauge-invariant initial state flat loop, two spins singlet at root.
    psi=np.zeros(d,complex)
    for a in range(n):
        psi[idx(a,a,0,0,1)]=1/np.sqrt(2*n);psi[idx(a,a,0,1,0)]=-1/np.sqrt(2*n)
    x=B.conj().T@psi;assert np.linalg.norm(psi-B@x)<1e-12
    WM=reduce(W);P1=reduce(sparse.diags(np.tile(np.repeat([0.,1.],4),n*n)))
    def evo(j,time):
        A=.7*e+.9*k+j*t;ev,V=eigh(A);y=V@(np.exp(-1j*time*ev)*(V.conj().T@x))
        return [float(np.vdot(y,WM@y).real),float(np.vdot(y,P1@y).real),float(np.vdot(y,A@y).real)]
    series=[]
    for tm in (.25,.5,1.,2.,3.):
        j0=evo(0.,tm);j1=evo(1.,tm)
        series.append(dict(time=tm,frozen_head=j0,mobile_head=j1,wilson_difference=j1[0]-j0[0]))
    assert max(abs(a["wilson_difference"]) for a in series)>1e-3
    # Global center acts trivially on links and as -I on lone fundamental charge,
    # so a single charge cannot survive closed-graph Gauss projection.
    dim_formula=sum(np.trace(U[h]).real**2*sum(M[h,k0]==M[k0,h] for k0 in range(n)) for h in range(n))/n
    assert abs(2*dim_formula-B.shape[1])<1e-12
    return dict(full_hilbert_dimension=d,gauss_dimension=B.shape[1],burnside_dim_per_head_position=dim_formula,gauge_basis_residual=gres,hamiltonian_closure=closure,full_commutator_residual=sym,electric_matter_commutator=comm,real_time=series)
if __name__=="__main__":
    print(json.dumps(dict(code=code(),autonomous=autonomous(),dynamical=dynamical()),indent=2))
