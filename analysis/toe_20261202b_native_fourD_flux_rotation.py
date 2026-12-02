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
def run(q,p):
    B,nneg,ig=prep(p,1.5);U=volt(q,p);I=np.eye(nc);Z=np.zeros_like(I)
    # Existing primitive actual 4D torus, compare to previous index.
    coarse=add(B,U);cg,ci=small_gap(coarse)
    assert nneg+N//2==nc*160 and ci==-q*p
    S0=np.kron(np.eye(2),B)
    for j,F0 in ch:
        if j:
            A=np.kron(np.kron(np.eye(2),U[j]),F0);S0+=A+A.conj().T
    # Only chord a changes along deck rotation. Boundary endpoints disjoint
    # so Hermitian off-diagonal block norm equals forward block norm.
    def mat(t):
        a=np.pi*t/2
        S=np.block([[-np.sin(a)*I,np.cos(a)*I],[np.cos(a)*U[0],np.sin(a)*U[0]]])
        X=np.kron(S,F);return S0+X+X.conj().T
    # Compare t=1 exactly against primitive plus pi spectator, and fine endpoint index.
    spectator=add(B,[-I,U[1],U[2]]);sg,si=small_gap(spectator);assert si==0
    assert np.max(abs(mat(1.)-block_diag(spectator,coarse)))<1e-10
    fg,fi=small_gap(mat(0.));assert fi==ci
    # Cover t by Lipschitz norm bound ||S_t-S_s|| <= pi/2 |t-s|.
    h=1/16;centers=(np.arange(8)+.5)/8;leaves=[];count=0;sample=1e9
    for depth in range(6):
        gaps=[]
        for t in centers:
            g0,i0=small_gap(mat(t));assert i0==ci
            gaps.append(g0);sample=min(sample,g0);count+=1
        gaps=np.array(gaps);ok=gaps>hop*np.pi*h/2+.05
        leaves.extend((gaps[ok]-hop*np.pi*h/2).tolist())
        if all(ok):break
        h/=2;centers=(centers[~ok,None]+np.array([-h,h])).ravel()
    assert all(ok)
    row=dict(q=q,p=p,primitive_index=ci,fine_index=fi,spectator_index=si,primitive_schur_gap=cg,fine_schur_gap=fg,spectator_schur_gap=sg,interior_gap=ig,covered_path_schur_lower=min(leaves),sample_min=sample,boxes=len(leaves),eigensolves=count,full_dim=2*nc*320,reduced_dim=2*N)
    print('FLUX4',json.dumps(row),flush=True);return row
rows=[run(q,p) for q,p in itertools.product([-1,0,1],repeat=2)]
# Spectator mass removal with p flux and q=0,1 at fixed frozen -I.
# A mass change changes the full kernel by norm |dm|, but Schur bound
# must convert via congruence. Here we sample endpoints only, separate
# from the rigorous-in-form deck rotation bounds.
print('RESULT '+json.dumps(dict(rows=rows,scope='Actual 2^4 torus two-plane flux, doubled axis via explicit S_t, continuous Schur path gap lower estimates using numerical eigensolves, no interval rounding. Spectator index zero but magnetic spectator mass-removal homotopy not yet certified.')),flush=True)
