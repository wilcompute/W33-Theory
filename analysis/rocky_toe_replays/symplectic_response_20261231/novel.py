"""Adaptive word-character tomography, generic anchor reduction and exact Weyl orientation witness."""
import itertools as it, json, math
import numpy as np
rng=np.random.default_rng(1315902)
class Oracle:
    def __init__(self,U):
        self.U=U;self.d=len(U[0]);self.cache={};self.maxlen=0
    def read(self,w):
        # w=(signed nonzero generator labels), products left to right
        q=[]
        for a in w:
            if q and q[-1]==-a:q.pop()
            else:q.append(a)
        q=tuple(q)
        if not q:return 1.+0j
        qi=tuple(-a for a in q[::-1])
        if qi in self.cache:return self.cache[qi].conjugate()
        if q not in self.cache:
            self.maxlen=max(self.maxlen,len(q));V=np.eye(self.d,dtype=complex)
            for a in q:
                W=self.U[abs(a)-1];V=V@(W if a>0 else W.conj().T)
            self.cache[q]=np.trace(V)/self.d
        return self.cache[q]
def adjw(w):return tuple(-a for a in w[::-1])

def adaptive(O,m,d):
    words=[()];G=np.ones((1,1),complex);left={};rank_tests=0;raw_bound=0;minpivot=1.;maxdep=0.
    b=0
    while b<len(words):
        for i in range(1,m+1):
            w=(i,)+words[b];r=len(words)
            g=np.array([O.read(adjw(v)+w) for v in words]);raw_bound+=r
            x=np.linalg.solve(G,g);pivot=1-np.vdot(g,x).real
            rank_tests+=1
            if pivot>1e-9:
                assert len(words)<d*d
                minpivot=min(minpivot,pivot)
                A=np.empty((r+1,r+1),complex);A[:r,:r]=G;A[:r,r]=g;A[r,:r]=g.conj();A[r,r]=1
                G=A;words.append(w);y=np.zeros(r+1,complex);y[r]=1.;left[i,b]=y
            else:
                maxdep=max(maxdep,abs(pivot));left[i,b]=x
        b+=1
    r=len(words);L=[]
    for i in range(1,m+1):
        M=np.column_stack([np.pad(left[i,b],(0,r-len(left[i,b]))) for b in range(r)])
        L.append(M)
    assert raw_bound<=m*r*r and O.maxlen<=2*r-1
    worst=max(float(np.max(abs(M.conj().T@G@M-G))) for M in L);assert worst<1e-8
    return words,G,L,dict(rank=r,queries=len(O.cache),raw_bound=raw_bound,worst_case_query_bound=m*d**4,rank_tests=rank_tests,max_word_length=O.maxlen,min_positive_pivot=minpivot,max_dependent_pivot=maxdep,unitary_left_residual=worst)
def reconstruct_trace(G,L,w):
    x=np.eye(len(G),dtype=complex)[:,0]
    for a in w[::-1]:
        M=L[abs(a)-1];x=M@x if a>0 else np.linalg.solve(M,x)
    return G[0]@x
def haar(d):
    Q,R=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));return Q@np.diag(np.diag(R)/abs(np.diag(R)))
def su(d):
    U=haar(d);return U*np.exp(-1j*np.angle(np.linalg.det(U))/d)
def direct(w,U):
    V=np.eye(len(U[0]),dtype=complex)
    for a in w:W=U[abs(a)-1];V=V@(W if a>0 else W.conj().T)
    return np.trace(V)/len(V)
def test_adaptive(U,expected):
    d=len(U[0]);m=len(U);O=Oracle(U);word,G,L,rec=adaptive(O,m,d);assert len(word)==expected
    K=haar(d);U2=[K@u@K.conj().T for u in U]
    O2=Oracle(U2);w2,G2,L2,_=adaptive(O2,m,d);assert word==w2
    conj_err=max(np.max(abs(G-G2)),max(np.max(abs(x-y)) for x,y in zip(L,L2)));assert conj_err<1e-8
    worst=0.
    for _ in range(200):
        w=tuple(int(a) for a in rng.choice(np.r_[np.arange(1,m+1),-np.arange(1,m+1)],size=int(rng.integers(1,21))))
        worst=max(worst,abs(reconstruct_trace(G,L,w)-direct(w,U)))
    assert worst<1e-8;rec.update(word_checks=200,worst_character_error=float(worst),conjugate_data_error=float(conj_err),d=d,m=m)
    return rec
# generic and reducible algebra controls
cases=[]
cases.append(test_adaptive([su(3) for _ in range(81)],9))
cases.append(test_adaptive([np.diag(np.exp(1j*rng.normal(size=4))) for _ in range(5)],4))
cases.append(test_adaptive([np.kron(np.eye(2),su(2)) for _ in range(5)],4)) # multiplicity two block
cases.append(test_adaptive([np.diag([1,1,1])],1))
cases.append(test_adaptive([np.block([[su(2),np.zeros((2,1))],[np.zeros((1,2)),np.ones((1,1))]]) for _ in range(4)],5))

# Generic spectral anchor: no physically available projectors necessary, expand trace characters.
def projector_polys(lam):
    out=[]
    for a,x in enumerate(lam):
        p=np.array([1.+0j])
        for b,y in enumerate(lam):
            if a!=b:p=np.convolve(p,np.array([-y,1]))/(x-y)
        out.append(p)
    return out
