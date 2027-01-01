"""Closed five-blank quantum history and genuinely relational spin clock.
Run OPENBLAS_NUM_THREADS=1 python holonomy_clock.py > holonomy_clock.json.
NumPy, SciPy, SymPy.
"""
import math,itertools,json
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.linalg import expm, eigh
import sympy as sp

X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]);I=np.eye(2,dtype=complex)
P=[X,Y,Z]
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],dtype=float)
N=(np.eye(5)-np.ones((5,5))/5)/math.sqrt(4/5)
F0=np.vstack([np.zeros((1,3)),tet/2])
assert np.allclose(F0.T@F0,np.eye(3)) and np.max(abs(N[:,0]@F0))<1e-14

def full_link(i,j,kind):
    a,b=N[:,i],N[:,j];A=np.outer(b,a)-np.outer(a,b)
    if kind=='directed':
        L=np.eye(5)+A+A@A/(1+np.dot(a,b))
    else:
        R=np.eye(5)-2*np.outer(a,a);W=np.eye(5);W[[i,j]]=W[[j,i]]
        # -L on the sum-zero W4 only, identity on common mean.
        L=-(W@R)+2*np.ones((5,5))/5
    assert np.max(abs(L.T@L-np.eye(5)))<1e-12 and np.max(abs(L@a-b))<1e-12
    return L

def spin(R):
    # Canonical positive scalar for directed shortest connection; at pi, fix axis sign.
    q=Rotation.from_matrix(R).as_quat();w=q[-1];xyz=q[:3]
    if w<-1e-10 or abs(w)<=1e-10 and xyz[np.flatnonzero(abs(xyz)>1e-10)[0]]<0:
        q=-q;w=q[-1];xyz=q[:3]
    U=w*I-1j*sum(x*p for x,p in zip(xyz,P))
    assert np.max(abs(U.conj().T@U-I))<1e-12
    R2=np.array([[np.trace(p@U@q@U.conj().T).real/2 for q in P]for p in P])
    assert np.max(abs(R2-R))<1e-12
    return U

def edges(kind):
    F=[F0]+[full_link(0,j,kind)@F0 for j in range(1,5)]
    T={}
    R={}
    for i,j in itertools.combinations(range(5),2):
        R[i,j]=F[j].T@full_link(i,j,kind)@F[i]
        assert abs(np.linalg.det(R[i,j])-1)<1e-12
        if i==0:assert np.max(abs(R[i,j]-np.eye(3)))<1e-12
        if kind=='polar' and i>0:
            u=tet[i-1]-tet[j-1];u/=np.linalg.norm(u)
            assert np.max(abs(R[i,j]-(2*np.outer(u,u)-np.eye(3))))<1e-12
        T[i,j]=spin(R[i,j])
    return T,R

def qU(q):return q[0]*I-1j*sum(x*p for x,p in zip(q[1:],P))
def octa_group():
    q=[]
    for i in range(4):
        for t in [-1,1]:
            a=np.zeros(4);a[i]=t;q.append(a)
    for t in itertools.product([-1,1],repeat=4):q.append(np.array(t)/2)
    for i,j in itertools.combinations(range(4),2):
        for a,b in itertools.product([-1,1],repeat=2):
            Q=np.zeros(4);Q[i]=a/math.sqrt(2);Q[j]=b/math.sqrt(2);q.append(Q)
    assert len(q)==48
    return [qU(v)for v in q],q

def count_group(T,G):
    gen=list(T.values());group=[I];visited={0} # replace with matching index
    def ix(U):
        d=[np.linalg.norm(U-g)for g in G];i=int(np.argmin(d))
        assert d[i]<1e-10
        return i
    seen={ix(I)};todo=[I]
    for u,v in itertools.product(G,repeat=2):ix(u@v)
    while todo:
        u=todo.pop()
        for g in gen:
            v=g@u;i=ix(v)
            if i not in seen:seen.add(i);todo.append(v)
    assert len(seen)==48
    return len(seen)

def tensor(U,n):
    K=np.ones((1,1),complex)
    for _ in range(n):K=np.kron(K,U)
    return K

