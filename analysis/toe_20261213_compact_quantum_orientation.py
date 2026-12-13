"""A3/D5 lattice complement, exact gluing, continuum compactification and quantum orientation."""
from pathlib import Path
import itertools as it, json, numpy as np, sympy as sp
from collections import Counter
from scipy.sparse import csr_matrix, kron, eye, diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigvalsh
from sympy.matrices.normalforms import smith_normal_form,hermite_normal_form
from sympy.polys.domains import ZZ
R=[]
for i,j in it.permutations(range(9),2):
 v=np.zeros(9,int);v[i]=3;v[j]=-3;R.append(v)
for s in it.combinations(range(9),3):
 v=-np.ones(9,int);v[list(s)]=2;R.extend([v,-v])
R=np.array(R)
T=np.zeros((3,9),int);T[:,:4]=[[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
proj=R@T.T
hist=Counter(int(x) for x in np.sum(proj**2,axis=1))
assert hist=={0:40,27:128,36:60,72:12}
# Orthogonal lattice intersection: D5 basis from last-five differences and
# first-four equal coordinate. Coordinates in units of integer roots R/3.
D=np.zeros((9,5),int)
for i in range(4):D[4+i,i]=3;D[8,i]=-3
D[:,4]=-1;D[8,4]+=9
A=np.zeros((9,3),int)
for i in range(3):A[i,i]=3;A[3,i]=-3
G=sp.Matrix(D.T@D)/9;H=sp.Matrix(A.T@A)/9
assert G.det()==H.det()==4 and np.all(D.T@A==0)
assert list(smith_normal_form(G,domain=ZZ).diagonal())==[1,1,1,1,4]
assert list(smith_normal_form(H,domain=ZZ).diagonal())==[1,1,4]
HR=hermite_normal_form(sp.Matrix(R[:,:8].T.tolist()))
AD=sp.Matrix(np.column_stack([A,D])[:8].tolist())
S=smith_normal_form(HR.inv()*AD,domain=ZZ)
assert sorted(abs(x) for x in S.diagonal())==[1]*7+[4]
# exact D5 roots generated from basis; root system 40, connected.
vert=R[np.sum(proj**2,axis=1)==0]
assert len(vert)==40
assert all(all(x.is_Integer for x in sp.Matrix(D.tolist()).gauss_jordan_solve(sp.Matrix(v.tolist()))[0]) for v in vert)
# Four gluing sectors from fractional A3 projection class. 
# q_A=3/4 for spinors, q_A=1 for vector, q_D complements.
GG=H.inv()*sp.Matrix(A.T@R.T)/9
glue=Counter(tuple(sp.frac(x) for x in GG[:,i]) for i in range(240))
assert sorted(glue.values())==[52,60,64,64]
# Reciprocal D5 lattice: D5* = Z^5 union (Z+1/2)^5 in standard basis.
# This is equivalent to the exact Gram G^-1, checked via shell enumeration.
Gi=np.array(G.inv(),float)
z=np.array(list(it.product(range(-3,4),repeat=5)),int)
q=np.rint(4*np.einsum('ni,ij,nj->n',z,Gi,z)).astype(int)
assert min(q[q>0])==4 and np.sum(q==4)==10 and np.sum(q==5)==32
# heat trace on R3 times compact 3 L D5. Let x=4pi² D t/(9L²).
# Compact trace factor sum exp(-x|p|²) over p in D5*.
zz=np.arange(-64,65,dtype=float)
def heat(x):
 aa=zz**2;bb=(zz+.5)**2
 A0=np.exp(-x*aa);B0=np.exp(-x*bb)
 a=A0.sum();b=B0.sum()
 ap=aa@A0;bp=bb@B0
 return float(3+10*x*(a**4*ap+b**4*bp)/(a**5+b**5))
heatrows=[dict(x=x,spectral_dimension=heat(x)) for x in [.02,.05,.1,.25,.5,1,2,3,4,6,8,12,20]]
assert abs(heat(.02)-8)<1e-10 and abs(heat(20)-3)<1e-5
# Orientational quantum mechanics: 126 four-label projectors.
sub=list(it.combinations(range(9),4));N=len(sub);assert N==126
P=[]
for s in sub:
 v=np.zeros(9);v[list(s)]=1;P.append(np.diag(v)-np.outer(v,v)/4)
P=np.array(P);over=np.array([[len(set(s)&set(t)) for t in sub] for s in sub])
K=8*over+over**2
assert np.max(abs(np.einsum('aij,bij->ab',P,P)-K/16))<1e-12
assert np.max(abs(P.mean(0)-3/8*(np.eye(9)-np.ones((9,9))/9)))<1e-12
ev=np.linalg.eigvalsh(K/16)
mult=Counter(str(sp.Rational(float(x)).limit_denominator(10000)) for x in ev)
assert np.linalg.matrix_rank(K)==36
J=(over==3).astype(int);assert np.all(J.sum(0)==20)
lev=np.linalg.eigvalsh(20*np.eye(N)-J)
assert Counter(np.rint(lev).astype(int))=={0:1,9:8,16:27,21:48,24:42}
# Two-cell quantum orientation: aligned minima, local Johnson tunneling.
# H=3I - tr(P_s P_t) - g(A tensor I+I tensor A).
off=kron(csr_matrix(J),eye(N))+kron(eye(N),csr_matrix(J))
diag=3-K.ravel()/16
rows=[]
for g in [.01,.004,.002,.0005]:
 HH=diags(diag)-g*off
 e,u=eigsh(HH,k=9,which='SA',tol=1e-10)
 ix=np.argsort(e);e=e[ix];u=u[:,ix]
 prob=abs(u[:,0].reshape(N,N))**2
 assert max(abs(prob.sum(0)-1/N))<1e-7
 gap=e[1]-e[0]
 rows.append(dict(gamma_over_J=g,ground_energy=float(e[0]),gap=float(gap),gap_over_gamma_squared=float(gap/g**2),aligned_probability=float(np.trace(prob)),mean_overlap=float(np.sum(prob*K/16))))
print(rows,flush=True)
assert abs(rows[-1]['gap_over_gamma_squared']-96/5)<.5
out=dict(horizontal_A3_Gram=np.array(H,int).tolist(),vertical_D5_Gram=np.array(G,int).tolist(),intersection_determinants=[4,4],glue_index=4,glue_group='Z4',
 root_projected_norm_squared_counts={str(sp.Rational(k,36)):v for k,v in hist.items()},root_glue_sector_counts=sorted(glue.values()),
 dual_D5_min_norm_squared=1,dual_D5_first_shell_count=10,dual_D5_second_shell_norm_squared='5/4',dual_D5_second_shell_count=32,
 first_continuum_KK_gap_squared='4*pi^2/(9 L^2) times c^2',compactified_spectral_dimension=heatrows,
 orientation_count=N,orientation_Gram_spectrum=dict(mult),orientation_Laplacian_spectrum={str(k):int(v) for k,v in Counter(np.rint(lev).astype(int)).items()},
 classical_alignment_gap='15/16 J',two_cell_second_order_gap='96/5 Gamma^2/J',two_cell_quantum_results=rows,
 scope='Exact orthogonal A3/D5 sublattices and glue; compactification is supplied, heat kernel uses continuum acoustic approximation (large L). Two-cell Hamiltonian supplied; symmetric finite ground state averages rank3 projectors to rank8 covariance, no spontaneous dimension selection at finite size.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_compact_quantum_orientation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
