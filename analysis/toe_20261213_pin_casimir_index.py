"""Full Pin central-Casimir resolution of the zero-mode index."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_pin_exact_spectrum.py').read_text(encoding='utf-8').split('p=1000003; seq=')[0])
from collections import Counter
import sympy as sp
# Positive root lines chosen lexicographically; this is a positive system.
# Conventional Pin action on K-vector via i Gamma(a), with square -1.
# Central element Omega=-2*(sum lifts)^2 = B^2/9, B=sum P_a Gamma(a).
nr,nv=perms.shape
r0=np.repeat(np.arange(nr),nv);v0=np.tile(np.arange(nv),nr);w0=perms.ravel()
C=[csr_matrix((R[r0,j],(v0,w0)),shape=(1920,1920)) for j in range(9)]
GG=[np.block([[g.real,-g.imag],[g.imag,g.real]]).astype(np.int64) for g in G]
def B(v,p):return sum((a@v)@g.T for a,g in zip(C,GG))%p
def B2(v,p):return B(B(v,p),p)
J=np.array([seen[(-v).tobytes()] for v in X]);p=1000003
rng=np.random.default_rng(132);w=rng.integers(0,p,(1920,32),dtype=np.int64)
assert np.array_equal(B2(op(w,p),p),op(B2(w,p),p))
assert np.array_equal(B2(w[J],p),B2(w,p)[J])
# Test covariance under all nine group generators explicitly.
genvec=[]
for i in range(8):
 a=np.zeros(9,int);a[i]=3;a[i+1]=-3;genvec.append(a)
a=-np.ones(9,int);a[:3]=2;genvec.append(a)
for (pp,ss),a in zip(globals()['G'] if False else [],genvec):pass
for a in genvec:
 pp,ss=action(a);perm=np.array([seen[(v[pp]*ss).tobytes()] for v in X])
 g=sum(int(x)*M for x,M in zip(a,GG))
 def U(v):return (v[perm]@g.T)%p
 assert np.array_equal(B2(U(w),p),U(B2(w,p)))
# Scalar moments for Casimir polynomial. Exact Hermitian B² bound.
def cm(p,n):
 v=e.copy();r=[]
 for k in range(n):r.append(int(v[0,0]));v=B2(v,p)
 return r
C0=bm(cm(p,70),p);L=len(C0)-1;assert 2*L<70
print('Casimir degree',L,flush=True)
from math import comb
bound=max(comb(L,k)*(120**2*18)**k for k in range(L+1))
ps=[p];cs=[C0];mod=p
while mod<=2*bound:
 p=int(nextprime(p));c=bm(cm(p,2*L+4),p);assert len(c)==L+1
 ps.append(p);cs.append(c);mod*=p
co=[int(crt(ps,[x[k] for x in cs],symmetric=True)[0]) for k in range(L+1)]
z=sp.symbols('z');poly=sp.Poly.from_list(co,z)
fac=poly.factor_list()[1];assert all(f.degree()==1 and m==1 for f,m in fac)
roots=sorted(int(-f.all_coeffs()[1]) for f,m in fac);print('Casimir roots',roots,flush=True)
assert all(x>=0 for x in roots)
# Exact annihilator on seed via bounded CRT and transitive group.
Bmax=120**2*18;annbound=sum(abs(c)*Bmax**(L-k) for k,c in enumerate(co))
p=1000033;mod=1;pv=[]
while mod<=2*annbound:
 v=e.copy()
 for c in co[1:]:v=(B2(v,p)+(c%p)*e)%p
 assert not v.any();pv.append(p);mod*=p;p=int(nextprime(p))
# Mixed trace with parity and D² bands. Local moment = trace/(1920*16).
Droots=[0,23328,58320]
mom_bound=2*Bmax**(L-1)*(162*84**2)**2
p=1000033;mod=1;pr=[];mr=[]
while mod<=2*mom_bound:
 v=e.copy();rows=[]
 for k in range(L):
  w=v.copy();r=[]
  for l in range(3):
   r.append([int(w[0,0]),int(w[J[0],0])]);w=sq(w,p)
  rows.append(r);v=B2(v,p)
 mr.append(rows);pr.append(p);mod*=p;p=int(nextprime(p))
V=sp.Matrix([[x**k for x in roots] for k in range(L)])
W=sp.Matrix([[x**k for x in Droots] for k in range(3)])
counts=[]
for sign in [1,-1]:
 M0=sp.Matrix(L,3,lambda k,l:15360*int(crt(pr,[(r[k][l][0]+sign*r[k][l][1])%q for r,q in zip(mr,pr)],symmetric=True)[0]))
 NN=V.inv()*M0*W.T.inv()
 print('joint sign',sign,NN,flush=True)
 assert all(x.is_Integer and x>=0 for x in NN) and sum(NN)==15360
 counts.append(np.array(NN,dtype=int))
assert list(counts[0].sum(0))==[8416,5600,1344] and list(counts[1].sum(0))==[8416,5600,1344]
# On each Casimir block J-odd operators are rectangular. Exact lower bound.
index=counts[0][:,0]-counts[1][:,0]
bound0=int(sum(abs(index)))
out=dict(casimir_integer_roots=roots,casimir_physical_normalization='Omega=B^2/9',
 annihilator_primes=pv,annihilator_component_bound=str(annbound),squared_D_integer_roots=Droots,
 parity_plus_joint_counts=counts[0].tolist(),parity_minus_joint_counts=counts[1].tolist(),
 zero_band_equivariant_casimir_indices=index.tolist(),protected_modes_lower_bound=bound0,
 full_kernel_protected=(bound0==16832),scope='exact Casimir-resolved index from full Pin-Weyl equivariance and J-oddness; if disjoint support all zero modes protected, not necessarily full individual irrep labels. Covariance and commutation checked mod prime; centrality also follows from standard Pin Casimir theorem.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_pin_casimir_index.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
