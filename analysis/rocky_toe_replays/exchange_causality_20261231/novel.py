"""Positive non-CP temporal maps invisible to stabilizer W33 and arbitrary stabilizer histories."""
import itertools as it, collections, json
import numpy as np
rng=np.random.default_rng(1316301)
d=3;w=np.exp(2j*np.pi/3);I=np.eye(d, dtype=complex)
X=np.roll(I,1,axis=0);Z=np.diag(w**np.arange(d))
def kron(ms):
    out=np.array([[1]],complex)
    for a in ms:out=np.kron(out,a)
    return out
def D(v):
    n=len(v)//2;x=np.array(v[:n]);z=np.array(v[n:])
    return w**int(2*(x@z)%3)*kron([np.linalg.matrix_power(X,int(a))@np.linalg.matrix_power(Z,int(b)) for a,b in zip(x,z)])
def A(q,p):
    out=np.zeros((3,3),complex)
    for x in range(3):out[(q+x)%3,(q-x)%3]=w**(2*p*x%3)
    return out
def frames(n):
    labels=list(it.product(range(3),repeat=2*n))
    return labels,np.array([kron([A(q,p) for q,p in zip(v[:n],v[n:])]).T.reshape(-1) for v in labels])
def wigner(rho,F):
    vals=F@rho.reshape(-1)/len(rho)
    assert max(abs(vals.imag))<1e-10
    return vals.real
def local(U,n,k):return kron([U if j==k else I for j in range(n)])
def partialT(r,n,k):
    perm=list(range(2*n));perm[k],perm[n+k]=perm[n+k],perm[k]
    return r.reshape([3]*(2*n)).transpose(perm).reshape(r.shape)
def permutation(n,f):
    V=np.zeros((3**n,3**n),complex)
    for i,a in enumerate(it.product(range(3),repeat=n)):V[np.ravel_multi_index(tuple(f(a)),(3,)*n),i]=1
    return V
def swapmatrix(d):return np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
def choi(eta):return (1-eta)*np.eye(9)/9+eta*swapmatrix(3)/3
# exact W33 40 lines and 360 stabilizer outcome projectors
pts=[v for v in it.product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1]
lines={}
for a,b in it.combinations(pts,2):
    if (a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%3:continue
    S=tuple(sorted({tuple((i*np.array(a)+j*np.array(b))%3) for i,j in it.product(range(3),repeat=2)}))
    assert len(S)==9;lines[S]=(a,b)
assert len(pts)==len(lines)==40
st=[]
for a,b in lines.values():
    P,Q=D(a),D(b)
    assert np.max(abs(P@Q-Q@P))<1e-12
    for x,y in it.product(range(3),repeat=2):
        p=sum(w**(-x*i)*np.linalg.matrix_power(P,i) for i in range(3))/3
        q=sum(w**(-y*i)*np.linalg.matrix_power(Q,i) for i in range(3))/3
        R=p@q
        assert abs(np.trace(R)-1)<1e-12 and np.max(abs(R@R-R))<1e-12
        st.append(R)
st=np.array(st);assert len(st)==360
labels,F=frames(2)
Ws=np.array([wigner(R,F) for R in st])
assert min(Ws.flatten())>-1e-12 and np.max(abs(Ws.sum(axis=1)-1))<1e-12
# Wigner transform of partial transpose is exactly single momentum sign reflection.
loc={v:i for i,v in enumerate(labels)}
perm=np.array([loc[(v[0],v[1],(-v[2])%3,v[3])] for v in labels])
Tst=np.array([partialT(R,2,0) for R in st])
Wts=np.array([wigner(R,F) for R in Tst]);assert np.max(abs(Wts-Ws[:,perm]))<1e-12
p=(Tst.reshape(360,-1)@st.transpose(0,2,1).reshape(360,-1).T).real
assert min(p.flatten())>-1e-12 and max(p.flatten())<1+1e-12
# For every basis context, sums all one (ordering of st grouped in 40 sets of9).
assert np.max(abs(p.reshape(360,40,9).sum(axis=2)-1))<1e-12
P=permutation(2,lambda a:((a[0]+a[1])%3,(a[0]-a[1])%3))
S=np.array([0,1,-1],complex)/np.sqrt(2);magic=np.outer(S,S.conj());E=P.conj().T@np.kron(I,magic)@P
W1labels,F1=frames(1)
magic_W=wigner(magic,F1);assert abs(magic_W[0]+1/3)<1e-12
ctests=[]
for eta in (0,.1,.25,.3,.5,.75,1.):
    J=choi(eta);J2=np.kron(I/3,(1-eta)*I/3+eta*A(0,0))
    assert np.max(abs(P@J@P.conj().T-J2))<1e-12
    jw=wigner(J,F);assert min(jw)>-1e-12
    eig=np.linalg.eigvalsh(J)
    assert abs(eig[0]-(1-4*eta)/9)<1e-12
    pp=np.einsum('ij,sji->s',J,st).real;assert min(pp)>-1e-12
    assert np.max(abs(pp.reshape(40,9).sum(axis=1)-1))<1e-12
    val=np.trace(J@E).real;assert abs(val-(1-4*eta)/3)<1e-12
    for nu in (0,.25,.5,.75,1.):
        eff=P.conj().T@np.kron(I,nu*magic+(1-nu)*I/3)@P
        assert abs(np.trace(J@eff).real-(1-4*eta*nu)/3)<1e-12
        # Swap the magic resource from the measurement to input preparation.
        rho=eff/3;bell=np.eye(3).reshape(-1)/np.sqrt(3);Bell=np.outer(bell,bell)
        sig=eta*partialT(rho,2,0)+(1-eta)*np.kron(I/3,np.trace(rho.reshape(3,3,3,3),axis1=0,axis2=2))
        assert abs(np.trace(Bell@sig).real-(1-4*eta*nu)/9)<1e-12
    ctests.append(dict(eta=eta,min_Choi_eigenvalue=float(eig[0]),min_Wigner=float(min(jw)),stabilizer_outcome_min=float(min(pp)),stabilizer_outcome_max=float(max(pp)),magic_effect_probability=float(val)))
# Actual sequential 3-qutrit stabilizer histories, including nonpositive intermediate matrices.
n=3;N=27;_,F3=frames(n)
Four=w**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
Phase=np.diag([1,1,w])
sums=[]
for i,j in it.permutations(range(n),2):
    def add(a,i=i,j=j):
        aa=list(a);aa[j]=(aa[j]+aa[i])%3;return aa
    sums.append(permutation(n,add))
cliffs=[local(A,n,i) for A in (Four,Phase,X,Z) for i in range(n)]+sums
paulis=[local(np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)*w**(2*a*b%3),n,i) for i in range(n) for a,b in [(1,0),(0,1),(1,1),(1,2)]]
negative_states=0;tot=0;worstW=0.;worstP=0.;measurements=0
for _ in range(120):
    s=np.eye(N)[:,0].astype(complex)
    for j in range(10):s=cliffs[int(rng.integers(len(cliffs)))]@s
    R=np.outer(s,s.conj())
    for j in range(12):
        typ=int(rng.integers(3));k=int(rng.integers(n))
        if typ==0:
            C=cliffs[int(rng.integers(len(cliffs)))];R=C@R@C.conj().T
        elif typ==1:
            R=partialT(R,n,k)
        else:
            P0=paulis[int(rng.integers(len(paulis)))]
            Ps=[sum(w**(-a*t)*np.linalg.matrix_power(P0,t) for t in range(3))/3 for a in range(3)]
            prob=np.array([np.trace(P@R).real for P in Ps]);worstP=min(worstP,min(prob))
            assert min(prob)>-1e-10 and abs(sum(prob)-1)<1e-10
            prob=np.maximum(prob,0);prob/=sum(prob);a=int(rng.choice(3,p=prob));K=Ps[a]
            R=K@R@K;R/=np.trace(R);measurements+=1
        val=wigner(R,F3);worstW=min(worstW,min(val))
        assert min(val)>-1e-10 and abs(sum(val)-1)<1e-10
        if np.linalg.eigvalsh((R+R.conj().T)/2)[0]<-1e-8:negative_states+=1
        tot+=1
