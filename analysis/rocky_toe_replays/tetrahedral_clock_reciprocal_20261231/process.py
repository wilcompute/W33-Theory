import numpy as np,json
from scipy.linalg import polar
from itertools import product
rng=np.random.default_rng(1337);d=3;I=np.eye(d);I4=np.eye(4);e=np.eye(4)[:,3];P0=I4-np.outer(e,e)
J=np.eye(4)[:,:3];w=np.exp(2j*np.pi/3);phi=I.ravel()/np.sqrt(d)
def direct(u,v):
    Q=np.outer(u,u.conj());R=np.outer(v,v.conj());P=I4-Q;S=I4-R
    T,_=polar(S@P+R@Q)
    assert np.max(abs(T@P@T.conj().T-S))<1e-12
    return T
def loop(v):
    v=J@v;seq=[e,(e+v)/np.sqrt(2),(e+1j*v)/np.sqrt(2),e]
    T=I4.astype(complex)
    for u,z in zip(seq,seq[1:]):T=direct(u,z)@T
    assert np.max(abs(T@P0@T.conj().T-P0))<1e-12
    return T@T
A4=loop(np.eye(3)[0]);v=np.array([1,1,0])/np.sqrt(2);B4=loop(v)
A=J.conj().T@A4@J;B=J.conj().T@B4@J
z=A[0,0];assert abs(abs(z)-1)<1e-12 and abs(z.real)<1e-12
assert np.max(abs(A-(I+(z-1)*np.diag([1,0,0]))))<1e-12
assert np.max(abs(B-(I+(z-1)*np.outer(v,v))))<1e-12
H0=A@B;H1=B@A;C=H0.conj().T@H1
assert np.max(abs(np.sort(np.linalg.eigvalsh((C+C.conj().T)/2))-[.5,.5,1]))<1e-12
# Actual Stinespring: 3 visible × 4 retained. CP dephasing independent of polar path.
V=np.zeros((12,3),complex)
for j in range(3):V[j*4+j,j]=1
assert np.max(abs(V.conj().T@V-I))<1e-12
VV=[np.kron(I,H)@V for H in (A4@B4,B4@A4,I4)]
def trm(z):
    r=z.reshape(3,4,3,4);return np.trace(r,axis1=1,axis2=3)
res=0
for _ in range(64):
    q=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));r=q@q.conj().T;r/=np.trace(r)
    for W in VV:res=max(res,float(np.max(abs(trm(W@r@W.conj().T)-np.diag(np.diag(r))))))
assert res<1e-12
F=w**np.outer(np.arange(3),np.arange(3))/np.sqrt(3);Z=np.diag(w**np.arange(3))
# Claimed Fourier measurement on released S then recovery from known outcome.
# Kraus on M at final memory dark frame equals H Z^-k/sqrt(3).
K=[]
for W,H in zip(VV,[H0,H1,I]):
    ks=[]
    for k in range(3):
        Y=np.kron(F[:,k].conj()[None,:],I4)@W
        y=J.conj().T@Y
        pre=J.conj().T@(np.kron(F[:,k].conj()[None,:],I4)@V)
        assert np.max(abs(H@np.linalg.matrix_power(Z,k)@pre-H/np.sqrt(3)))<1e-12
        assert np.max(abs(y-H@np.linalg.matrix_power(Z,-k)/np.sqrt(3)))<1e-12
        ks.append(y)
    K.append(ks)
# Want preserve H after correction; apply HZ^kH† if erasure delayed until loop end.
# Easier physical protocol measures/corrects prior to loop; same composed Kraus.
# group outcome partition and correct one representative.
resources=[]
for m,groups in [(1,[[0,1,2]]),(2,[[0,1],[2]]),(3,[[0],[1],[2]])]:
    for H,ks in zip((H0,H1,I),K):
        corr=[]
        for group in groups:
            u=H@np.linalg.matrix_power(Z,group[0])@H.conj().T
            for k in group:corr.append(H.conj().T@u@ks[k])
        fe=sum(abs(np.trace(t))**2 for t in corr)/9
        assert abs(fe-m/3)<1e-12
    resources.append({'outcomes':m,'optimal_deterministic_recovery_fidelity':float(fe)})
