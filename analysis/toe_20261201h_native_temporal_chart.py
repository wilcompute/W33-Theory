"""Native half-frequency refinement charts; physical Casimir-parity and leakage audit.
Run from repository root. Read source from the pinned revision and check imported
native modules/data against that revision. No writes to the primary checkout."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json,subprocess,sys
from pathlib import Path
from scipy.linalg import eigh,eigvalsh
ROOT=Path.cwd();sys.path.insert(0,str(ROOT/'analysis'))
BASE='6a6162bdbc74fce8a879c213f10c8f2563b886c1'
def source(p):return subprocess.check_output(['git','show',BASE+':'+p],text=True,encoding='utf-8')
def blob(p):return subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip()
def check(p):
    p=Path(p).relative_to(ROOT).as_posix()
    actual=subprocess.check_output(['git','hash-object',p],text=True).strip()
    if actual!=blob(p):
        # Git autocrlf can change raw bytes, hash-object applies clean filters.
        raise RuntimeError('Dependency differs from baseline: '+p)
def native():
    from w33_pass11970_native_wilson_dirac import construction
    from w33_pass11977_native_overlap import clifford
    ed,vol,J,*_=construction();g,g5=clifford();vol=np.asarray(vol,int)
    check(ROOT/'data/w33_pass11956_local_electric_metric.json')
    for mod in list(sys.modules.values()):
        f=getattr(mod,'__file__',None)
        if f and str(ROOT/'analysis').lower() in str(f).lower() and str(f).endswith('.py'):check(Path(f))
    Rspin=1j*g[3]@g5
    sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    rng=np.random.default_rng(6812)
    links=[]
    for e in ed:
        U=np.eye(2,dtype=complex)
        for a,b in zip(rng.uniform(-.003,.003,3),sig):U=U@(np.cos(a)*np.eye(2)+1j*np.sin(a)*b)
        links.append(U)
    assert np.linalg.norm(links[0]@links[1]-links[1]@links[0])>1e-8
    def mats(ax,k,om,dc,temporal=None,spatial=None):
        if spatial is None:spatial=links
        if temporal is None:temporal=[np.eye(dc)]*80
        n=320*dc;I=np.eye(dc);F=np.kron(np.eye(80),np.kron(g5,I))
        fine=np.kron(np.eye(160),np.kron((41-1.5)*g5,I)).astype(complex)
        coarse=np.kron(np.eye(80),np.kron((41-1.5)*g5,I)).astype(complex)
        for c in range(2):
            for e,(v,w) in enumerate(ed):
                z=vol[e].copy();dest=(c+z[ax])%2;z[ax]=(c+z[ax])//2
                T=np.kron(g5@(-10*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))),spatial[e] if dc==2 else I)*np.exp(1j*k@z)
                a=slice(4*dc*(v+80*c),4*dc*(v+80*c+1));b=slice(4*dc*(w+80*dest),4*dc*(w+80*dest+1))
                fine[a,b]+=T;fine[b,a]+=T.conj().T
                if c==0:
                    a=slice(4*dc*v,4*dc*(v+1));b=slice(4*dc*w,4*dc*(w+1))
                    coarse[a,b]+=T;coarse[b,a]+=T.conj().T
        time=np.zeros((n,n),complex)
        for v,U in enumerate(temporal):
            sl=slice(4*dc*v,4*dc*(v+1));time[sl,sl]=np.kron(g5@(-np.eye(4)+g[3])/2,U)*np.exp(1j*om)
        fine+=np.kron(np.eye(2),time+time.conj().T);coarse+=time+time.conj().T
        A=(fine[:n,:n]+fine[:n,n:]+fine[n:,:n]+fine[n:,n:])/2
        B=(fine[:n,:n]-fine[:n,n:]+fine[n:,:n]-fine[n:,n:])/2
        D=(fine[:n,:n]-fine[:n,n:]-fine[n:,:n]+fine[n:,n:])/2
        return np.block([[A,B],[B.conj().T,D]]),np.block([[coarse,np.zeros_like(F)],[np.zeros_like(F),F]])
    from scipy.linalg import block_diag
    def su2(a):
        U=np.eye(2,dtype=complex)
        for x,b in zip(a,sig):U=U@(np.cos(x)*np.eye(2)+1j*np.sin(x)*b)
        return U
    temporal=[su2(rng.uniform(-.025,.025,3)) for v in range(80)]
    delta=max(np.linalg.norm(U-np.eye(2),2) for U in temporal)
    comm=max(np.linalg.norm(temporal[v]@links[e]-links[e]@temporal[v]) for e,(v,w) in enumerate(ed))
    assert comm>1e-6
    G=[su2(rng.uniform(-.4,.4,3)) for v in range(80)]
    spatial_g=[G[v]@links[e]@G[w].conj().T for e,(v,w) in enumerate(ed)]
    temporal_g=[V@U@V.conj().T for U,V in zip(temporal,G)]
    GG=np.kron(np.eye(2),block_diag(*[np.kron(np.eye(4),V) for V in G]))
    rows=[]
    for ax,k,om in [(0,[np.pi,0,0],.84445875),(2,[.3,-.7,2.],-.5)]:
        k=np.array(k)
        A0,B0=mats(ax,k,om,2)
        A,B=mats(ax,k,om,2,temporal)
        Ag,Bg=mats(ax,k,om,2,temporal_g,spatial_g)
        C=np.kron(np.eye(160),np.kron(Rspin,np.eye(2)))*(-1 if np.sin(om)>=0 else 1)
        N=len(A)
        cov=max(np.max(abs(Ag-GG@A@GG.conj().T)),np.max(abs(Bg-GG@B@GG.conj().T)),np.max(abs(GG@C@GG.conj().T-C)))
        assert cov<1e-10
        # Temporal perturbation is block onsite. Bound follows ||g5(-1+g4)/2||=1.
        dn=max(max(np.linalg.norm(A0[i:i+8,i:i+8]-A[i:i+8,i:i+8],2) for i in range(0,N,8)),max(np.linalg.norm(B0[i:i+8,i:i+8]-B[i:i+8,i:i+8],2) for i in range(0,N,8)))
        assert dn<=2*delta+1e-12
        def gap(H):
            z=eigvalsh(H,subset_by_index=[N//2-1,N//2],check_finite=False);assert z[0]<0<z[1];return float(min(abs(z)))
        ga,gb=gap(A0),gap(B0);bound=min(ga/np.sqrt(1+ga*ga),gb/np.sqrt(1+gb*gb))-2*delta
        assert bound>0
        vals=[gap((1-t)*H+t*C) for H in (A,B) for t in (.25,.5,.75)]
        assert min(vals)>=bound-1e-9
        row=dict(axis=ax,k=k.tolist(),omega=om,temporal_link_norm_radius=float(delta),noncommuting_residual=float(comm),temporal_operator_perturbation=float(dn),uniform_path_gap_lower=float(bound),sample_min=min(vals),covariance_residual=float(cov))
        rows.append(row);print('TEMPORAL',json.dumps(row),flush=True)
    return dict(rows=rows,scope='Native doubled-cell half-frequency comparison with noncommuting, site-dependent temporal holonomies, repeated spatial cells and matched pair gauge transformations. Bound conditional on reference gaps. Not arbitrary time-dependent links or global seam gluing.')
if __name__=='__main__':print('RESULT '+json.dumps(native()),flush=True)
