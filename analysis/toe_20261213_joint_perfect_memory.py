"""Joint spatial-temporal perfect quadratic action and exact memory obstruction."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text().split('\nI9=')[0])
from scipy.sparse import csr_matrix
from scipy.linalg import eigh
import json,sympy as sp
n=len(X);r,v=np.where(~fixed);w=perms[r,v];A=csr_matrix((np.ones(len(v),int),(v,w)),shape=(n,n))
# Exact frequency-dependent boundary operator after eliminating adjacent vertices.
I=[0,int(A.indices[A.indptr[0]])];B=np.array([i for i in range(n) if i not in I])
C=-A[I,:][:,B].toarray();K=85*np.eye(2)-A[I,:][:,I].toarray()
assert np.array_equal(K,np.array([[85,-1],[-1,85]]))
# Memory weights on symmetric and antisymmetric internal modes.
plus=C[0]+C[1];minus=C[0]-C[1]
assert plus@minus==0 and plus@plus>0 and minus@minus>0
# Each endpoint has83 remaining neighbors, and18 common neighbors.
assert int(C[0]@C[1])==18
assert int(plus@plus)==202 and int(minus@minus)==130
# exact boundary kernel = L_BB+omega²I - pp^T/[2(omega²+84)] - mm^T/[2(omega²+86)]
rows=[]
for omega in [0,.1,1,4,10]:
 corr=C.T@np.linalg.solve(K+omega**2*np.eye(2),C)
 spectral=np.outer(plus,plus)/(2*(omega**2+84))+np.outer(minus,minus)/(2*(omega**2+86))
 assert np.max(abs(corr-spectral))<1e-12
 # exact operator-norm error of instantaneous static Schur complement
 err=max(101*omega**2/(84*(84+omega**2)),65*omega**2/(86*(86+omega**2)))
 rows.append(dict(omega=omega,static_approx_operator_error=err))
# Native induced connected 16-node cluster, exact Euclidean transfer kernel.
nb=A.indices[A.indptr[0]:A.indptr[1]];sites=np.r_[0,nb[:15]]
AA=A[sites,:][:,sites].toarray();L=np.diag(AA.sum(1)+1)-AA
ev,V=eigh(L);om=np.sqrt(ev);m=len(sites)
def kernel(t):
 a=(V*(om/np.tanh(om*t)))@V.T
 b=(V*(om/np.sinh(om*t)))@V.T
 return np.block([[a,-b],[-b,a]])
def schur(K,I):
 B=[j for j in range(len(K)) if j not in I]
 return K[np.ix_(B,B)]-K[np.ix_(B,I)]@np.linalg.solve(K[np.ix_(I,I)],K[np.ix_(I,B)]),float(np.linalg.slogdet(K[np.ix_(I,I)])[1])
rng=np.random.default_rng(228);a,b=rng.normal(size=(2,m));T=1.1
res=[]
for t in [.18,.35,.6,.91]:
 H=np.zeros((3*m,3*m));H[:2*m,:2*m]+=kernel(t);H[m:,m:]+=kernel(T-t)
 whole,ld=schur(H,list(range(m,2*m)))
 assert np.max(abs(whole-kernel(T)))<1e-12
 # Eliminate a spatial subset at intermediate clock, then remaining sites.
 part=[m+i for i in [0,2,4,6,8,10,12,14]]
 first,l1=schur(H,part);rest,l2=schur(first,list(range(m,m+8)))
 assert np.max(abs(rest-whole))<1e-12 and abs(l1+l2-ld)<1e-12
 q=V@((np.sinh(om*(T-t))*(V.T@a)+np.sinh(om*t)*(V.T@b))/np.sinh(om*T))
 qdot=V@((-om*np.cosh(om*(T-t))*(V.T@a)+om*np.cosh(om*t)*(V.T@b))/np.sinh(om*T))
 z=np.r_[a,q,b];energy=.5*z@H@z;target=.5*np.r_[a,b]@kernel(T)@np.r_[a,b]
 assert abs(energy-target)<1e-11
 stiff=H[m:2*m,m:2*m];J=np.column_stack([np.eye(m),-qdot])
 HH=J.T@stiff@J;null=np.r_[qdot,1.]
 assert np.linalg.norm(HH@null)<1e-11
 # exact Gaussian prefactors obey semigroup, check log det of offdiag blocks.
 def logpref(t):return .5*np.sum(np.log(om/np.sinh(om*t)))-m/2*np.log(2*np.pi)
 lp=logpref(t)+logpref(T-t)+m/2*np.log(2*np.pi)-ld/2
 assert abs(lp-logpref(T))<1e-12
 res.append(dict(clock=t,action_error=float(abs(energy-target)),joint_schur_error=float(np.max(abs(rest-whole))),clock_null_residual=float(np.linalg.norm(HH@null)),normalized_kernel_prefactor_error=float(abs(lp-logpref(T)))))
out=dict(native_two_eliminated_mode_squared_frequencies=[84,86],boundary_memory_residue_eigenvalues=[101,65],
 memory_kernel='-pp^T exp(-sqrt84 |t|)/(4 sqrt84) -mm^T exp(-sqrt86 |t|)/(4 sqrt86)',
 instantaneous_static_error_rows=rows,cluster_vertices=sites.tolist(),joint_space_time_refinement=res,
 scope='Exact Euclidean quadratic perfect propagator on supplied connected native cluster; determinant and intermediate clock null direction preserved by spatial elimination. Exact full native two-site frequency-dependent Schur kernel proves temporal memory and need for two auxiliary modes to realize it as finite oscillator model. Not graph-changing ADM gravity or derivation of two helicities.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_joint_perfect_memory.json').write_text(json.dumps(out,indent=2))