def pword(O,Ps,letters):
    # Tr(P_a U_i P_b U_j...) (unnormalized) via polynomial powers of generator 1.
    total=0j
    for powers in it.product(range(O.d),repeat=len(letters)):
        z=1.+0j;w=()
        for p,(a,i) in zip(powers,letters):
            z*=Ps[a][p];w+=(1,)*p+(i,)
        total+=z*O.read(w)
    return total*O.d
def generic_anchor(U):
    d=len(U[0]);m=len(U);O=Oracle(U)
    p=[O.read((1,)*k)*d for k in range(1,d+1)];e=[1.+0j]
    for k in range(1,d+1):e.append(sum((-1)**(j-1)*p[j-1]*e[k-j] for j in range(1,k+1))/k)
    lam=sorted(np.roots([(-1)**j*x for j,x in enumerate(e)]),key=np.angle)
    Ps=projector_polys(lam);T=np.zeros((m,d,d),complex);T[0]=np.diag(lam)
    rel=np.zeros_like(T);nproj=0
    for i in range(1,m):
        for a in range(d):
            T[i,a,a]=pword(O,Ps,[(a,i+1)]);nproj+=1
            for b in range(d):
                if a!=b:
                    rel[i,a,b]=pword(O,Ps,[(a,i+1),(b,-2)]);nproj+=1
    assert np.min([rel[1,a,b].real for a in range(d) for b in range(d) if a!=b])>1e-6
    for b in range(1,d):
        T[1,0,b]=np.sqrt(rel[1,0,b].real)
        T[1,b,0]=pword(O,Ps,[(0,2),(b,2)])/T[1,0,b];nproj+=1
    for b,c in it.permutations(range(1,d),2):
        T[1,b,c]=pword(O,Ps,[(0,2),(b,2),(c,2)])/(T[1,0,b]*T[1,c,0]);nproj+=1
    for i in range(2,m):
        for a,b in it.permutations(range(d),2):T[i,a,b]=rel[i,a,b]/T[1,a,b].conjugate()
    assert nproj==(m-1)*d*d+(d-1)**2
    # Validation vs known anchor eigensystem, not used by reconstruction.
    eig,Q=np.linalg.eig(U[0]);ord=np.argsort(np.angle(eig));Q=Q[:,ord]
    B=np.array([Q.conj().T@u@Q for u in U]);D=np.diag([1]+[np.exp(1j*np.angle(B[1,0,b])) for b in range(1,d)])
    B=np.array([D@u@D.conj().T for u in B]);worst=float(np.max(abs(T-B)));assert worst<1e-8
    uerr=float(max(np.max(abs(t.conj().T@t-np.eye(d))) for t in T));assert uerr<1e-8
    return dict(d=d,m=m,projector_contractions=nproj,spectral_trace_queries=d,total_contractions_plus_spectral=nproj+d,raw_trace_queries=len(O.cache),max_word_length=O.maxlen,joint_gauge_error=worst,unitarity_residual=uerr)
anchor_cases=[]
for d,m in [(2,81),(3,81),(4,12)]:
    phases=np.linspace(-.85,.85,d);Q=haar(d);W=Q@np.diag(np.exp(1j*phases))@Q.conj().T
    anchor_cases.append(generic_anchor([W]+[su(d) for _ in range(m-1)]))

# Exact cyclotomic Weyl orientation witness: X^x Z^z omega^c, ZX=omega XZ.
def weyl_trace(word,d,mirror=False):
    x=z=c=0
    for a in word:
        xx=(1 if a==1 else -1 if a==-1 else 0);zz=(1 if a==2 else -1 if a==-2 else 0)*(-1 if mirror else 1)
        c=(c+z*xx)%d;x=(x+xx)%d;z=(z+zz)%d
    return c if x==z==0 else None  # exact exponent, None means zero
weyl=[]
for d in (2,3,4,5,7,11):
    counts=[]
    for n in range(1,6):
        counts.append(sum(weyl_trace(w,d)!=weyl_trace(w,d,True) for w in it.product((1,-1,2,-2),repeat=n)))
    assert counts[:3]==[0,0,0]
    if d==2:assert counts==[0]*5
    else:assert counts[3]==8
    weyl.append(dict(d=d,length_1_to_5_mismatch=counts,commutator_exponent=weyl_trace((1,2,-1,-2),d),mirror_commutator_exponent=weyl_trace((1,2,-1,-2),d,True)))
# H27 leading population witness: ring seam is the central commutator eigenphase.
def cprob(H,k):
    v=np.eye(len(H),dtype=complex)[:,0];a=[v[-1]]
    for r in range(1,k+1):
        v=H@v*(-1j/r);a.append(v[-1])
    return sum(a[r]*a[k-r].conjugate() for r in range(k+1)).real
def ring(z,V):
    H=np.zeros((4,4),complex)
    for i in range(4):
        j=(i+1)%4;H[j,i]=z if i==3 else 1.;H[i,j]=H[j,i].conjugate()
    H[1,1]=V;return H
om=np.exp(-2j*np.pi/3);v=1.;dc=cprob(ring(om,v),5)-cprob(ring(om,-v),5);dm=cprob(ring(om.conjugate(),v),5)-cprob(ring(om.conjugate(),-v),5)
assert abs(dc-math.sqrt(3)/12)<1e-15 and abs(dm+math.sqrt(3)/12)<1e-15
print(json.dumps(dict(adaptive_cases=cases,generic_anchor_cases=anchor_cases,weyl_word_census=weyl,H27_population=dict(passive_c4=cprob(ring(om,0),4),passive_mirror_c4=cprob(ring(om.conjugate(),0),4),detune_c5_contrast=dc,mirror_detune_c5_contrast=dm,difference=dc-dm)),indent=2))
