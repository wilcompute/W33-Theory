import numpy as np,itertools,json
import sympy as sp
from scipy.linalg import eigh,expm
from scipy.sparse import csr_matrix,eye,kron
def ck(x,t=1e-9):assert np.max(abs(x))<t,np.max(abs(x))
def err(x):return float(np.max(abs(x)))
Jz=np.diag([1.,0,-1]);Jp=np.array([[0,np.sqrt(2),0],[0,0,np.sqrt(2)],[0,0,0]])
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2j),Jz];I=np.eye(3)
def loc(n,i,A):
 x=np.array([[1.]])
 for j in range(n):x=np.kron(x,A if j==i else I)
 return x
def spin(n):
 S=[[loc(n,i,A) for A in J] for i in range(n)]
 T=[sum(S[i][a] for i in range(n)) for a in range(3)]
 C=sum(a@a for a in T)
 return S,T,C
def dot(S,i,j):return sum(S[i][a]@S[j][a] for a in range(3))
# Tetra metric shape matrices.
S,T,C=spin(4);E,P=eigh(C.real);P=P[:,abs(E)<1e-9]
A=[P.T@dot(S,0,j)@P for j in [1,2,3]]
# scalar-port frustration: a shared A on left, B on right; outer labels exactly diagonal
Aw,Bw=A[:2];vals=np.array([-2,-1,1]);wedge=[]
for a,b in itertools.product(vals,repeat=2):
    mat=(Aw-a*np.eye(3))@(Aw-a*np.eye(3))+(Bw-b*np.eye(3))@(Bw-b*np.eye(3))
    wedge.append(dict(a=int(a),b=int(b),min_energy=float(eigh(mat,eigvals_only=True)[0])))
mu=min(x['min_energy'] for x in wedge);assert mu>0
# exact rational wedge char polynomial in invariant pairing basis
AA=sp.Matrix([[-2,-1,-1],[0,0,1],[0,1,0]]);BB=sp.Matrix([[0,0,1],[-1,-2,-1],[1,0,0]])
x=sp.Symbol("x")
polys=[]
for a,b in itertools.product([-2,-1,1],repeat=2):
    H=(AA-a*sp.eye(3))**2+(BB-b*sp.eye(3))**2
    polys.append(str(sp.factor(H.charpoly(x).as_expr())))
    Gram=6*sp.eye(3)+3*sp.ones(3)
    Herm=Gram*(H-sp.Rational(2,5)*sp.eye(3))
    assert Herm==Herm.T
    assert all(Herm[:k,:k].det()>0 for k in [1,2,3])
# scalar network on alternating chain/cycle; native edge coeff 1/12
def pair_embed(A,B,n,i,j):
    O=np.array([[1.]])
    for k in range(n):O=np.kron(O,A if k==i else B if k==j else np.eye(3))
    return O
def edge_embed(M,n,i,j):
    I=np.eye(3)
    return (pair_embed(M@M,I,n,i,j)+pair_embed(I,M@M,n,i,j)-2*pair_embed(M,M,n,i,j))/12
nets=[]
for n in [4,6]:
    H=sum(edge_embed(A[i%2],n,i,(i+1)%n) for i in range(n))
    e=eigh(H,subset_by_index=(0,2),eigvals_only=True)
    assert e[0]>=n*mu/24-1e-9
    nets.append(dict(n=n,ground=float(e[0]),gap=float(e[1]-e[0]),lower_bound=n*mu/24))
