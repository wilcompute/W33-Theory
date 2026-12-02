"""Native 80-site W33 voltage-cover real-space overlap index via exact inertia Schur reduction."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
import numpy as np,json
from scipy.linalg import eigvalsh,solve
from pathlib import Path
import sys,subprocess,itertools
ROOT=Path.cwd();sys.path.insert(0,str(ROOT/'analysis'))
from w33_pass11970_native_wilson_dirac import construction
from w33_pass11977_native_overlap import clifford
R=ROOT
ed,volts,J,*_=construction();gamma,g5=clifford();r=10.;rt=1.
volts=np.asarray(volts,dtype=int);ed=np.asarray(ed,dtype=int)
boundary=sorted(map(int,set(ed[np.any(volts!=0,axis=1)].ravel())))
interior=sorted(set(range(80))-set(boundary))
bs=np.array([4*v+s for v in boundary for s in range(4)])
ii=np.array([4*v+s for v in interior for s in range(4)])
nb=len(bs);bi={v:i for i,v in enumerate(boundary)}
base=np.kron(np.eye(80),4*r*g5).astype(complex)
for e,(a,b) in enumerate(ed):
    if np.any(volts[e]):continue
    block=g5@(-r*np.eye(4)+sum(gamma[k]*J[e,k]/2 for k in range(3)))
    base[4*a:4*a+4,4*b:4*b+4]+=block
    base[4*b:4*b+4,4*a:4*a+4]+=block.conj().T

BASE='49cb1d1410036b19a74e6bef99b07fd31f354d6c'
for mod in list(sys.modules.values()):
    f=getattr(mod,'__file__',None)
    if f and str(ROOT/'analysis').lower() in str(f).lower() and str(f).endswith('.py'):
        path=Path(f).relative_to(ROOT).as_posix()
        assert subprocess.check_output(['git','hash-object',path],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+path],text=True).strip(),path
path='data/w33_pass11956_local_electric_metric.json'
assert subprocess.check_output(['git','hash-object',path],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+path],text=True).strip()
from scipy.linalg import block_diag
shape=(2,2,2,2);Lx,Ly,Lz,Lt=shape
cells=list(itertools.product(*map(range,shape)));lookup={v:i for i,v in enumerate(cells)};nc=len(cells)
N=nc*nb
def prep(p,m):
    coeff=[];neg=0;mingap=1e9
    for z in range(Lz):
        blocks=[];ws=[]
        for j in range(Lt):
            w=2*np.pi*(j+p*z/Lz)/Lt;ws.append(w)
            A=base+np.kron(np.eye(80),g5@((rt*(1-np.cos(w))-m)*np.eye(4)+1j*gamma[3]*np.sin(w)))
            C=A[np.ix_(ii,ii)];B=A[np.ix_(bs,ii)];ev=eigvalsh(C,check_finite=False)
            neg+=Lx*Ly*int(sum(ev<0));mingap=min(mingap,float(min(abs(ev))))
            blocks.append(A[np.ix_(bs,bs)]-B@solve(C,B.conj().T,assume_a='her',check_finite=False))
        coeff.append({dt:sum(B*np.exp(-1j*w*dt) for B,w in zip(blocks,ws))/Lt for dt in range(1-Lt,Lt)})
    S=np.zeros((N,N),complex)
    def sl(c):i=lookup[c]*nb;return slice(i,i+nb)
    for c in cells:
        x,y,z,t=c
        for t2 in range(Lt):S[sl(c),sl((x,y,z,t2))]+=coeff[z][t2-t]
    return S,neg,mingap
def volt(q,p):
    U=[np.zeros((nc,nc),complex) for j in range(3)]
    for c in cells:
        x,y,z,t=c
        ph=[np.exp(-2j*np.pi*q*y/(Lx*Ly)),np.exp(2j*np.pi*q*x/Lx) if y==Ly-1 else 1,np.exp(-2j*np.pi*p*t/(Lz*Lt))]
        for j in range(3):
            d=list(c);d[j]=(d[j]+1)%shape[j];U[j][lookup[c],lookup[tuple(d)]]=ph[j]
    assert max(np.max(abs(A@A.conj().T-np.eye(nc))) for A in U)<1e-12
    return U
ch=[]
for e,(a,b) in enumerate(ed):
    if not np.any(volts[e]):continue
    mu=int(np.argmax(volts[e]));F=np.zeros((nb,nb),complex)
    F[4*bi[a]:4*bi[a]+4,4*bi[b]:4*bi[b]+4]=g5@(-r*np.eye(4)+sum(gamma[k]*J[e,k]/2 for k in range(3)))
    ch.append((mu,F))
F=dict(ch)[0];hop=float(np.linalg.norm(F,2))
def add(S,U):
    S=S.copy()
    for j,F in ch:
        A=np.kron(U[j],F);S+=A+A.conj().T
    return S
def small_gap(S):
    d=len(S);mid=d//2;e=eigvalsh(S,subset_by_index=[mid-4,mid+3],check_finite=False)
    assert e[0]<0<e[-1]
    return float(min(abs(e))),int(sum(e<0)-4)

# Boundary-only local SU(2) perturbations about the split two-plane
# flux background diag(+1,-1). Interior gauge links remain diagonal.
from scipy.linalg import block_diag
rng=np.random.default_rng(30212);I2=np.eye(2);sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def randSU(eps):
    A=I2.copy()
    for v in sig:
        a=rng.uniform(-eps,eps);A=A@(np.cos(a)*I2+1j*np.sin(a)*v)
    return A
def local_mix(eps):
    A=np.zeros((2*nc,2*nc),complex)
    for j in range(nc):
        i=[j,j+nc];A[np.ix_(i,i)]=randSU(eps)
    return A
Bplus,nn,ig=prep(1,1.5);Bminus,nnm,igm=prep(-1,1.5)
B=block_diag(Bplus,Bminus);U=[block_diag(a,b) for a,b in zip(volt(1,1),volt(-1,-1))]
M=2*nc;I=np.eye(M);Z=np.zeros_like(I)
G0=np.kron(np.eye(2),B)
# Each of six chord link arrays receives independent left multiplications.
eps=.004;A=local_mix(eps);U0=local_mix(eps)@U[0]
V=[[local_mix(eps)@U[j] for j in (1,2)] for c in range(2)]
delta=max(np.linalg.norm(A-I,2),np.linalg.norm(U0-U[0],2),*(np.linalg.norm(V[c][j-1]-U[j],2) for c in range(2) for j in (1,2)))
hopmax=max(np.linalg.norm(f,2) for j,f in ch)
# Direct boundary perturbation: disjoint marked endpoints -> block max,
# refined L0 differs by <=delta and R(T) differs by <=sin a delta.
bd=2*hopmax*delta
prev=json.loads(subprocess.check_output(['git','show','f567e45c52d1f1c36995b0e955870e97b047bf7b:data/toe_20261202b_native_fourD_flux_rotation.json'],text=True))
lb=min(x['covered_path_schur_lower'] for x in prev['rows'] if x['q']==x['p'] and abs(x['q'])==1)
assert bd<lb
def build(t,perturb):
    a=np.pi*t/2;c=np.cos(a);d=np.sin(a);H=G0.copy()
    if perturb:
        R=np.block([[c*I,d*A],[-d*A.conj().T,c*I]])
        S=np.block([[Z,A],[U0,Z]])@R
        uv=[S]+[block_diag(V[0][j-1],V[1][j-1]) for j in (1,2)]
    else:
        S=np.block([[-d*I,c*I],[c*U[0],d*U[0]]])
        uv=[S]+[block_diag(U[j],U[j]) for j in (1,2)]
    for j,f in ch:
        X=np.kron(uv[j],f);H+=X+X.conj().T
    return H
rows=[]
for t in (0.,.37,1.):
    H=build(t,True);H0=build(t,False)
    # eigenvalues near expected index -2, enough bracket and exact index.
    d=len(H);e=eigvalsh(H,subset_by_index=[d//2-5,d//2+4],check_finite=False);assert e[0]<0<e[-1]
    idx=int(sum(e<0)-5);assert idx==-2
    # Frobenius small perturbation could overbound; compute via block structure exactly
    a=np.pi*t/2;S=np.block([[Z,A],[U0,Z]])@np.block([[np.cos(a)*I,np.sin(a)*A],[-np.sin(a)*A.conj().T,np.cos(a)*I]])
    S0=np.block([[-np.sin(a)*I,np.cos(a)*I],[np.cos(a)*U[0],np.sin(a)*U[0]]])
    norm=max(np.linalg.norm(S-S0,2)*np.linalg.norm(dict(ch)[0],2),*(np.linalg.norm(block_diag(V[0][j-1]-U[j],V[1][j-1]-U[j]),2)*np.linalg.norm(dict(ch)[j],2) for j in (1,2)))
    assert norm<=bd+1e-9
    row=dict(t=t,index=idx,schur_gap=float(min(abs(e))),perturbation_norm=float(norm))
    rows.append(row);print('SU2FLUX',json.dumps(row),flush=True)
# Locality bound for overlap sign via Legendre expansion on certified g,M.
# Need convert full Hermitian gap from Schur using exact C^-1 B*; compute reference.
coupling=0.
for p in (1,-1):
    for z in range(Lz):
        for j in range(Lt):
            w=2*np.pi*(j+p*z/Lz)/Lt
            AA=base+np.kron(np.eye(80),g5@((rt*(1-np.cos(w))-1.5)*np.eye(4)+1j*gamma[3]*np.sin(w)))
            E=solve(AA[np.ix_(ii,ii)],AA[np.ix_(ii,bs)],assume_a='her',check_finite=False)
            coupling=max(coupling,float(np.linalg.norm(E,2)))
gap=min(lb-bd,ig,igm)/(1+coupling)**2
# spin block row norm: onsite 39.5 plus 4 spatial hoppings and 2 temporal norm1.
upper=39.5+4*hopmax+2
rate=(upper-gap)/(upper+gap)
# Compute full sign approximation scalar spectral worst error bound.
loc=dict(full_gap_lower=float(gap),upper=float(upper),legendre_rate=float(rate),graph_decay_length=float(-2/np.log(rate)),degree_for_1e_6=int(2*np.ceil(np.log(1e-6*gap/upper)/np.log(rate))+1))
print('RESULT '+json.dumps(dict(rows=rows,delta=float(delta),perturbation_bound=float(bd),reference_schur_gap_lower=lb,covered_schur_gap_lower=float(lb-bd),interior_gap=min(ig,igm),coupling=coupling,locality=loc,scope='Actual 2^4 split SU2 two-plane flux with independent noncommuting perturbations of marked chord links only; uniform t gap via numerical reference bounds and analytic perturbation, not arbitrary admissible plaquettes. Full 20480 dimensional kernel via 1536 Schur. Legendre locality bound conservative.')),flush=True)
