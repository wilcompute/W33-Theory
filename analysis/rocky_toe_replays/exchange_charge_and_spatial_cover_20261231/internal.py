import numpy as np,itertools,json,math
import sympy as sp
from scipy.linalg import eigh,expm
def ck(x,t=1e-9):assert np.max(abs(x))<t,np.max(abs(x))
def err(x):return float(np.max(abs(x)))
pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
I2=np.eye(2)
def loc(n,i,A):
    x=np.array([[1.]])
    for j in range(n):x=np.kron(x,A if i==j else I2)
    return x
def swap(n,i,j):
    ix=np.arange(2**n).reshape([2]*n).swapaxes(i,j).ravel()
    return np.eye(2**n)[ix,:]
def code(n,Jtarget,Bselector=None):
    S=[[loc(n,i,m)/2 for m in pauli] for i in range(n)]
    T=[sum(x[a] for x in S) for a in range(3)]
    C=sum(x@x for x in T)
    z=np.diag(T[2]).real;idx=np.flatnonzero(abs(z-Jtarget)<1e-9)
    e,U=eigh(C[np.ix_(idx,idx)].real);P=np.zeros((2**n,sum(abs(e-Jtarget*(Jtarget+1))<1e-8)))
    P[idx]=U[:,abs(e-Jtarget*(Jtarget+1))<1e-8]
    if Bselector is not None:
      # second tetra: pair 45 singlet, pair 67 triplet; choose B multiplicity
      b0=(np.eye(2**n)+swap(n,4,5))/2;b1=(np.eye(2**n)-swap(n,6,7))/2
      e,U=eigh(P.T@(b0+b1)@P);P=P@U[:,abs(e)<1e-8]
    C_A=sum(sum(S[i][a] for i in range(4))@sum(S[i][a] for i in range(4)) for a in range(3))
    e,U=eigh(P.T@C_A@P);W=P@U[:,abs(e-2)<1e-8];V=P@U[:,abs(e)<1e-8]
    assert W.shape[1]==3 and V.shape[1]==2
    up=np.column_stack([W,V]);lev=[up]
    minus=T[0]-1j*T[1]
    m=Jtarget
    while m>-Jtarget:
      lev.append(minus@lev[-1]/np.sqrt((Jtarget+m)*(Jtarget-m+1)));m-=1
    E=np.column_stack(lev);ck(E.conj().T@E-np.eye(E.shape[1]))
    # physical full parents
    if n==5:
      H=C-.75*np.eye(32)
    else:
      H=(C-2*np.eye(256))@(C-2*np.eye(256))+b0+b1+C_A@(C_A-2*np.eye(256))/24
    vals=eigh(H.real,eigvals_only=True);assert sum(abs(vals)<1e-8)==E.shape[1]
    ck(H@E)
    return S,T,C_A,E,float(min(x for x in vals if x>1e-8))
# Five physical spins encode spatial spin1/2 × internal 5; 8 spin doubled tetrahedral comparator spin1 × internal5.
S,T,CA,W,gap=code(5,.5);S8,T8,CA8,W8,gap8=code(8,1,True)
for i in range(3):
    ck(W.conj().T@T[i]@W-np.kron(pauli[i]/2,np.eye(5)))
# exact action of all A swaps and physical external rotations
H=[]
for i,j in itertools.combinations(range(5),2):
    P=swap(5,i,j);A=W[:,:5].conj().T@P@W[:,:5]
    ck(P@W-W@np.kron(np.eye(2),A))
    if j<4:H.append(A)
# Lie dimension with real Gram bracket
def lie(gens):
    B=[];i=0
    def add(x):
      for b in B:x=x-np.vdot(b,x).real*b
      for b in B:x=x-np.vdot(b,x).real*b
      n=np.linalg.norm(x)
      if n>1e-9:B.append(x/n)
    for h in gens:add(1j*h)
    while i<len(B):
      for j in range(i):add(B[i]@B[j]-B[j]@B[i])
      i+=1
    return len(B)
