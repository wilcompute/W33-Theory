"""Full F/D Hessian of small AF SUSY E6 vacuum and renormalizable adjoint portal obstruction."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
from pathlib import Path
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_pure650_hessian_remote.py'
exec(compile(f.read_text().split('g=.1;lam=1.')[0],str(f),'exec'))
T=G/np.sqrt(2);h=[np.eye(27)[10],np.eye(27)[11]]
A=np.diag(W@np.array([2,2,2,-3,-3,0,0,0])/2)
a=np.einsum('aij,ij->a',T.conj(),A).real/3
assert np.max(abs(np.einsum('a,aij->ij',a,T)-A))<1e-12
assert all(np.linalg.norm(A@v)<1e-12 for v in h)
D=[27]*7+[78,1,1,1];start=np.cumsum([0]+D);n=start[-1]
sl=lambda i:slice(start[i],start[i+1])
x=np.sqrt([1042/645,521/270]);kap=np.sqrt([23/43,41/54]);eta=np.sqrt(45/41)
M=np.zeros((n,n),complex)
for i in range(3):M[sl(i),sl(i)]=x[i//2]*np.einsum('a,aij->ij',h[i//2],H)
for i in range(2):
    for j in [3+2*i,4+2*i]:M[sl(8+i),sl(j)]=kap[i]*h[i];M[sl(j),sl(8+i)]=kap[i]*h[i][:,None]
M[sl(10),sl(7)]=eta*a;M[sl(7),sl(10)]=eta*a[:,None]
# complex gauge orbit tangent, generator acts on 27, dual, adjoint
V=np.zeros((n,78),complex)
for k,t in enumerate(T):
    for i in range(2):
        V[sl(3+2*i),k]=t@h[i];V[sl(4+2*i),k]=-t.T@h[i]
    V[sl(7),k]=np.einsum('aij,ij->a',T.conj(),t@A-A@t)/3
s=np.linalg.svd(M,compute_uv=False);sv=np.linalg.svd(V,compute_uv=False);rank=int(sum(s>1e-8));gr=int(sum(sv>1e-8))
assert rank==36 and gr==66 and np.max(abs(M@V))<1e-10
# real canonically normalized fields z=(u+i v)/sqrt2; scalar quadratic V_F=|M dz|^2, D linear dD=sqrt2 Re(V^dag dz_real)
F=M.conj().T@M;Freal=np.block([[F.real,-F.imag],[F.imag,F.real]])
B=np.r_[V.real,V.imag].T*np.sqrt(2)
K=Freal+B.T@B
e=np.linalg.eigvalsh(K)
# generic D flat stationary vacuum gives 66 real Goldstone directions and 168 complex massless directions.
assert sum(e>1e-8)==2*rank+gr
assert sum(e<-1e-8)==0
# F_A at h aligned is m A + sum lambda_ij <hbar_i,T h_j>. Orthogonal to A.
Q=np.array([np.einsum('i,aij,j->a',u,T,v) for u in h for v in h]).T
portal_rank=int(np.linalg.matrix_rank(Q));orth=float(np.max(abs(a@Q)))
assert portal_rank==4 and orth<1e-12
# All renormalizable A terms in E6 are quadratic times singlets, and Hbar A H; no cubic adjoint invariant.
# Matter-parity assumption excludes M-A-Hbar. A mass term coefficient and 2x2 portal coefficients must all vanish at this alignment.
vals=[]
for v in e[e>1e-8]:
    if vals and abs(vals[-1][0]-v)<1e-7:vals[-1][1]+=1
    else:vals.append([float(v),1])
out=dict(chiral_fields=int(n),F_rank=rank,F_null=int(n-rank),broken_gauge=gr,physical_massless_chiral=int(n-rank-gr),scalar_positive=int(sum(e>1e-8)),scalar_zero=int(sum(abs(e)<1e-8)),scalar_negative=int(sum(e<-1e-8)),mass_squared_levels=vals,gauge_goldstone_error=float(np.max(abs(M@V))),portal_rank=portal_rank,portal_orthogonality=orth,scope='Small restricted SUSY superpotential at aligned SM stabilizer branch. Full canonical real F/D Hessian; 168 massless chiral tangent directions after Higgs mechanism (not necessarily integrable moduli). At this alignment every renormalizable adjoint mass and Higgs portal coefficient forced zero by F_A since A orthogonal to four independent portal vectors. Other VEVs, extra reps, nonrenormalizable or quantum terms not excluded.')
print(json.dumps(out),flush=True)
(Path(__file__).resolve().parent.parent/'data'/'toe_20261201_susy_full_vacuum_hessian.json').write_text(json.dumps(out,indent=2)+'\n')
