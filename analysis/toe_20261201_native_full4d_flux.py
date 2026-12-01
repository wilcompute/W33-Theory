"""Native W33 real-space flux index on full four-dimensional magnetic supercells."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
from pathlib import Path
import itertools
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_native_realspace_flux_inertia.py'
exec(compile(f.read_text().split('rows=[]\nfor L,T,q,p,m')[0],str(f),'exec'))
def run4(shape,q,p,m):
    Lx,Ly,Lz,Lt=shape;cells=list(itertools.product(*map(range,shape)));lookup={v:i for i,v in enumerate(cells)}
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
    S=np.zeros((len(cells)*nb,len(cells)*nb),complex)
    def sl(c):i=lookup[c]*nb;return slice(i,i+nb)
    def phase(c,mu):
        x,y,z,t=c
        if mu==0:return np.exp(-2j*np.pi*q*y/(Lx*Ly))
        if mu==1:return np.exp(2j*np.pi*q*x/Lx) if y==Ly-1 else 1
        if mu==2:return np.exp(-2j*np.pi*p*t/(Lz*Lt))
        return np.exp(2j*np.pi*p*z/Lz) if t==Lt-1 else 1
    def shift(c,mu):
        a=list(c);a[mu]=(a[mu]+1)%shape[mu];return tuple(a)
    plaquette_error=0
    for c in cells:
        x,y,z,t=c
        for mu,nu in itertools.combinations(range(4),2):
            U=phase(c,mu)*phase(shift(c,mu),nu)*np.conj(phase(shift(c,nu),mu))*np.conj(phase(c,nu))
            angle=2*np.pi*q/(Lx*Ly) if (mu,nu)==(0,1) else 2*np.pi*p/(Lz*Lt) if (mu,nu)==(2,3) else 0
            plaquette_error=max(plaquette_error,abs(U-np.exp(1j*angle)))
        for t2 in range(Lt):S[sl(c),sl((x,y,z,t2))]+=coeff[z][t2-t]
        for e,(a,b) in enumerate(ed):
            v=volts[e]
            if not np.any(v):continue
            mu=int(np.argmax(v));d=shift(c,mu)
            aa=lookup[c]*nb+4*bi[a];bb=lookup[d]*nb+4*bi[b]
            B=phase(c,mu)*g5@(-r*np.eye(4)+sum(gamma[k]*J[e,k]/2 for k in range(3)))
            S[aa:aa+4,bb:bb+4]+=B;S[bb:bb+4,aa:aa+4]+=B.conj().T
    assert plaquette_error<1e-12 and np.max(abs(S-S.conj().T))<1e-10
    ev=eigvalsh(S,check_finite=False,overwrite_a=True);neg+=int(sum(ev<0));dim=len(cells)*320
    out=dict(shape=shape,q=q,p=p,m=m,dim=dim,reduced_dim=len(ev),index=neg-dim//2,schur_gap=float(min(abs(ev))),interior_gap=mingap,plaquette_error=float(plaquette_error))
    print(json.dumps(out),flush=True);return out
rows=[]
for args in [((2,2,2,2),1,1,1.5),((3,3,3,3),1,1,1.),((3,3,3,3),1,1,1.5),((3,3,3,3),-1,1,1.5),((3,3,3,3),1,0,1.5),((3,3,3,3),2,1,1.5)]:
    rows.append(run4(*args))
(R/'data'/'toe_20261201_native_full4d_flux.json').write_text(json.dumps(rows,indent=2)+'\n')
