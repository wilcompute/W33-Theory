import numpy as np,itertools,json
from scipy.linalg import eigh,expm
from scipy.sparse import csr_matrix,kron
def ck(x,t=1e-9):assert np.max(abs(x))<t,np.max(abs(x))
def err(x):return float(np.max(abs(x)))
Jz=np.diag([1.,0,-1]);Jp=np.array([[0,np.sqrt(2),0],[0,0,np.sqrt(2)]]+[ [0,0,0] ])
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2j),Jz];I=np.eye(3)
def loc(i,A):
 x=np.array([[1.]])
 for j in range(4):x=np.kron(x,A if j==i else I)
 return x
S=[[loc(i,A) for A in J] for i in range(4)]
tot=[sum(S[i][a] for i in range(4)) for a in range(3)]
C=sum(x@x for x in tot);Z=tot[2];minus=tot[0]-1j*tot[1]
e,U=eigh(C.real);P=U[:,abs(e)<1e-9];assert P.shape[1]==3
def dot(i,j):return sum(S[i][a]@S[j][a] for a in range(3))
A=[P.T@dot(i,j)@P for i,j in [(0,1),(0,2),(0,3)]]
ck(sum(A)+2*np.eye(3))
Yphys=1j*(dot(0,1)@dot(1,2)-dot(1,2)@dot(0,1))/np.sqrt(3)
Y=P.T@Yphys@P
ey,Uv=eigh(Y);ck(ey-[-1,0,1])
M={(i,j):P.T@dot(i,j)@P for i,j in itertools.product(range(4),repeat=2)}
# 4*4*3*3 covariance checks; all scalar singlet contractions.
for i,j,a,b in itertools.product(range(4),range(4),range(3),range(3)):
    ck(P.T@S[i][a]@S[j][b]@P-(M[i,j]/3 if a==b else 0))
# actual global singlet basis of eight spin-one sites via block angular momentum reps
basis=[];multiplicities=[]
for j in range(5):
    idx=np.flatnonzero(abs(np.diag(Z)-j)<1e-9)
    e,V=eigh(C[np.ix_(idx,idx)].real)
    h=V[:,abs(e-j*(j+1))<1e-9]
    W=np.zeros((81,h.shape[1]),complex);W[idx,:]=h
    multip=h.shape[1];multiplicities.append(multip)
    levels={j:W}
    for m in range(j,j*-1,-1):levels[m-1]=minus@levels[m]/np.sqrt((j+m)*(j-m+1))
    for a,b in itertools.product(range(multip),repeat=2):
        vec=sum((-1)**(j-m)*np.kron(levels[m][:,a],levels[-m][:,b]) for m in range(-j,j+1))/np.sqrt(2*j+1)
        basis.append(vec)
R=np.column_stack(basis);assert R.shape[1]==91
ck(R.conj().T@R-np.eye(91))
# Replace first nine basis vectors by matching bare physical code basis P⊗P.
R[:,:9]=np.kron(P,P)
ck(R.conj().T@R-np.eye(91))
H0=np.diag([2*j*(j+1) for j,m in enumerate(multiplicities) for _ in range(m*m)])
# actual physical cross spin contacts, only full global spin singlet reduction not assumed effective
def cross(w):
    V=np.zeros((91,91),complex)
    for i,j in zip(*np.nonzero(w)):
      for a in range(3):
        X=kron(csr_matrix(S[i][a]),csr_matrix(S[j][a]),format='csr')
        V+=w[i,j]*(R.conj().T@(X@R))
    return V
def predicted(w):
    return -sum(w[i,j]*w[k,l]*np.kron(M[i,k],M[j,l]) for i,j,k,l in itertools.product(range(4),repeat=4))/12
w=np.eye(4);V=cross(w)
ck(V[:9,:9]);ck(H0@V[:,:9]-4*V[:,:9])
K=-(V[:9,9:]@V[9:,:9])/4
ck(K-predicted(w))
ck(K+4*np.eye(9)/3+sum(np.kron(a,a) for a in A)/3)
# Complete square: add same local biquadratic self-energy per tetrahedron.
# These are microscopic two-leg interactions (J_i dot J_j)^2, not logical projectors.
selfphys=sum(dot(0,j)@dot(0,j) for j in [1,2,3])/6
Self=R.conj().T@((kron(csr_matrix(selfphys),csr_matrix(np.eye(81)))+kron(csr_matrix(np.eye(81)),csr_matrix(selfphys)))@R)
Kl=K+Self[:9,:9]+4*np.eye(9)/3
Dops=[np.kron(a,np.eye(3))-np.kron(np.eye(3),a) for a in A]
ck(Kl-sum(x@x for x in Dops)/6)
spectrum,Vec=eigh(Kl)
assert abs(spectrum[0])<1e-10 and spectrum[1]>1e-6
ph=np.eye(3).ravel()/np.sqrt(3);ck(Kl@ph)
# closure commutator forces opposite oriented volumes for perfectly glued shapes.
ck((np.kron(Y,np.eye(3))+np.kron(np.eye(3),Y))@ph)
# Explicit error syndromes: every one-face arbitrary error is correctable for known location.
for site,a,b in itertools.product(range(4),range(3),range(3)):
    q=np.eye(3)[a:a+1].T@np.eye(3)[b:b+1]
    ck(P.T@loc(site,q)@P-(np.eye(3)/3 if a==b else 0))