# six spin-one two-port cell: each triple total j=1 with multiplicity3.
S3,T3,C3=spin(3);Jtotz=T3[2];minus=T3[0]-1j*T3[1]
idx=np.flatnonzero(abs(np.diag(Jtotz)-1)<1e-9)
e,U=eigh(C3[np.ix_(idx,idx)].real);B=U[:,abs(e-2)<1e-8];assert B.shape[1]==3
W=np.zeros((27,3),complex);W[idx]=B
lev={1:W,0:minus@W/np.sqrt(2)};lev[-1]=minus@lev[0]/np.sqrt(2)
Q=np.column_stack([sum((-1)**(1-m)*np.kron(lev[m][:,a],lev[-m][:,b]) for m in [-1,0,1])/np.sqrt(3) for a,b in itertools.product(range(3),repeat=2)])
ck(Q.conj().T@Q-np.eye(9))
# physical parent global singlet plus squared triad Casimir selectors. Compute full spectrum
# using total j coupling selection exactly (no diagonalization needed); verify 729D matrix on code.
S6,T6,C6=spin(6);CL=np.kron(C3,np.eye(27));CR=np.kron(np.eye(27),C3)
H6=C6+.25*((CL-2*np.eye(729))@(CL-2*np.eye(729))+(CR-2*np.eye(729))@(CR-2*np.eye(729)))
ck(H6@Q)
# derive all energies and multiplicities by three-spin decomposition j=0,1,2,3 mult 1,3,2,1
spectrum=[]
for j,k in itertools.product(range(4),repeat=2):
 for l in range(abs(j-k),j+k+1):
    E=l*(l+1)+.25*((j*(j+1)-2)**2+(k*(k+1)-2)**2)
    spectrum += [E]*([1,3,2,1][j]*[1,3,2,1][k]*(2*l+1))
assert len(spectrum)==729 and np.sum(np.array(spectrum)==0)==9
gap=min(x for x in spectrum if x>0)
# port operators and volume (triple metrics equivalent to four-face metric if fourth effective leg)
O=[dot(S3,i,j) for i,j in [(0,1),(0,2),(1,2)]]
M=[W.conj().T@a@W for a in O]
ck(sum(M)+2*np.eye(3))
Y=1j*(M[0]@M[2]-M[2]@M[0])/np.sqrt(3)
ck(eigh(Y,eigvals_only=True)-[-1,0,1])
for O0,m in zip(O,M):
    ck(Q.conj().T@(np.kron(O0,np.eye(27))@Q)-np.kron(m,np.eye(3)))
    ck(Q.conj().T@(np.kron(np.eye(27),O0)@Q)-np.kron(np.eye(3),m))
# exact one known spin erasure for two independent port qutrits
rmax=0
for i,a,b in itertools.product(range(6),range(3),range(3)):
    E=np.zeros((3,3));E[a,b]=1
    q=Q.conj().T@(loc(6,i,E)@Q)-(np.eye(9)/3 if a==b else 0)
    ck(q);rmax=max(rmax,err(q))
# actual native intra-cell spin exchange between one constituent of each port, preserves global singlet but
# may change triad j. Wigner-Eckart projected vector = T_total^a ⊗ L_i on multiplicity.
# derive L_i using m=1 z, exact projected contact −2 L_i⊗L_j.
L=[W.conj().T@S3[i][2]@W for i in range(3)]
ck(sum(L)-np.eye(3))
contacts=[];leakmat=[]
for i,j in itertools.product(range(3),repeat=2):
    V=dot(S6,i,j+3);v=Q.conj().T@(V@Q)
    ck(v+2*np.kron(L[i],L[j]))
    leak=(np.eye(729)-Q@Q.conj().T)@(V@Q)
    contacts.append(float(np.linalg.norm(leak,2)));leakmat.append(leak.ravel())
# classify exact cross-Heisenberg no-leak contacts. Five-dimensional additive weight space.
Leak=np.column_stack(leakmat)
sv=np.linalg.svd(Leak,compute_uv=False)
assert np.sum(sv>1e-9)==4
for i in range(3):
    w=np.zeros((3,3));w[i,:]=1;ck(Leak@w.ravel())
    w=np.zeros((3,3));w[:,i]=1;ck(Leak@w.ravel())
# exact leakage Gram in 15-dimensional invariant Cartesian pairing basis.
def matchings(sites):
    if not sites:yield ();return
    i=sites[0]
    for j in sites[1:]:
      for t in matchings(tuple(k for k in sites if k not in (i,j))):
        yield tuple(sorted(((i,j),)+t))