def sym_rep(U,n):
    # normalized Dicke sector matrix: column input excitation k and row output l.
    M=np.zeros((n+1,n+1),complex)
    a,b,c,d=U.ravel()
    for k,l in itertools.product(range(n+1),repeat=2):
        t=0j
        # r output - from n-k input +; s=l-r output - from k input -
        for r in range(max(0,l-k),min(l,n-k)+1):
            s=l-r
            t+=math.comb(n-k,r)*math.comb(k,s)*a**(n-k-r)*c**r*b**(k-s)*d**s
        M[l,k]=t*math.sqrt(math.comb(n,k)/math.comb(n,l))
    assert np.max(abs(M.conj().T@M-np.eye(n+1)))<1e-10
    return M

def parent(T,n,rep=tensor):
    d=rep(I,n).shape[0];H=4*np.eye(5*d,dtype=complex)
    for i,j in T:
        U=rep(T[i,j],n)
        H[j*d:(j+1)*d,i*d:(i+1)*d]=-U
        H[i*d:(i+1)*d,j*d:(j+1)*d]=-U.conj().T
    return H

def summary(e):
    assert min(e)>-1e-9
    vals=[]
    for a in e:
        if vals and abs(a-vals[-1][0])<1e-8:vals[-1][1]+=1
        else:vals.append([0. if abs(a)<1e-9 else float(a),1])
    return vals
def swap(n,a,b):
    d=1<<n;S=np.zeros((d,d),float)
    for j in range(d):
        x=(j>>(n-1-a))&1;y=(j>>(n-1-b))&1
        i=j^(((x^y)<<(n-1-a))|((x^y)<<(n-1-b)))
        S[i,j]=1
    return S

def logical():
    # explicit four spin singlet basis from (12),(34) and (13),(24)
    sing=np.array([0,1,-1,0],float)/math.sqrt(2)
    A=np.kron(sing,sing);B=swap(4,1,2)@A
    x=B-np.dot(A,B)*A;x/=np.linalg.norm(x);Q=np.column_stack([A,x])
    assert np.max(abs(Q.T@Q-np.eye(2)))<1e-12
    for p in P:
        H=sum(np.kron(np.eye(1<<k),np.kron(p,np.eye(1<<(3-k))))for k in range(4))
        assert np.max(abs(H@Q))<1e-12
    S12=swap(4,0,1);S23=swap(4,1,2)
    A=Q.T@S12@Q;B=Q.T@S23@Q
    assert np.max(abs(S12@Q-Q@A))<1e-12 and np.max(abs(S23@Q-Q@B))<1e-12
    # no single spin resolves encoded state: projected local spin observable is zero
    local=max(np.max(abs(Q.T@np.kron(np.eye(1<<k),np.kron(p,np.eye(1<<(3-k))))@Q))
              for k in range(4)for p in P)
    assert local<1e-12
    # pair swaps have nonparallel axes; commutator magnitude sqrt(3).
    assert abs(np.linalg.norm(A@B-B@A,2)-math.sqrt(3))<1e-12
    # Two singlet blocks, direct Page-Wootters stationary relation. A eigenvalues -1,+1.
    v,T=np.linalg.eigh(A)
    g=np.kron(T[:,0],T[:,1])+np.kron(T[:,1],T[:,0]);g/=math.sqrt(2)
    H=np.kron(A,I)+np.kron(I,A);assert np.max(abs(H@g))<1e-12
    # Clock states evolve with A; conditional system state evolves with A (conjugate coefficients).
    rows=[]
    for t in np.linspace(0,np.pi,25):
        ct=expm(-1j*t*A)@((T[:,0]+T[:,1])/math.sqrt(2))
        obs=(np.kron(ct.conj()[None,:],I)@g).ravel()
        pr=float(np.vdot(obs,obs).real);obs/=math.sqrt(pr)
        target=expm(-1j*t*A)@((T[:,0]+T[:,1])/math.sqrt(2))
        err=float(np.linalg.norm(obs-target))
        assert err<1e-12
        rows.append([float(t),pr,err])
    # Clock states exactly orthogonal at pi/2, recur at pi up to phase.
    return Q,dict(S12=A.tolist(),S23=B.tolist(),logical_commutator_norm=float(np.linalg.norm(A@B-B@A,2)),
                  projected_single_spin_residual=float(local),stationary_state_residual=float(np.linalg.norm(H@g)),conditional=rows,
                  orthogonal_time_spacing=math.pi/2,projective_period=math.pi)

