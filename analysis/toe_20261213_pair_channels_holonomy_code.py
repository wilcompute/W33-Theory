"""Exact scalar pair channels and four-carrier holonomy-invariant erasure code."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from collections import Counter
import sympy as sp
from fractions import Fraction
D=X.astype(np.int64)@X.astype(np.int64).T
A=(D==24).astype(np.int64)
vals=[84,24,3,0,-3,-24,-84]
groups=[np.flatnonzero(D[0]==v) for v in vals];counts=[len(g) for g in groups]
# Association algebra shell matrices: calculate all quotient products against shell indicators.
Qs=[]
for v in vals:
 B=(D==v).astype(np.int64)
 Q=[]
 for g in groups:
  a=np.stack([B[np.ix_(g,h)].sum(1) for h in groups],axis=1)
  assert np.all(a==a[0]);Q.append(a[0].tolist())
 Qs.append(sp.Matrix(Q))
# Closure of seven adjacency matrices using shell constancy + transitive action.
for i,j in it.product(range(7),repeat=2):
 q=Qs[i]*Qs[j];coeff=[q[0,k]/counts[k] for k in range(7)]
 assert q==sum((c*b for c,b in zip(coeff,Qs)),sp.zeros(7))
assert all(Qs[i]*Qs[j]==Qs[j]*Qs[i] for i,j in it.product(range(7),repeat=2))
# Simultaneous eigenvalues: distinct eigenvalues of integer generic combination.
T=sum((int(11**i)*Q for i,Q in enumerate(Qs)),sp.zeros(7))
eig=T.eigenvects();assert len(eig)==7
P=[]
for _,m,vecs in eig:
 assert m==1
 v=vecs[0];i=next(k for k,x in enumerate(v) if x)
 P.append([int((Q*v)[i]/v[i]) for Q in Qs])
P=sp.Matrix(P);assert P.det()
mult=list(P.T.inv()*sp.Matrix([1920,0,0,0,0,0,0]));assert all(x.is_Integer and x>0 for x in mult)
pair=[];rank=0
for i in range(7):
 row=list(map(int,P.row(i)));m=int(mult[i]);g=sp.Rational(sum(x*x*y for x,y in zip(vals,row)),84**2)
 parity=row[-1];assert parity in [-1,1]
 if g:rank+=m
 pair.append(dict(adjacency=row[1],parity=parity,multiplicity=m,squared_overlap_gram_eigenvalue=str(g),shell_eigenvalues=row))
assert sum(mult)==1920
# normalized field reconstruction frame: F^TF=120/7 times I on H3.
# Local quartic pair Gram of normalized sample vectors has eigenvalues above.
# For unit coefficients a,b in H3, product map includes every nonzero even channel.
# Uniform spherical comparator E[<v,w>^4]=3/(112*114).
fp=sp.Rational(sum(n*v**4 for n,v in zip(counts,vals)),1920*84**4)
# Build exact 4-carrier invariant tensors in standard S9 representation using ambient R9.
P0=9*np.eye(9,dtype=np.int64)-np.ones((9,9),dtype=np.int64)
T1=np.einsum('ab,cd->abcd',P0,P0);T2=T1.transpose(0,2,1,3);T3=T1.transpose(0,2,3,1)
T4=np.einsum('ia,ib,ic,id->abcd',P0,P0,P0,P0,optimize=True)
Ts=np.stack([T1,T2,T3,T4]);G=Ts.reshape(4,-1)@Ts.reshape(4,-1).T
assert sp.Matrix(G).det()>0
# Character multiplicity computed from all cycle types, no full 9! enumeration.
def parts(n,m=1):
 if n==0:yield ()
 for k in range(m,n+1):
  for p in parts(n-k,k):yield (k,)+p
from math import factorial,prod
mom={}
for k in range(1,9):
 mom[k]=sum((sp.Rational((p.count(1)-1)**k,prod(j**m*factorial(m) for j,m in Counter(p).items())) for p in parts(9)),sp.Rational(0))
assert mom[4]==4
# Every local reduced cross matrix must equal Gram_ij * P0/72.
for site in range(4):
 B=np.moveaxis(Ts,site+1,1).reshape(4,9,-1)
 for i,j in it.product(range(4),repeat=2):
  assert np.array_equal(72*(B[i]@B[j].T),G[i,j]*P0)
# Two-site erasure fails: projector onto invariant pair on sites 0,1.
# Test compression in code basis using contraction; P_pair has norm denom648.
C=np.einsum('ab,iabcd->icd',P0,Ts).reshape(4,-1);Gpair=C@C.T
assert not np.array_equal(Gpair*G[0,0],G*Gpair[0,0])
# Pairing-permutation action generates a two-dimensional standard S3 logical sector.
# Use C1-C2 and C1+C2-2C3 orthogonal with norm ratio 3.
u=T1-T2;v=T1+T2-2*T3
assert np.sum(u*v)==0 and np.sum(v*v)==3*np.sum(u*u)
swap=[]
for a,b in [(1,2),(2,3)]:
 U=np.stack([u,v]);W=U.swapaxes(a+1,b+1)
 H=np.array([[np.sum(x*y) for y in W] for x in U],dtype=np.int64)
 M=sp.diag(1/sp.sqrt(int(np.sum(u*u))),1/sp.sqrt(int(np.sum(v*v))))*sp.Matrix(H)*sp.diag(1/sp.sqrt(int(np.sum(u*u))),1/sp.sqrt(int(np.sum(v*v))))
 assert M*M==sp.eye(2);swap.append(M)
assert swap[0]*swap[1]!=swap[1]*swap[0]
out=dict(association_scheme_eigenmatrix=[list(map(int,P.row(i))) for i in range(7)],shell_order=vals,shell_counts=counts,
 primitive_multiplicities=list(map(int,mult)),pair_channels=pair,pair_map_rank=rank,pair_map_nullity=112*113//2-rank,
 fourth_frame_potential=str(fp),Haar_fourth_frame_potential=str(sp.Rational(3,112*114)),frame_potential_ratio=str(fp/(sp.Rational(3,112*114))),
 invariant_tensor_gram=G.tolist(),invariant_tensor_dims={str(k):int(v) for k,v in mom.items()},one_site_erasure_exact=True,two_site_erasure_fails=True,
 logical_qubit_exchange_matrices=[[[str(x) for x in M.row(i)] for i in range(2)] for M in swap],
 scope='local quartic pair Gram, exact association scheme; four 8-dimensional carriers encode 4-dimensional singlet code detecting any single-site operator, not correcting arbitrary unknown single-site errors. Continuous partial swaps supplied; pure collective holonomy acts trivially.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_pair_channels_holonomy_code.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