# Quantitative bound for arbitrary POVM and arbitrary TP correction (sample).
# conditional Choi matrix on R and M in correlated basis
MC=np.zeros((9,3));MC[::4,:]=I
randomchecks=0;maxratio=0.
for m in (1,2,3,5):
 for _ in range(30):
    Es=[]
    for j in range(m):
        X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));Es.append(X@X.conj().T)
    ev,vec=np.linalg.eigh(sum(Es));W=(vec/(ev**.5))@vec.conj().T
    Es=[W@x@W for x in Es]
    for E in Es:
        Jc=MC@E.T@MC.T/3
        assert min(np.linalg.eigvalsh(MC@MC.T/3-Jc))>-1e-12
        X=rng.normal(size=(6,3))+1j*rng.normal(size=(6,3));Vv,_=np.linalg.qr(X)
        ks=Vv.reshape(2,3,3)
        out=sum(np.kron(I,k)@Jc@np.kron(I,k).conj().T for k in ks)
        v=float(np.vdot(phi,out@phi).real);assert v<=1/3+1e-12
        maxratio=max(maxratio,v);randomchecks+=1
# operational discrimination: output-only identical. Memory no classical outcome
# = H∘dephasing; basis component max trace distance.
def td(a,b):return np.sum(abs(np.linalg.eigvalsh(a-b)))/2
basisD=[]
for j in range(3):
    x=H0[:,j];y=H1[:,j];basisD.append(float(td(np.outer(x,x.conj()),np.outer(y,y.conj()))))
assert abs(max(basisD)-1/np.sqrt(2))<1e-12
# optimized coherent pure state across eigenvectors with opposite ±pi/3
ev,Vv=np.linalg.eig(C);ids=np.argsort(ev.imag);x=(Vv[:,ids[0]]+Vv[:,ids[-1]])/np.sqrt(2);x/=np.linalg.norm(x)
D=td(np.outer(H0@x,(H0@x).conj()),np.outer(H1@x,(H1@x).conj()))
assert abs(D-np.sqrt(3)/2)<1e-12
overlap=abs(np.trace(C))**2/9;assert abs(overlap-4/9)<1e-12
# W33 context sufficient tomography on corrected channel: measure all 40 Pauli lines
# one native Weyl representative per projective vector (F3^4), powers cover80.
X=np.roll(I,1,axis=0);paul=[]
for a,b,c,d in product(range(3),repeat=4):
 if not any((a,b,c,d)):continue
 u=np.kron(np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b),np.linalg.matrix_power(X,c)@np.linalg.matrix_power(Z,d))
 paul.append(u.ravel())
assert np.max(abs(np.array(paul)@np.array(paul).conj().T-9*np.eye(80)))<1e-12
# Native W33: forty maximal isotropic planes in F3^4.
vs=[np.array(q) for q in product(range(3),repeat=4) if any(q)]
points={min(tuple(v),tuple(2*v%3)) for v in vs};lines=set()
for a,b in product(points,repeat=2):
    if a==b:continue
    a,b=np.array(a),np.array(b)
    if (a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2])%3:continue
    line=frozenset(min(tuple(v),tuple(2*v%3)) for v in (a,b,(a+b)%3,(a+2*b)%3))
    lines.add(line)
assert len(points)==40 and len(lines)==40 and all(len(x)==4 for x in lines)
print(json.dumps({'loop_phase':[float(z.real),float(z.imag)],'commutator_eigenvalues':[[float(q.real),float(q.imag)] for q in np.linalg.eigvals(C)],'visible_channel_residual':res,'record_resources':resources,'random_povm_recovery_bound_checks':randomchecks,'largest_branch_fidelity':maxratio,
'order_discrimination':{'visible_only':.5,'retained_memory_no_classical':(1+max(basisD))/2,'all_records_optimal':float((1+D)/2),'Bell_overlap':float(overlap),'Bell_input_Helstrom':float((1+np.sqrt(1-overlap))/2)},'W33_nonidentity_Pauli_count':80,'W33_maximal_context_count':40},indent=2))
