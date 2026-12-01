"""Effective SUSY vacuum repair with invariant higher-dimension operators, rank audit."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201_susy_full_vacuum_hessian.py'
exec(compile(f.read_text().split('s=np.linalg.svd(M')[0],str(f),'exec'))
M0=M.copy()
def rank(B):return int(np.sum(np.linalg.svd(B,compute_uv=False)>1e-8))
def census(name):
    assert np.max(abs(M@V))<1e-8
    return dict(name=name,rank=rank(M),physical_massless=int(n-rank(M)-66),higgs_driver_massless=int(n-81-rank(M[81:,81:])-66),orbit_residual=float(np.max(abs(M@V))))
rows=[census('baseline')]
# all four independent cubic monomials on each 2-copy Higgs family; F=0 since H(h_i,h_j)=0.
assert max(np.linalg.norm(np.einsum('ijk,j,k->i',H,u,v)) for u in h for v in h)<1e-10
for pair in [(3,5),(4,6)]:
    for i in range(2):
        for j in range(i,2):
            for k in range(2):
                # cubic tensor with copy flavor coefficients symmetric in all indices
                c=1+.17*(i+j+k)
                M[sl(pair[i]),sl(pair[j])]+=c*np.einsum('a,aij->ij',h[k],H)
                if i!=j:M[sl(pair[j]),sl(pair[i])]+=c*np.einsum('a,aij->ij',h[k],H)
rows.append(census('Higgs cubics'))
# off-diagonal bilinear constraints squared (quartic superpotential)
for i,j in [(0,1),(1,0)]:
    z=np.zeros(n,complex);z[sl(4+2*i)]=h[j];z[sl(3+2*j)]=h[i]
    M+=np.outer(z,z)
rows.append(census('offdiagonal meson squares'))
# Hbar A² H = (Hbar A)(A H); both vanish at the branch.
for i in range(2):
    L=np.zeros((27,n),complex);R0=L.copy()
    L[:,sl(4+2*i)]=A.T;R0[:,sl(3+2*i)]=A
    L[:,sl(7)]=np.array([t.T@h[i] for t in T]).T
    R0[:,sl(7)]=np.array([t@h[i] for t in T]).T
    M+=L.T@R0+R0.T@L
rows.append(census('quadratic adjoint portals'))
# p'(lambda)=0,p''(lambda)=1 via sum (x-lambda) times squared Lagrange cardinal polys.
from numpy.polynomial import Polynomial as Poly
lev=np.unique(np.diag(A));p=Poly([0.])
for l in lev:
    card=Poly([1.])
    for v in lev:
        if v!=l:card*=Poly([-v,1])/(l-v)
    p+=Poly([-l,1])*card**2
assert max(abs(p(lev)))<1e-8 and max(abs(p.deriv()(lev)-1))<1e-8
mask=abs(np.diag(A)[:,None]-np.diag(A)[None,:])<1e-8
M[sl(7),sl(7)]+=np.einsum('aij,bji,ij->ab',T,T,mask)/3
rows.append(census('adjoint Hermite trace invariant'))
# characterize null space after removing gauge directions, preserving unmodified matter
u,s,v=np.linalg.svd(M[81:,81:]);null=v.conj().T[:,s<1e-8]
Q,sv,_=np.linalg.svd(V[81:],full_matrices=False);Q=Q[:,sv>1e-8]
P=null@null.conj().T-Q@Q.conj().T
out=dict(rows=rows,adjoint_eigenvalues=lev.tolist(),polynomial_degree=int(p.degree()+1),pprime_coeff=p.coef.tolist(),remaining_higgs_null_by_field={str(i):float(np.trace(P[sl(i).start-81:sl(i).stop-81,sl(i).start-81:sl(i).stop-81]).real) for i in range(3,11)},scope='Supplied effective polynomial superpotential deformations, not renormalizable completion. F-flat at aligned branch and exact gauge tangent null. Matter rank unchanged; not all massless matter identified with realistic spectrum.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201b_susy_invariant_lifting.json').write_text(json.dumps(out,indent=2)+'\n')
