"""Light electroweak Higgs tuning: mass pencil in signed E6 vacuum, exact SM representation audit."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201b_exact_sextic_vacuum.py'
exec(compile(f.read_text().split("rows.append(census('exact sextic trace'))")[0],str(f),'exec'))
from scipy.linalg import null_space,eigh
# Gauge-invariant additional F-flat portals: Hbar p(A) H with p(0)=p'(0)=0.
# To avoid modifying matter, tune only H-sector. Use p(A)=A^2(A^2-9) etc.
# Compute derivatives as bilinear in delta fields including dA (first variations A H).
Mbase=M.copy()
def portal(i,p):
    # Hbar A p(A) A H = (Hbar A) p(A) (A H); all first-order terms vanish at VEV.
    L=np.zeros((27,n),complex);R0=L.copy()
    L[:,sl(4+2*i)]=A.T;R0[:,sl(3+2*i)]=A
    L[:,sl(7)]=np.array([t.T@h[i] for t in T]).T
    R0[:,sl(7)]=np.array([t@h[i] for t in T]).T
    return L.T@p@R0+R0.T@p.T@L
# Restrict Higgs sector orthogonal to gauge orbit (complex), then hypercharge weight sectors.
Z=null_space(V[81:].conj().T);assert Z.shape[1]==123
def sector(q):
    # generator in full chiral direct sum: diagonal fundamental, dual, adjoint.
    Y=np.zeros((n,n),complex)
    for i in range(7):Y[sl(i),sl(i)]=A if i in [0,1,2,3,5] else -A.T
    Y[sl(7),sl(7)]=np.einsum('aij,bij->ab',T.conj(),np.array([A@t-t@A for t in T]))/3
    e,U=eigh(Z.conj().T@Y[81:,81:]@Z)
    return Z@U[:,abs(e-q)<1e-7]
sectors={q:sector(q) for q in range(-8,9)}
# real generator basis may be complex, bilinear Hessian pairs q and -q.
U=sectors[3];W=sectors[-3]
print('sector',U.shape,W.shape,flush=True)
# q=3 and -3 include only weak doublets or possible exotic reps; identify weak SU2 generators by exact weights.
# Use A^2(A^2-4)(A^2-16)(A^2-36) which leaves all q except +/-3 and +/-1. Also zero q=1.
p=np.diag(np.prod([np.diag(A).real**2-a for a in [1,4,16,36]],axis=0))
# on q=3, p is constant; normalize p there. On q=0, dA variations still matter;
# set p(0)=0 so q=0 unaffected. 
p=p@A@A
p=p/float(p[np.where(np.diag(A)==3)[0][0],np.where(np.diag(A)==3)[0][0]].real)
D=portal(0,p)
# determinant pencil generalized eigs with real eigenvalues; find root that gives precisely 4 complex massless Higgs.
from scipy.linalg import eig
K=U.T@Mbase[81:,81:]@W;J=U.T@D[81:,81:]@W
vals=eig(-K,J,right=False);cand=[]
for v in vals:
    if not np.isfinite(v) or abs(v.imag)>1e-7 or abs(v.real)>1e5:continue
    M=Mbase+v.real*D
    s=np.linalg.svd(M[81:,81:],compute_uv=False);rr=int(sum(s>1e-7));res=float(np.max(abs(M@V)))
    if not any(abs(a['coefficient']-v.real)<1e-6 for a in cand):cand.append(dict(coefficient=float(v.real),higgs_physical_null=123-rr,gauge_residual=res))
    if rr==119:
        N=null_space(M[81:,81:]);L=null_space(V[81:].conj().T@N);F=N@L
        counts={str(q):float(np.linalg.norm(sectors[q].conj().T@F)**2) for q in sectors if sectors[q].shape[1]}
        cand[-1]['hypercharge_counts']=counts
        # weak generators: commutant of A, both h's. Compute projected action on null subspace.
        break
out=dict(candidates=cand,sector_dims={str(q):int(u.shape[1]) for q,u in sectors.items()},scope='EFT tuning of F-flat adjoint portal using actual signed invariant Hessian. Hypercharge +/-3 alone does not certify weak doublets; explicit SM Casimirs required. Higher-degree supplied operators not UV completion.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201c_light_Higgs_pencil.json').write_text(json.dumps(out,indent=2)+'\n')