pairings=list(matchings(tuple(range(6))));assert len(pairings)==15
idx={p:i for i,p in enumerate(pairings)}
def pairdot(i,j):
    V=sp.zeros(15)
    for k,p in enumerate(pairings):
        q={a:b for ab in p for a,b in [ab,ab[::-1]]}
        if q[i]==j:V[k,k]=-2;continue
        trans=lambda a:j if a==i else i if a==j else a
        ps=tuple(sorted(tuple(sorted((trans(a),trans(b)))) for a,b in p))
        pc=tuple(sorted(tuple(sorted(z)) for z in [(i,j),(q[i],q[j])]+[ab for ab in p if i not in ab and j not in ab]))
        V[idx[ps],k]+=1;V[idx[pc],k]-=1
    return V
CLx=6*sp.eye(15)+2*sum((pairdot(i,j) for i,j in itertools.combinations(range(3),2)),sp.zeros(15))
Px=CLx*(CLx-6*sp.eye(15))*(CLx-12*sp.eye(15))/80
assert Px*Px==Px and sp.trace(Px)==9
ops=[pairdot(i,j+3) for i,j in itertools.product(range(3),repeat=2)]
Gx=sp.Matrix(9,9,lambda i,j:sp.trace(Px*ops[i]*(sp.eye(15)-Px)*ops[j]*Px))
Std=sp.eye(3)-sp.ones(3)/3
assert Gx==sp.Rational(207,20)*sp.kronecker_product(Std,Std)
# full six-spin native low-band contact, compare to projected coupling without pretending exact.
V=dot(S6,0,4);Kp=Q.conj().T@(V@Q)
physical=[]
for g in [.005,.025,.05,.1]:
    ee,UU=eigh(H6+g*V,subset_by_index=(0,9))
    YY=UU[:,:9];B=Q.conj().T@YY;u,s,v=np.linalg.svd(B);rot=u@v
    Kd=rot@np.diag(ee[:9])@rot.conj().T
    physical.append(dict(g=g,bandgap=float(ee[9]-ee[8]),min_bare_overlap=float(min(s)**2),effective_error_over_g2=err(Kd-g*Kp)/g**2))
# explicit L_i relation: L_i=(2I+∑ incident pair metric)/2 = −opposite pair scalar/2
for i in range(3):
    opp=[k for k in range(3) if k!=i];B0=W.conj().T@dot(S3,*opp)@W
    ck(L[i]+B0/2)
# derive actual intercell port matching from positive physical cross-Heisenberg exchanges.
# One spin operator acting on triple j=1 goes to triple j'=0,1,2 with full cell closure jtot=1;
# excitation costs 2+(j'(j'+1)−2)^2/4 = 3,2,6.
ee,U3=eigh(C3.real);projectors=[U3[:,abs(ee-j*(j+1))<1e-9]@U3[:,abs(ee-j*(j+1))<1e-9].T for j in range(3)]
dd=[3,2,6];Mc={}
for i,k,r in itertools.product(range(3),range(3),range(3)):
    M0=sum(lev[m].conj().T@S3[i][a]@projectors[r]@S3[k][a]@lev[m] for m in [-1,0,1] for a in range(3))/3
    ck(M0.imag)
    Mc[i,k,r]=M0.real
# verify on actual physical six-spin vector matrix with intermediate selector j' and Jz (one component)
for i,k,r in itertools.product(range(3),range(3),range(3)):
    op=np.kron(projectors[r],np.eye(27))
    B=S6[i][2]@Q;D=S6[k][2]@Q
    ck(B.conj().T@op@D-np.kron(Mc[i,k,r]/3,np.eye(3)))
# pair contacts between corresponding three *physical legs* of facing ports, leading virtual K.
Kcontact=np.zeros((9,9));selfterm=np.zeros((3,3))
for i,k,r,s in itertools.product(range(3),range(3),range(3),range(3)):
    A0,B0=Mc[i,k,r],Mc[i,k,s]
    den=dd[r]+dd[s]
    Kcontact-=np.kron(A0,B0)/(3*den)
    selfterm+=A0.T@B0/(6*den)
