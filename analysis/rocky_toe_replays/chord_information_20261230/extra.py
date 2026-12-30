#!/usr/bin/env python3
"""Clifford chord instrument: hidden spinor transport, orientation and records."""
import itertools,json,math
import numpy as np
from scipy.spatial import ConvexHull

I2=np.eye(2,dtype=complex); I4=np.eye(4,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
S=np.array([X,Y,Z])
G=np.array([np.kron(X,I2),np.kron(Y,I2),np.kron(Z,X),np.kron(Z,Y)])
g5=G[0]@G[1]@G[2]@G[3]
rng=np.random.default_rng(131520)
def dagger(a): return a.conj().T
def mx(a): return float(np.max(np.abs(a)))
def gamma(x): return np.einsum('i,ijk->jk',x,G)
def P(x): return (I4+gamma(x))/2
def base(p):
    return np.linalg.eigh(p)[1][:,-2:]
def unit():
    x=rng.normal(size=4)
    return x/np.linalg.norm(x)
def edge(x,y):
    p,q=P(x),P(y); c=float(x@y); a=(1+c)/2; b=1-a
    n=(y-c*x)/np.sqrt(1-c*c)
    B,C=base(p),base(q)
    K=C.conj().T@q@B
    L=C.conj().T@g5@(I4-q)@B
    V,W=K/np.sqrt(a),L/np.sqrt(b)
    U=dagger(V)@W
    uref=dagger(B)@gamma(n)@g5@B
    rotor=(I4+gamma(y)@gamma(x))/np.sqrt(2*(1+c))
    # Corrected, but flag discarded, relative to the positive branch ideal lift.
    R=np.array([[np.trace(s@(a*t+b*U@t@dagger(U))).real/2 for t in S] for s in S])
    axis=np.array([(np.trace(s@U)/(2j)).real for s in S])
    expected=c*np.eye(3)+(1-c)*np.outer(axis,axis)
    # Reference Choi state Bell overlap of channel = weighted sums |Tr U|²/4.
    fidelity=a+b*abs(np.trace(U))**2/4
    vals=[mx(p@q@p-a*p),mx(dagger(V)@V-I2),mx(dagger(W)@W-I2),
          mx(U-uref),mx(U@U+I2),float(abs(np.trace(U))),
          mx(rotor@p@dagger(rotor)-q),mx(C.conj().T@rotor@B-V),
          mx(R-expected),float(abs(fidelity-a)),mx(dagger(K)@K+dagger(L)@L-I2)]
    assert max(vals)<2e-10
    return max(vals)

def perm_even(p):
    return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
def cell600():
    golden=(1+np.sqrt(5))/2
    v=[sg*np.eye(4)[i] for i in range(4) for sg in [-1,1]]
    v += [np.array(s)/2 for s in itertools.product([-1,1],repeat=4)]
    for perm in itertools.permutations(range(4)):
        if not perm_even(perm):continue
        arr=np.array([0.,.5,golden/2,(golden-1)/2])[list(perm)]
        for s in itertools.product([-1,1],repeat=3):
            x=arr.copy();x[x!=0]*=np.array(s); v.append(x)
    v=np.array(v)
    assert len(v)==120 and len(np.unique(v,axis=0))==120
    assert mx(np.linalg.norm(v,axis=1)-1)<1e-12
    return v

def word(verts):
    out=I4
    for x in verts: out=P(x)@out
    return out
def chiral_trace(verts):
    return float((np.trace(g5@word(verts))/4).real)

def hadamard_actual(verts):
    # Four dedicated zero ancillas; the all-zero block of each unitary is P_x.
    # As a coherent controlled branch this gives unconditional X expectation Re Tr(A)/4.
    M=np.eye(64,dtype=complex)
    for j,x in enumerate(verts):
        v=P(x);w=I4-v
        R=np.zeros((64,64),complex)
        for a in range(16):
            R[4*a:4*a+4,4*a:4*a+4]=v
            b=a^(1<<j)
            R[4*b:4*b+4,4*a:4*a+4]=w
        assert mx(R@dagger(R)-np.eye(64))<1e-12
        M=R@M
    M=np.kron(np.eye(16),g5)@M
    vals=[]
    for j in range(4):
        v=np.eye(64,dtype=complex)[:,j]
        out0=(v+M@v)/2
        out1=(v-M@v)/2
        vals.append(np.vdot(out0,out0).real-np.vdot(out1,out1).real)
    return float(np.mean(vals))

def general_clifford():
    # Row-Pascal spectral sectors of the actual spinor channel, not scalar graph counts.
    out=[]
    for m in [2,3,4,5]:
        d=2*m-1; D=2**(m-1); ambient=2**m
        def kronprod(fs):
            a=np.ones((1,1),complex)
            for f in fs:a=np.kron(a,f)
            return a
        gg=[]
        for j in range(m):
            gg.append(kronprod([Z]*j+[X]+[I2]*(m-j-1)))
            gg.append(kronprod([Z]*j+[Y]+[I2]*(m-j-1)))
        star=(1j**m)*np.eye(ambient,dtype=complex)
        for g in gg:star=star@g
        P0=(np.eye(ambient)+gg[-1])/2;B=np.linalg.eigh(P0)[1][:,-D:]
        W=np.array([dagger(B)@g@star@B for g in gg[:-1]])
        I=np.eye(D)
        err=max(mx(W[i]@W[j]+W[j]@W[i]+2*(i==j)*I) for i in range(d) for j in range(d))
        words=[];eigen_res=[];rows=[];l=.43;c=np.cos(l);a=(1+c)/2;b=1-a
        for k in range((d-1)//2+1):
            beta=(-1)**k*(1-2*k/d);lam=a+b*beta
            rate=(d/2)*(1-beta)
            for inds in itertools.combinations(range(d),k):
                A=I.copy()
                for i in inds:A=A@W[i]
                actual=a*A+b/d*sum(w@A@dagger(w) for w in W)
                eigen_res.append(mx(actual-lam*A))
                words.append(A.ravel()/np.sqrt(D))
            rows.append(dict(grade=k,multiplicity=math.comb(d,k),eigenvalue=lam,brownian_decay_rate=rate))
        U=np.array(words)
        assert len(U)==D**2
        orth=mx(U@U.conj().T-np.eye(D**2))
        assert max([err,orth]+eigen_res)<2e-12
        kraus=np.array([I]+list(W)).reshape(d+1,-1)/np.sqrt(D)
        kraus_orth=mx(kraus@kraus.conj().T-np.eye(d+1))
        assert kraus_orth<2e-12
        # Folded-cube projective labels and actual Clifford multiplication.
        size=2**(d-1); gens=[1<<j for j in range(d-1)]+[size-1]
        labelwords=[]
        for mask in range(size):
            A=I.copy()
            for i in range(d-1):
                if mask>>i&1:A=A@W[i]
            labelwords.append(A)
        group_error=max(abs(1-abs(np.trace(dagger(labelwords[mask^g])@W[i]@labelwords[mask]))/D)
                        for mask in range(size) for i,g in enumerate(gens))
        assert group_error<2e-12
        K=a*np.eye(size)
        inds=np.arange(size)
        for g in gens:K[inds,inds^g]+=b/d
        expected_eigs=sorted([r['eigenvalue'] for r in rows for _ in range(r['multiplicity'])])
        fold_error=mx(np.linalg.eigvalsh(K)-expected_eigs)
        nstep=7
        f=float(np.linalg.matrix_power(K,nstep)[0,0])
        ftrace=sum(x**nstep for x in expected_eigs)/size
        assert max(fold_error,abs(f-ftrace))<2e-12
        out.append(dict(sphere_dimension=d,logical_dimension=D,ambient_dimension=ambient,
                        grades=rows,orthogonality_error=orth,clifford_error=err,
                        eigenspace_error=max(eigen_res),minimal_dilation_dimension=d+1,
                        kraus_orthogonality_error=kraus_orth,
                        folded_cube_vertices=size,projective_group_test_count=size*d,
                        projective_group_error=group_error,folded_spectrum_error=fold_error,
                        seven_step_return_fidelity=f,seven_step_superoperator_trace_fidelity=ftrace))
    return out

def run():
    assert max(mx(G[i]@G[j]+G[j]@G[i]-2*(i==j)*I4) for i in range(4) for j in range(4))<1e-12
    assert mx(g5@g5-I4)<1e-12
    e=[]
    for _ in range(200):
        x=unit();n=unit();n-=x*(x@n);n/=np.linalg.norm(n)
        angle=rng.uniform(.03,3.08);y=np.cos(angle)*x+np.sin(angle)*n
        e.append(edge(x,y))
    V=cell600();h=ConvexHull(V)
    ed=sorted(set(tuple(sorted(pair)) for tet in h.simplices for pair in itertools.combinations(tet,2)))
    assert len(ed)==720 and len(h.simplices)==600
    for i,j in ed:e.append(edge(V[i],V[j]))
    orient=[]; dets=[]; reflection=[]; births=[]; blind=[]; had=[]
    Reflect=np.diag([-1.,1,1,1])
    for k,vs in enumerate([V[t] for t in h.simplices]+[np.array([unit() for j in range(4)]) for i in range(100)]):
        d=np.linalg.det(vs);dets.append(abs(d))
        signal=chiral_trace(vs);orient.append(abs(signal-d/16))
        flipped=vs@Reflect
        reflection.append(abs(chiral_trace(flipped)+signal))
        blind.append(abs(np.trace(word(vs))-np.trace(word(flipped))))
        weights=rng.uniform(.1,1,size=4);weights/=weights.sum()
        y=weights@vs;L=np.linalg.norm(y);y/=L
        for j in range(4):
            child=vs.copy();child[j]=y
            births.append(abs(chiral_trace(child)-weights[j]/L*signal))
        if k<20 or 600<=k<620:had.append(abs(hadamard_actual(vs)-signal))
    assert max(orient+reflection+births+blind+had)<2e-12
    # Full branch record product census in a fixed transported spin frame.
    # Map each SU2 unitary to sign-fixed real quaternion; global phase ± only.
    def quat(U):
        q=np.r_[np.trace(U).real/2,[(np.trace(s@U)/(2j)).real for s in S]]
        q/=np.linalg.norm(q)
        idx=np.argmax(np.abs(q))
        return q if q[idx]>0 else -q
    N=10; axes=rng.normal(size=(N,3));axes/=np.linalg.norm(axes,axis=1)[:,None]
    ops=1j*np.einsum('ni,ijk->njk',axes,S)
    products=[]
    for bits in itertools.product([0,1],repeat=N):
        U=I2
        for j,b in enumerate(bits):
            if b:U=ops[j]@U
        products.append(quat(U))
    Q=np.array(products)
    D=np.abs(Q@Q.T);np.fill_diagonal(D,0)
    sep=float(np.sqrt(max(0,2-2*np.max(D))))
    assert sep>1e-6
    # Brownian fixed-angle tests. In the ideal transported frame each tangent
    # axis is uniform independently, so noisy spin vector updates by R_j.
    # Use both conditional expectation channels (no Monte Carlo branch noise)
    # and the explicit geometric random walk for the positional correlation.
    MC=12000
    rows=[]
    for l,N in [(.23,18),(.42,12),(.68,8)]:
        c=np.cos(l);s=np.sin(l);sp=np.zeros((MC,3));sp[:,2]=1
        pos=np.zeros((MC,4));pos[:,0]=1
        for _ in range(N):
            n=rng.normal(size=(MC,3));n/=np.linalg.norm(n,axis=1)[:,None]
            sp=c*sp+(1-c)*(sp*n).sum(axis=1)[:,None]*n
            t=rng.normal(size=(MC,4));t-=(t*pos).sum(axis=1)[:,None]*pos
            t/=np.linalg.norm(t,axis=1)[:,None]
            pos=c*pos+s*t
        predicted=((1+2*c)/3)**N; expected_pos=c**N
        obs=float(np.mean(sp[:,2])); obspos=float(np.mean(pos[:,0]))
        assert abs(obs-predicted)<.012 and abs(obspos-expected_pos)<.025
        rows.append(dict(angle=l,steps=N,samples=MC,spin_observed=obs,
                         spin_predicted=predicted,position_observed=obspos,
                         position_predicted=expected_pos))
    # Exact asymptotic coefficients at time tau=1, integer step floor.
    def h2(p):return -p*math.log2(p)-(1-p)*math.log2(1-p)
    br=[]
    for l in [.4,.2,.1,.05,.025,.0125,.00625]:
        n=int(6/l**2); b=math.sin(l/2)**2; c=math.cos(l)
        spin=((1+2*c)/3)**n; pos=c**n
        ratio=math.log(spin)/math.log(pos)
        entropy=n*h2(b)
        br.append(dict(angle=l,steps=n,spin=spin,position=pos,exponent_ratio=ratio,
                   expected_failure_count=n*b,history_bits=entropy,
                   entropy_minus_divergent=entropy-1.5*math.log2(1/l**2)))
    assert abs(br[-1]['exponent_ratio']-2/3)<1.e-5
    c=(1+np.sqrt(5))/4;b=(1-c)/2
    return dict(edge_checks=len(e),edge_max_residual=max(e),orientation_checks=len(orient),
                reflected_residual=max(reflection),orientation_residual=max(orient),
                untagged_trace_reflection=max(blind),birth_child_checks=len(births),
                birth_residual=max(births),hadamard_controls=len(had),hadamard_residual=max(had),
                cell600=dict(vertices=len(V),edges=len(ed),cells=len(h.simplices),
                    adjacent_inner_product=c,failure_probability=b,
                    one_step_spin_factor=(1+2*c)/3,history_entropy_bits=h2(b),
                    chirality_signal_abs_min=min(dets[:600])/16,
                    chirality_signal_abs_max=max(dets[:600])/16),
                classical_record_products=len(products),
                minimum_projective_product_separation=sep,random_walk_rows=rows,
                brownian_limit_rows=br,pascal_spin_spectra=general_clifford())
if __name__=='__main__':print(json.dumps(run(),indent=2))