Hc=[h-np.trace(h)*np.eye(5)/5 for h in H]
assert lie(Hc)==12
cross=W[:,:5].conj().T@swap(5,0,4)@W[:,:5]
assert lie(Hc+[cross-np.trace(cross)*np.eye(5)/5])==24
Y=np.diag([-2]*3+[3]*2);ck(3*np.eye(5)-2.5*sum(H)-Y)
ck(W.conj().T@(3*np.eye(32)-2.5*CA)@W-np.kron(np.eye(2),Y))
# exact rational Lie verification in 5-spin highest weight kernel (integer incidence)
pairs=list(itertools.combinations(range(5),2));raiseM=sp.Matrix([[int(i in p) for p in pairs] for i in range(5)])
K=sp.Matrix.hstack(*raiseM.nullspace());assert K.cols==5
left=(K.T*K).inv()*K.T
def perm(p,a,b):return tuple(sorted(b if i==a else a if i==b else i for i in p))
R=[]
for a,b in itertools.combinations(range(5),2):
    p=sp.zeros(10)
    for j,t in enumerate(pairs):p[pairs.index(perm(t,a,b)),j]=1
    r=left*p*K;assert K*r==p*K;R.append((a,b,r))
# use mod prime bracket rank with degree flag (real antisymmetric vs imaginary symmetric)
def modmat(A,p):return np.array([[int(sp.numer(x))*pow(int(sp.denom(x)),-1,p)%p for x in row] for row in A.tolist()],dtype=np.int64)
def modlie(gens,p=1009):
    basis={};items=[]
    def add(A,grade):
        A=A%p;f=np.zeros(50,dtype=np.int64);f[25*grade:25*(grade+1)]=A.ravel()
        for k,v in sorted(basis.items()):
            f=(f-f[k]*v)%p
        idx=np.flatnonzero(f)
        if len(idx):
            k=idx[0];f=f*pow(int(f[k]),-1,p)%p;basis[k]=f
            items.append((f[25*grade:25*(grade+1)].reshape(5,5),grade))
    for A in gens:add(A,1)
    i=0
    while i<len(items):
        A,ga=items[i]
        for B,gb in items[:i]:add((A@B-B@A)*(-1 if ga==gb==1 else 1),ga^gb)
        i+=1
    return len(items)
exact=[modmat(r-sp.trace(r)*sp.eye(5)/5,1009) for a,b,r in R if b<4]
r_cross=[r for a,b,r in R if (a,b)==(0,4)][0]
assert modlie(exact)==12;assert modlie(exact+[modmat(r_cross-sp.trace(r_cross)*sp.eye(5)/5,1009)])==24
# physical 600-cell binary icosahedral rotations generated from exact vertex coordinates
phi=(1+np.sqrt(5))/2;verts=[]
for i in range(4):
 for s in [-1,1]:
    q=np.zeros(4);q[i]=s;verts.append(q)
for s in itertools.product([-1,1],repeat=4):verts.append(np.array(s)/2)
base=np.array([0,1,phi,1/phi])/2
for p in itertools.permutations(range(4)):
 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
 for s in itertools.product([-1,1],repeat=3):
    q=base.copy();q[1:]*=s;verts.append(q[list(p)])
assert len(verts)==120
def qu(q):return q[0]*I2-1j*sum(q[i+1]*pauli[i] for i in range(3))
def tensor(A,n):
    R=np.array([[1.]])
    for _ in range(n):R=np.kron(R,A)
    return R
vmax=0
for q in verts:
    u=qu(q);v=err(tensor(u,5)@W-W@np.kron(u,np.eye(5)));vmax=max(vmax,v);ck(tensor(u,5)@W-W@np.kron(u,np.eye(5)))
# full group closure via quaternion product rounded keys
key=lambda q:tuple(np.round(q,8)+0.)
Qset=set(map(key,verts))
for a,b in itertools.product(verts,repeat=2):
    p=np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
    assert key(p) in Qset
# doubled tetrahedron spin1 compare internal swaps commute spatial actions and parent
for a in range(3):
    # standard spin1 raising order m=1,0,-1
    Jp=np.sqrt(2)*np.diag(np.ones(2),1);J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2j),np.diag([1.,0,-1])]
    ck(W8.conj().T@T8[a]@W8-np.kron(J[a],np.eye(5)))
for i,j in itertools.combinations(range(4),2):
    P=swap(8,i,j);R=W8[:,:5].conj().T@P@W8[:,:5]
    ck(P@W8-W8@np.kron(np.eye(3),R))
