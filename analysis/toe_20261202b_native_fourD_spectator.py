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
    coeff=[];neg=0;mingap=1e9;coupling=0.
    for z in range(Lz):
        blocks=[];ws=[]
        for j in range(Lt):
            w=2*np.pi*(j+p*z/Lz)/Lt;ws.append(w)
            A=base+np.kron(np.eye(80),g5@((rt*(1-np.cos(w))-m)*np.eye(4)+1j*gamma[3]*np.sin(w)))
            C=A[np.ix_(ii,ii)];B=A[np.ix_(bs,ii)];ev=eigvalsh(C,check_finite=False)
            neg+=Lx*Ly*int(sum(ev<0));mingap=min(mingap,float(min(abs(ev))))
            E=solve(C,B.conj().T,assume_a='her',check_finite=False);coupling=max(coupling,float(np.linalg.norm(E,2)))
            blocks.append(A[np.ix_(bs,bs)]-B@E)
        coeff.append({dt:sum(B*np.exp(-1j*w*dt) for B,w in zip(blocks,ws))/Lt for dt in range(1-Lt,Lt)})
    S=np.zeros((N,N),complex)
    def sl(c):i=lookup[c]*nb;return slice(i,i+nb)
    for c in cells:
        x,y,z,t=c
        for t2 in range(Lt):S[sl(c),sl((x,y,z,t2))]+=coeff[z][t2-t]
    return S,neg,mingap,coupling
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

# Spectator mass path at frozen -I. Same exact interior Fourier elimination.
# Full H(m) changes by -dm gamma5; boundary-interior B constant.
# Relative Schur bound follows resolvent identity.
rows=[]
for p in (-1,0,1):
    centers=np.linspace(-.375,1.375,8);h=.125
    leaves=[];allrows=[]
    for depth in range(6):
        bad=[]
        for m in centers:
            B,nneg,ig,Cou=prep(p,m)
            assert nneg+N//2==nc*160
            # q=+/-1 yield same y spectrum on this 2x2 xy torus;
            # test all explicitly.
            vals=[]
            for q in (-1,0,1):
                U=volt(q,p);I=np.eye(nc);S=add(B,[-I,U[1],U[2]])
                gap,idx=small_gap(S);assert idx==0;vals.append(gap)
            bd=h*(1+Cou**2/(1-h/ig)) if h<ig else 1e30
            lb=min(vals)-bd;record=dict(m=float(m),halfwidth=h,interior_gap=ig,coupling=Cou,schur_gaps=vals,perturbation_bound=float(bd),lower=float(lb))
            allrows.append(record)
            if lb>0.05 and ig>h:
                # Full gap via block triangular congruence, uniform in box.
                Ebound=Cou/(1-h/ig)
                leaves.append((min(lb,ig-h)/(1+Ebound)**2,lb,ig-h))
            else:bad.append(m)
        print('SPEC4',p,depth,len(centers),len(bad),flush=True)
        if not bad:break
        h/=2;centers=(np.array(bad)[:,None]+np.array([-h,h])).ravel()
    assert not bad
    row=dict(p=p,boxes=len(leaves),mass_range=[-.5,1.5],full_gap_lower=min(x[0] for x in leaves),schur_gap_lower=min(x[1] for x in leaves),interior_gap_lower=min(x[2] for x in leaves),records=allrows)
    rows.append(row);print('SPEC4_DONE',p,row['full_gap_lower'],row['schur_gap_lower'],flush=True)
print('RESULT '+json.dumps(dict(rows=rows,scope='Actual 2^4 torus frozen-axis spectator with two-plane magnetic inputs q,p=-1,0,1. Uniform mass path via analytic Schur perturbation bounds evaluated numerically; no interval rounding. At negative mass full Wilson Hermitian part positive even for unitary gauge links, scale hops to atomic.')),flush=True)