Kport=Kcontact+np.kron(selfterm,np.eye(3))+np.kron(np.eye(3),selfterm.T)
ck(Kport-Kport.T)
phi=np.eye(3).ravel()/np.sqrt(3);ck(Kport@phi)
port_e=eigh(Kport,eigvals_only=True)
assert port_e[1]>1e-8 and port_e[0]>-1e-8
# local selfterm is a physical 3-leg SU2 invariant polynomial of spin vectors and triad Casimir.
# test independent native mismatch exact zero and unique ground; use this actual contact-derived K for chain below.
# multiport chain: independent bond matching on disjoint ports has exact Bell ground and no monogamy conflict.
# use geometric mismatch operator on port pair, prior eigen gap1/3.
K=sum((np.kron(a,np.eye(3))-np.kron(np.eye(3),a))@ (np.kron(a,np.eye(3))-np.kron(np.eye(3),a)) for a in M)/6
e=eigh(K,eigvals_only=True);ck(e[:3]-[0,1/3,1/3]);K=Kport
# Three-cell open chain, six logical ports: bonds (R0,L1),(R1,L2); free endpoint ports.
# Native intra-cell cross exchanges on middle cell transmit to both adjacent bonds through syndrome.
# Exact logical exchange contact using L matrices can generate nonzero operator spreading.
# Test quantum channel: two Bell bonds plus end data, central port partial operation; energy mismatch.
# 4 active ports only: two independent glued bonds 0-1 and 2-3; central ports 1,2 distinct.
Phi=np.eye(3).ravel()/np.sqrt(3)
psi=np.kron(Phi,Phi)
Hmatch=np.kron(K,np.eye(9))+np.kron(np.eye(9),K)
ck(Hmatch@psi)
V=-2*pair_embed(L[0],L[1],4,1,2)
# projected contact on genuine two-port cell; supplied weak norm regime
g=.05
H=Hmatch+g*V
e,U=eigh(H);vv=U[:,0]
# exact propagation of local endpoint perturbation under bond + central port contact, via commutator norm.
O0=pair_embed(Y,np.eye(3),4,0,1);O3=pair_embed(np.eye(3),Y,4,2,3)
K0=Hmatch
evo=[]
for t in [0,.5,1,2,4]:
    U=expm(1j*t*H);Z=U@O0@U.conj().T
    comm=np.linalg.norm(Z@O3-O3@Z,'fro')/9
    evo.append(dict(time=t,endpoint_commutator=float(comm)))
assert evo[-1]['endpoint_commutator']>1e-5
# first nonzero nested commutator order expected graph distance3.
O=O0;orders=[]
for k in range(1,5):
    O=H@O-O@H
    orders.append(float(np.linalg.norm(O@O3-O3@O,'fro')/9))
assert max(orders[:2])<1e-10 and orders[2]>1e-7
print(json.dumps(dict(wedge_gap_unscaled=mu,wedge_rows=wedge,wedge_exact_polynomials=polys,alternating_network=nets,two_port_physical_dimension=729,two_port_code_dimension=9,two_port_parent_gap=gap,single_site_error_cases=54,erasure_compression=max(rmax,0),port_metric_spectrum=eigh(M[0],eigvals_only=True).tolist(),port_volume_spectrum=eigh(Y,eigvals_only=True).tolist(),cross_contact_leak_max=max(contacts),cross_contact_leak_rank=int(np.sum(sv>1e-9)),exact_cross_leak_gram="207/20*(I-J/3)⊗(I-J/3)",cross_contact_leak_singular_values=sv.tolist(),physical_middle_port_contact=physical,physical_intercell_port_virtual_costs=dd,physical_intercell_port_glue_spectrum=port_e.tolist(),physical_intercell_port_selfterm=selfterm.tolist(),two_independent_bond_spectrum_gap=float(eigh(Hmatch,eigvals_only=True)[1]),middle_port_coupled_ground_overlap=float(abs(np.vdot(psi,vv))**2),middle_port_coupled_gap=float(e[1]-e[0]),propagation=evo,nested_commutator_orders=orders),indent=2))