def erasure(Q,G):
    rows=[]
    for lost in range(4):
        ax=np.moveaxis(Q.reshape([2]*4+[2]),lost,0).reshape(2,8,2)
        D=math.sqrt(2)*np.concatenate([ax[0],ax[1]],axis=1)
        assert np.max(abs(D.conj().T@D-np.eye(4)))<1e-12
        # Equivariant receiver: remaining spin representation is a gauge irrep times logical.
        equiv=max(np.max(abs(tensor(U,3)@D-D@np.kron(U.conj(),I)))for U in G)
        assert equiv<1e-12
        remaining=[i for i in range(4)if i!=lost]
        logical=[]
        for i,j in itertools.combinations(range(3),2):
            M=D.conj().T@swap(3,i,j)@D;A=M[:2,:2]
            assert np.max(abs(M-np.kron(I,A)))<1e-12
            assert np.max(abs(swap(3,i,j)@D-D@M))<1e-12
            logical.append(A)
        comm=max(np.linalg.norm(a@b-b@a,2)for a,b in itertools.combinations(logical,2))
        assert abs(comm-math.sqrt(3))<1e-12
        # every erased spin known, survivor encoding separates a mixed gauge and arbitrary logical state.
        rng=np.random.default_rng(120+lost)
        errors=[]
        for _ in range(12):
            psi=rng.normal(size=2)+1j*rng.normal(size=2);psi/=np.linalg.norm(psi)
            w=(Q@psi).reshape([2]*4);w=np.moveaxis(w,lost,0).reshape(2,8)
            rho=w.T@w.conj();corrected=D.conj().T@rho@D
            target=np.kron(I/2,np.outer(psi,psi.conj()))
            errors.append(float(np.max(abs(corrected-target))))
        assert max(errors)<1e-12
        rows.append(dict(lost=lost,equivariant_residual=float(equiv),clock_density_recovery_residual=max(errors),
                surviving_pair_commutator_norm=float(comm),surviving_positions=remaining))
    return rows

