"""Exact sextic trace critical combination and full scalar Hessian check."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201b_susy_invariant_lifting.py'
exec(compile(f.read_text().split('# p\'(lambda)=0')[0],str(f),'exec'))
lam=np.diag(A).real;coef={2:-4245,5:-18,6:5}
gp=sum(c*p*lam**(p-1) for p,c in coef.items())
gpp=sum(c*p*(p-1)*lam**(p-2) for p,c in coef.items())
grad=np.einsum('aii,i->a',T,gp);assert max(abs(grad))<1e-8
div=np.zeros((27,27))
for i in range(27):
    for j in range(27):div[i,j]=(gp[i]-gp[j])/(lam[i]-lam[j]) if lam[i]!=lam[j] else gpp[i]
Q=np.einsum('aij,bji,ij->ab',T,T,div)
M[sl(7),sl(7)]+=Q/10000
rows.append(census('exact sextic trace'))
assert rows[-1]['rank']==153
F=M.conj().T@M;Freal=np.block([[F.real,-F.imag],[F.imag,F.real]])
B=np.r_[V.real,V.imag].T*np.sqrt(2)
e=np.linalg.eigvalsh(Freal+B.T@B)
assert sum(e>1e-8)==372 and sum(abs(e)<1e-8)==168 and sum(e<-1e-8)==0
out=dict(rows=rows,coefficients=coef,gradient_residual=float(max(abs(grad))),positive=int(sum(e>1e-8)),zero=int(sum(abs(e)<1e-8)),negative=int(sum(e<-1e-8)),min_positive=float(min(e[e>1e-8])),max_positive=float(max(e)),scope='Exact integer critical trace polynomial in supplied dimensionless adjoint VEV, coefficient scale 1/10000 arbitrary. Full scalar Hessian confirms Higgs/adjoint/driver isolated modulo gauge; 51 massless complex matter components remain. No light electroweak Higgs pair, no UV generation of irrelevant operators.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201b_exact_sextic_vacuum.json').write_text(json.dumps(out,indent=2)+'\n')