# Finite positivity-test impossibility: one rotated transpose family passes arbitrary finite tests even with magic outcomes.
finite=[]
for cnt in (20,100,300):
    A=rng.normal(size=(cnt,9))+1j*rng.normal(size=(cnt,9));A/=np.linalg.norm(A,axis=1)[:,None];effects=np.concatenate([st,np.einsum('si,sj->sij',A,A.conj()),E[None]/3])
    U,R=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)));U=U@np.diag(np.diag(R)/abs(np.diag(R)))
    V=np.kron(U,I);J0=np.eye(9)/9;J1=V@choi(1)@V.conj().T
    p0=np.einsum('ij,sji->s',J0,effects).real;p1=np.einsum('ij,sji->s',J1,effects).real
    delta=p1-p0;hi=min(1.,min([-a/b for a,b in zip(p0,delta) if b<0],default=1.))
    assert hi>.25
    e=(hi+.25)/2;J=J0+e*(J1-J0);val=p0+e*delta
    assert min(val)>0 and np.linalg.eigvalsh(J)[0]<0
    finite.append(dict(fixed_effects=len(effects),largest_feasible_eta=float(hi),chosen_nonCP_eta=float(e),minimum_test_probability=float(min(val)),negative_Choi_eigenvalue=float(np.linalg.eigvalsh(J)[0])))
print(json.dumps(dict(W33=dict(points=len(pts),lines=len(lines),stabilizer_outcomes=len(st),all_stabilizer_probe_effect_pairs=int(p.size),min_probability=float(min(p.flatten())),max_probability=float(max(p.flatten())),max_Wigner_partialTranspose_error=float(np.max(abs(Wts-Ws[:,perm]))),probability_multiplicities={str(k):int(v) for k,v in collections.Counter(np.rint(p.flatten()*9).astype(int)).items()}),Choi_threshold_controls=ctests,strange_Wigner=magic_W.tolist(),sequential=dict(histories=120,steps=tot,measurements=measurements,nonpositive_intermediate_states=negative_states,minimum_Wigner=float(worstW),minimum_measurement_probability=float(worstP)),finite_positive_effect_controls=finite),indent=2))