# local physical spatial fields are coupled to internal rep, uniform fields cancel internal dependence
Ms=[]
for i in range(5):
    m=2*W[:,:5].conj().T@S[i][2]@W[:,:5]
    for a in range(3):ck(W.conj().T@S[i][a]@W-np.kron(pauli[a]/2,m))
    Ms.append(m)
ck(sum(Ms)-np.eye(5))
# B lone spin acts as +1 on A j=0, -1/3 on A j=1 (Landé recoupling), preserving internal sectors.
ck(Ms[4]-np.diag([-1/3]*3+[1]*2))
# Physical local field drives a calculable syndrome and internal energy split, unlike uniform rotation.
Hparent=sum(x@x for x in T)-.75*np.eye(32)
F=S[4][2];P10=W@W.conj().T
leak= W.conj().T@F@(np.eye(32)-P10)@F@W
ck(leak-np.kron(np.eye(2),np.diag([2/9]*3+[0]*2)))
ck(Hparent@(np.eye(32)-P10)@F@W-3*(np.eye(32)-P10)@F@W)
R2=-leak/3
ck(R2+np.kron(np.eye(2),np.diag([2/27]*3+[0]*2)))
field=[]
for h in [.005,.01,.05,.1]:
    e,V=eigh(Hparent+h*F)
    Q=V[:,:10];A=W.conj().T@Q;u,s,v=np.linalg.svd(A);R=u@v
    eff=R@np.diag(e[:10])@R.conj().T
    pred=h*np.kron(pauli[2]/2,Ms[4])+h*h*R2
    field.append(dict(h=h,min_overlap=float(min(s)**2),band_gap=float(e[10]-e[9]),error_over_h2=err(eff-pred)/h**2))
# energy centralizer and adjoint splitting: commutator penalty of physical internal Y
# 12 cross directions vs 12 unbroken centered generators; mass-like ratio 25 is convention-dependent.
ad=np.diag([Y[i,i]-Y[j,j] for i,j in itertools.product(range(5),repeat=2)])
ck(np.sort(np.diag(ad@ad))-np.array([0]*13+[25]*12))
# physical mixed spin/gauge generator from local fields plus SU5 exchange: exact Lie full su10?
H10=[np.kron(np.eye(2),h-np.trace(h)*np.eye(5)/5) for h in H+[cross]]
H10 += [np.kron(a/2,np.eye(5)) for a in pauli]
dim_sep=lie(H10);assert dim_sep==27
dim_mixed=lie(H10+[np.kron(pauli[2]/2,Ms[4])]);assert dim_mixed==99
# screened spin reference: 6 spins in total singlet, encode internal 5 and exact one-site erasure.
B0=(np.kron(W[:,:5],np.array([[0.],[1.]]))-np.kron(W[:,5:],np.array([[1.],[0.]])))/np.sqrt(2)
ck(B0.conj().T@B0-np.eye(5))
for a in range(3):ck(sum(loc(6,i,pauli[a]/2) for i in range(6))@B0)
maxer=0
for i,a in itertools.product(range(6),range(3)):
    p=B0.conj().T@loc(6,i,pauli[a])@B0;maxer=max(maxer,err(p));ck(p)
for i,j in itertools.combinations(range(5),2):
    A=W[:,:5].conj().T@swap(5,i,j)@W[:,:5];ck(swap(6,i,j)@B0-B0@A)
# quantify erased-site obstruction if one demands protect nontrivial spatial spin; local matrices nontrivial
print(json.dumps(dict(five_spin_band_rank=10,five_spin_parent_gap=gap,doubled_tetra_band_rank=15,doubled_tetra_parent_gap=gap8,internal_lie_su3_su2_u1=12,internal_lie_cross=24,exact_modular_rank=[12,24],external_icosian_elements=len(verts),external_group_closure_checks=14400,rotation_residual=vmax,local_field_spectra=[eigh(m,eigvals_only=True).tolist() for m in Ms],local_internal_charge_commutator_norms=[float(np.linalg.norm(m@Y-Y@m,2)) for m in Ms],physical_local_field_syndrome_eigenvalues=eigh(leak,eigvals_only=True).tolist(),physical_local_field_second_order=field,internal_adjoint_breaking_squared=[0]*12+[25]*12,separated_external_internal_lie_dim=dim_sep,mixed_local_field_lie_dim=dim_mixed,screened_six_spin_code_rank=5,screened_single_site_pauli_checks=18,screened_erasure_residual=maxer),indent=2))
