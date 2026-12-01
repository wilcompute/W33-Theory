"""Full SM noncommuting SU3/SU2/U1 finite patch and conditional local kernel bounds."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201b_tree_weyl_measure.py'
exec(compile(f.read_text().split('rng=np.random.default_rng(12777)')[0],str(f),'exec'))
from scipy.linalg import expm
# use 8 Hermitian traceless generators without needing standard normalization
G=[]
for i in range(3):
    for j in range(i+1,3):
        a=np.zeros((3,3),complex);a[i,j]=a[j,i]=1;G.append(a)
        a=np.zeros((3,3),complex);a[i,j]=-1j;a[j,i]=1j;G.append(a)
G.extend([np.diag([1,-1,0]),np.diag([1,1,-2])/np.sqrt(3)])
rng=np.random.default_rng(12778)
def fields(n,eps):
    c=np.array([expm(1j*eps*np.einsum('i,ijk->jk',rng.normal(size=8),G)) for _ in range(n)])
    w=np.array([rot(eps*a[0],0)@rot(eps*a[1],1)@rot(eps*a[2],2) for a in rng.normal(size=(n,3))])
    return c,w,rng.normal(size=n)*eps
def rep(F,q,c,w):
    A,B,p=F
    return np.array([np.exp(1j*q*t)*np.kron(a if c==1 else a.conj() if c==-1 else np.eye(1),b if w else np.eye(1)) for a,b,t in zip(A,B,p)])
F=fields(240,.0015);F2=fields(80,.15)
rows=[]
for q,c,w in [(1,1,1),(-4,-1,0),(2,-1,0),(-3,0,1),(6,0,0),(0,0,0)]:
    U=rep(F,q,c,w);Gs=rep(F2,q,c,w);dc=U.shape[1]
    Ug=np.array([Gs[v]@U[k]@Gs[w].conj().T for k,(v,w) in enumerate(ends)])
    e,B=eigh(kernel(np.repeat(np.eye(dc)[None],240,axis=0),dc),check_finite=False);gap0=float(min(abs(e)));B=B[:,e>0]
    V,s,gap=section(U,B,dc);Z,sg,gap2=section(Ug,B,dc)
    GV=np.einsum('vij,vsjk->vsik',Gs,V.reshape(80,4,dc,-1)).reshape(V.shape)
    GB=np.einsum('ij,vsjk->vsik',Gs[0],B.reshape(80,4,dc,-1)).reshape(B.shape)
    M=Z.conj().T@GV;target=B.conj().T@GB
    err=float(np.max(abs(M-target)));assert err<1e-8
    # block row-sum perturbation bound, also valid on arbitrary periodic covers if all link bounds uniform
    bnd=np.zeros(80);mx=0
    for k,(v,w) in enumerate(ends):
        x=float(np.linalg.norm(U[k]-np.eye(dc),2));a=float(np.linalg.norm(blocks[k],2))*x
        bnd[v]+=a;bnd[w]+=a;mx=max(mx,x)
    row=dict(q=q,c=c,w=int(dc),rank=B.shape[1],polar_min=min(s,sg),gap=min(gap,gap2),gap_bound=gap0-float(max(bnd)),max_link_deviation=mx,equivariance_error=err,det=[float(np.linalg.slogdet(M)[0].real),float(np.linalg.slogdet(M)[0].imag)])
    rows.append(row);print(json.dumps(row),flush=True)
total=np.prod([complex(*r['det']) for r in rows]);assert abs(total-1)<1e-8
# identity spatial Fourier coarse/fine alias test: coarse k=0 and extra k=pi block
from w33_pass11977_native_overlap import kernel as bloch
from scipy.linalg import eigvalsh
from w33_pass11970_native_wilson_dirac import operators
alias=[]
for axis in range(3):
    k=np.eye(3)[axis]*np.pi;L=operators(k)[1];wmin=10*eigvalsh(L)[0]-m
    Q,G5=bloch(k,omega=0,m0=m)
    gaps=[float(min(abs(eigvalsh((1-t)*Q+t*G5)))) for t in np.linspace(0,1,9)]
    alias.append(dict(axis=axis,positive_Wilson_bound=float(wmin),gaps=gaps))
out=dict(rows=rows,total_det=[total.real,total.imag],alias=alias,scope='Full SM one-cell finite patch with fundamental and conjugate SU3, independent SU2 and U1, exact root determinant cancellation. Conditional block-row norm gap bound on small links near free field in fixed gauge, not admissible plaquette-only or all-volume free gap. Free doubled-cell zero-momentum alias interpolation to spectator chirality only, not complete interacting refinement measure.')
print(json.dumps(dict(total=out['total_det'],alias=alias)),flush=True)
(root/'data/toe_20261201c_full_color_measure.json').write_text(json.dumps(out,indent=2)+'\n')