# Whole two-block geometric matching Hamiltonian also has exact microscopic second-order
# spectral certificate (constant 4/3 shift irrelevant).
repair=[]
for g in [.005,.01,.025,.05,.1]:
    H=H0+g*V+g*g*(Self+4*np.eye(91)/3)
    E,U=eigh(H);v=U[:,0];q=v[:9];prob=float(np.sum(abs(q)**2))
    repair.append(dict(g=g,ground_energy=float(E[0]),gap_over_g2=float((E[1]-E[0])/g**2),bare_probability=prob,conditional_gluing_fidelity=float(abs(np.vdot(ph,q))**2/prob),mismatch_expectation=float(np.vdot(q,Kl@q).real/prob)))
# exact commuting matching operators on unique entangled vector; a separable state
# overlap with maximally entangled target <= 1/3 gives rigorous gap witness.
sepbound=2*spectrum[1]/3
# exact rational certificate in Cartesian invariant pairings, no numerical spectral fitting.
import sympy as sp
pairs=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
st=list(itertools.product(range(3),repeat=4));F=sp.Matrix([[int(all(x[i]==x[j] for i,j in pair)) for pair in pairs] for x in st])
gram=F.T*F
As=[]
for i,j in [(0,1),(0,2),(0,3)]:
    T=sp.zeros(81,3)
    for row,x in enumerate(st):
        y=list(x);y[i],y[j]=y[j],y[i];row2=st.index(tuple(y))
        for a in range(3):
            T[row,a]=F[row2,a]
            if x[i]==x[j]:
                for c in range(3):
                    z=list(x);z[i]=z[j]=c;T[row,a]-=F[st.index(tuple(z)),a]
    a=gram.inv()*F.T*T;assert F*a==T;As.append(a)
Kexact=sum(((sp.kronecker_product(a,sp.eye(3))-sp.kronecker_product(sp.eye(3),a))**2 for a in As),sp.zeros(9))/6
# nonorthogonal product basis: same pair action on both factors, transpose not needed in matrix difference.
x=sp.Symbol("x");cp=sp.factor(Kexact.charpoly(x).as_expr())
assert cp==sp.factor(x*(x-sp.Rational(1,3))**2*(x-sp.Rational(4,3))*(x-sp.Rational(3,2))**2*(x-sp.Rational(17,6))**2*(x-sp.Rational(10,3)))
# exact action of geometric match superoperator on volume commutator
Yexact=As[0]*As[1]-As[1]*As[0]
YY=sum((a*(a*Yexact-Yexact*a)-(a*Yexact-Yexact*a)*a for a in As),sp.zeros(3))/6
assert YY==sp.Rational(4,3)*Yexact
# exact cert of scalar geometric commutant
unknown=sp.Matrix(3,3,sp.symbols("q:9"));eq=sum([list(unknown*a-a*unknown) for a in As],[])
assert sp.linear_eq_to_matrix(eq,list(unknown))[0].rank()==8
# projected volume history exhibits exact opposite orientation of glued states.
# Weak physical clocks flux coefficients ω around both tetrahedra commute with geometric-matching
# ground vector, so the state is stationary in code.
ck((np.kron(Y,np.eye(3))+np.kron(np.eye(3),Y))@ph)

# geometric variation response along anisotropic local coupling weights: stiffness quadratic in mismatch.
# Dops expectation gives dimensionless force dE/dδ, but unglued states pay mismatch penalty.
# Exact in-code common clock coefficient cancels; differential flux source yields a syndrome-like susceptibility.
Ysum=np.kron(Y,np.eye(3))+np.kron(np.eye(3),Y)
Ydiff=np.kron(Y,np.eye(3))-np.kron(np.eye(3),Y)
b=Ydiff@ph;norm=float(np.vdot(b,b).real);ck(norm-8/3)
volume_gap=float(np.vdot(b,Kl@b).real/norm);ck(Kl@b-volume_gap*b);ck(volume_gap-4/3)
sus=norm/volume_gap
common=[]
for omega in [.02,.08,.15]:
    E,U=eigh(Kl+omega*Ysum)
    ck(E[0]);assert abs(np.vdot(U[:,0],ph))**2>1-1e-10
    common.append(dict(omega=omega,actual_gap=float(E[1]),proved_gap=1/3-2*omega))
