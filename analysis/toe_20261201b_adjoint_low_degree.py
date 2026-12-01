"""Find lowest-degree adjoint trace-polynomial deformation lifting remaining Higgs moduli."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201b_susy_invariant_lifting.py'
exec(compile(f.read_text().split('# p\'(lambda)=0')[0],str(f),'exec'))
from scipy.linalg import null_space
# normalized eigenvalue scale to improve conditioning; use gradient and Hessian of Tr((A/6)^k)
base=M.copy();lam=np.diag(A).real/6
Gs=[];Hs=[]
for p in range(2,13):
    gp=p*lam**(p-1)/6
    div=np.zeros((27,27))
    for i in range(27):
        for j in range(27):
            div[i,j]=(gp[i]-gp[j])/(6*(lam[i]-lam[j])) if lam[i]!=lam[j] else p*(p-1)*lam[i]**(p-2)/36
    Gs.append(np.einsum('aij,j,ij->a',T,gp,np.eye(27)))
    Hs.append(np.einsum('aij,bji,ij->ab',T,T,div))
Gs=np.array(Gs).T;Hs=np.array(Hs);rng=np.random.default_rng(12777);rows=[]
for p in range(2,13):
    U=null_space(Gs[:,:p-1],rcond=1e-10);best=None
    for j in range(max(1,32*U.shape[1])):
        if not U.shape[1]:break
        c=U[:,j] if j<U.shape[1] else U@rng.normal(size=U.shape[1]);c/=max(abs(c))
        Q=np.einsum('k,kab->ab',c,Hs[:p-1]);M=base.copy();M[sl(7),sl(7)]+=Q*10
        rr=rank(M);err=float(np.max(abs(M@V)));assert err<1e-7
        if best is None or rr>best['rank']:best=dict(rank=rr,coeff=c.real.tolist(),orbit_residual=err,gradient_residual=float(max(abs(Gs[:,:p-1]@c))))
    rows.append(dict(degree=p,gradient_rank=int(np.linalg.matrix_rank(Gs[:,:p-1],tol=1e-10)),kernel_dim=U.shape[1],best=best));print(json.dumps(rows[-1]),flush=True)
    if best and best['rank']==153:break
out=dict(rows=rows,scope='Trace-polynomial ansatz only. Lowest successful degree within numerical search, not proof of minimum over all E6 invariant polynomials. Effective theory deformations and coefficients supplied.')
(root/'data/toe_20261201b_adjoint_low_degree.json').write_text(json.dumps(out,indent=2)+'\n')