def main():
    T,R=edges('polar');D,S=edges('directed');G,q=octa_group();size=count_group(T,G)
    # two directed triangle holonomies are irrational-angle about distinct axes.
    cos=[float((np.trace(S[i,j])-1)/2)for i,j in S if i>0]
    assert np.max(abs(np.array(cos)+23/27))<1e-12
    comm=float(np.linalg.norm(S[1,2]@S[1,3]-S[1,3]@S[1,2]))
    assert comm>1e-2
    # Exact character sums, all powers through n=16; SU2 singlets Catalan.
    traces=[sp.Integer(2),sp.Integer(-2),sp.Integer(0),sp.Integer(1),sp.Integer(-1),sp.sqrt(2),-sp.sqrt(2)]
    mult=[1,1,18,8,8,6,6];counts=[]
    for n in range(17):
        a=sum(k*t**n for t,k in zip(traces,mult))/48;assert a.is_Integer
        su=math.comb(n,n//2)//(n//2+1)if n%2==0 else 0
        counts.append(dict(spins=n,binary_octahedral=int(a),continuous_SU2=su))
    assert counts[8]['binary_octahedral']==15 and counts[8]['continuous_SU2']==14
    # Exact symmetric-power Molien series and Schur-Weyl exchange-accessible blocks.
    z=sp.symbols('z');molien=sp.factor(sum(m/(1-t*z+z*z)for t,m in zip(traces,mult))/48)
    expected=(1+z**18)/((1-z**8)*(1-z**12))
    assert sp.simplify(molien-expected)==0
    char=[[sp.S.One,t]for t in traces]
    for row,t in zip(char,traces):
        for n in range(2,33):row.append(sp.expand(t*row[-1]-row[-2]))
    sym_count=[int(sum(m*row[n]for row,m in zip(char,mult))/48)for n in range(33)]
    assert sym_count[8]==1 and sym_count[24]==2
    exchange=[]
    for n in range(17):
        blocks=[]
        for k in range(n%2,n+1,2):
            f=sym_count[k]
            if f:
                j=(n-k)//2;m=math.comb(n,j)-(math.comb(n,j-1)if j>0 else 0)
                blocks.append(dict(twice_spin=k,invariant_spin_factor=f,exchange_multiplicity=m))
        assert sum(b['invariant_spin_factor']*b['exchange_multiplicity']for b in blocks)==counts[n]['binary_octahedral']
        exchange.append(dict(n=n,blocks=blocks))
    assert exchange[8]['blocks']==[{'twice_spin':0,'invariant_spin_factor':1,'exchange_multiplicity':14},{'twice_spin':8,'invariant_spin_factor':1,'exchange_multiplicity':1}]

    # symmetric invariant via actual group projector, normalized spin basis and polynomial.
    sym=[]
    for n in range(13):
        E=sum(sym_rep(U,n)for U in G)/48
        assert np.max(abs(E@E-E))<1e-10
        rank=int(round(np.trace(E).real))
        HP=parent(T,n,sym_rep);HD=parent(D,n,sym_rep)
        ep=np.linalg.eigvalsh(HP);ed=np.linalg.eigvalsh(HD)
        assert np.count_nonzero(ep<1e-8)==rank
        assert np.count_nonzero(ed<1e-8)==int(n==0)
        sym.append(dict(n=n,invariant_rank=rank,polar_min=0. if min(ep)<1e-9 else float(min(ep)),
              directed_min=0. if min(ed)<1e-9 else float(min(ed)),
              polar_gap=float(min(ep[ep>1e-8]))))
        if n==8:
            w=np.zeros(9,complex);w[[0,4,8]]=[1,14/math.sqrt(70),1];w/=np.linalg.norm(w)
            # polynomial Dicke-weighted vector normalized by sqrt binomial.
            residual=max(np.linalg.norm(sym_rep(U,8)@w-w)for U in G)
            assert residual<1e-10
            W=np.tile(w,5)/math.sqrt(5)
            energy=float(np.vdot(W,HD@W).real)
            extra=dict(polynomial='x^8+14*x^4*y^4+y^8',residual=float(residual),
                       directed_energy=energy,directed_ground=float(min(ed)))
    # Exact numerical ground multiplicity through n=6 and actual full n=8 projector check.
    full=[]
    for n in range(7):
        for name,E in [('polar',T),('directed',D)]:
            H=parent(E,n);e=np.linalg.eigvalsh(H);zero=int(np.count_nonzero(e<1e-8))
            expected=counts[n]['binary_octahedral'if name=='polar'else'continuous_SU2']
            assert zero==expected
            full.append(dict(n=n,kind=name,ground=zero,min=float(max(0,min(e))),gap=float(min(e[e>1e-8])),spectrum=summary(e)))
    Q,logic=logical()
    for E in [T,D]:
        H=parent(E,4);W=np.tile(Q,(5,1))/math.sqrt(5)
        assert np.max(abs(H@W))<1e-12
        for a,b in [(0,1),(1,2)]:
            O=np.kron(np.eye(5),swap(4,a,b));assert np.max(abs(H@O-O@H))<1e-12
    return dict(group_size=size,directed_triangle_cosines=cos,directed_triangle_noncommuting_residual=comm,
                exact_character_counts=counts,molien_series=str(molien),symmetric_invariant_counts=sym_count,exchange_invariant_blocks=exchange,symmetric_spin_histories=sym,symmetric_clock_discriminator=extra,
                full_histories=full,relational_clock=logic,known_spin_erasure=erasure(Q,G))
if __name__=='__main__':print(json.dumps(main(),indent=2))