differ=[]
for delta in [.005,.01,.02,.05,.1]:
    E,U=eigh(Kl+delta*Ydiff)
    v=U[:,0];ov=float(abs(np.vdot(v,ph))**2)
    diff=float(np.vdot(v,Ydiff@v).real)
    mismatch=float(np.vdot(v,Kl@v).real)
    differ.append(dict(delta=delta,energy=float(E[0]),normalized_energy=float(E[0]/delta**2),clock_anticorrelation_fidelity=ov,volume_difference=diff,geometric_mismatch=mismatch))
# matched clock phases and direct geometric detector; opposite phases indistinguishable by real stiffness
relative=[]
for k in [0,1,2]:
    v=np.kron(expm(-1j*2*np.pi*k*Y/3),np.eye(3))@ph
    relative.append(dict(k=k,matching_energy=float(np.vdot(v,Kl@v).real),fidelity=float(abs(np.vdot(v,ph))**2)))
# compare exact syndrome-energy identity for small perturbations and compute physical clock mismatch from prior flux comparator.
# identify eigenstructure and conditional volume response
Ek,Uk=eigh(K);
Phi=np.eye(3).ravel()/np.sqrt(3)

B=np.kron(Uv,Uv.conj());Hvol=np.diag([a-b for a,b in itertools.product([-1,0,1],repeat=2)])
# B basis: first Y eigen a, second conjugate basis has physical Y eigen -b, so total Y_A+Y_B=a-b
ck(B.conj().T@(np.kron(Y,np.eye(3))+np.kron(np.eye(3),Y))@B-Hvol)
KV=B.conj().T@K@B;ix=[0,4,8];Kmatch=KV[np.ix_(ix,ix)]

# actual spin contact uniform all pairs annihilates local singlets (no syndrome force).
Vp=cross(np.ones((4,4)));ck(Vp[:,:9]);ck(predicted(np.ones((4,4))))
# one face pair contact yields scalar, hence no shape force.
w1=np.zeros((4,4));w1[0,0]=1;Ksingle=predicted(w1)
ck(Ksingle+np.eye(9)/3)
# general cross-contact force equals negative derivative of virtual repair susceptibility
rng=np.random.default_rng(33);contact=[]
for _ in range(4):
    w=rng.integers(0,3,(4,4))/2
    X=cross(w);Kx=predicted(w)
    ck(Kx+X[:9,9:]@X[9:,:9]/4)
    contact.append(float(np.max(abs(Kx+X[:9,9:]@X[9:,:9]/4))))
# native clock coupling under sum of chirality operators (flux signs applied as physical coefficient).
VY=R.conj().T@((kron(csr_matrix(Yphys),csr_matrix(np.eye(81)))+kron(csr_matrix(np.eye(81)),csr_matrix(Yphys)))@R)
ck(VY[:9,:9]-(np.kron(Y,np.eye(3))+np.kron(np.eye(3),Y)))
# full spectra with no clock; syndrome excitation amplitude and force derivative
scan=[]
for lam in [.005,.01,.025,.05,.1]:
    E,U=eigh(H0+lam*V)
    psi=U[:,0];p=float(np.sum(abs(psi[9:])**2));der=float(np.vdot(psi,V@psi).real)
    scan.append(dict(coupling=lam,ground_energy=float(E[0]),dressed_ground_gap=float(E[1]-E[0]),syndrome_probability=p,energy_over_syndrome=float(E[0]/p),force_derivative=der,derivative_over_repair=float(der*lam/(2*E[0]))))
print(json.dumps(dict(block_spin_multiplicities=multiplicities,global_singlet_dim=len(basis),logical_dim=9,differential_volume_excitation_gap=volume_gap,differential_volume_response_weight=norm,differential_volume_susceptibility=sus,common_volume_bias=common,differential_volume_bias=differ,relative_phase_metric_readout=relative,covariance_checks=144,contact_amplitude_spectrum=Ek.tolist(),geometric_match_spectrum=spectrum.tolist(),geometric_match_gap=float(spectrum[1]),exact_characteristic=str(cp),exact_pairing_matrices=[str(x) for x in As],exact_commutant_dimension=1,separable_energy_lower_bound=float(sepbound),repaired_parent_scan=repair,ground_phi_fidelity=float(abs(np.vdot(Uk[:,0],Phi))**2),matched_volume_H_real=Kmatch.real.tolist(),matched_volume_H_imag=Kmatch.imag.tolist(),random_contact_residuals=contact,scan=scan),indent=2))
