"""Exact Pin connection spectrum from integer Krylov polynomials and CRT trace moments."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from scipy.sparse import csr_matrix
from scipy.linalg import eigh_tridiagonal
from sympy import Matrix, nextprime, Poly, symbols, factor
from sympy.ntheory.modular import crt
from math import prod,isqrt
from fractions import Fraction
I2=np.eye(2,dtype=complex);px=np.array([[0,1],[1,0]],complex);py=np.array([[0,-1j],[1j,0]],complex);pz=np.diag([1,-1]).astype(complex)
def kron(xs):
 a=np.ones((1,1),complex)
 for x in xs:a=np.kron(a,x)
 return a
G=[kron([pz]*j+[a]+[I2]*(3-j)) for j in range(4) for a in (px,py)]+[kron([pz]*4)]
K=[g@sum(G) for g in G]
ri,vi=np.where(~fixed);wi=perms[ri,vi];sg=X[vi,ri].astype(np.int64)
S=[csr_matrix((sg*R[ri,j],(vi,wi)),shape=(1920,1920)) for j in range(9)]
assert all((s+s.T).nnz==0 for s in S)
# Integer realification of sqrt(162) A_spin.
M=[np.block([[g.real,-g.imag],[g.imag,g.real]]).astype(np.int64) for g in K]
def op(v,p=None):
 out=sum((s@v)@m.T for s,m in zip(S,M))
 return out if p is None else out%p
# H is real symmetric; A^2 has nonnegative real eigenvalues.
e=np.zeros((1920,32),dtype=np.int64);e[0,0]=1
def sq(v,p=None):return op(op(v,p),p)
# BM on localized moments over a prime, then independently verify vector relation.
def bm(seq,p):
 C=[1];B=[1];L=0;shift=1;b=1
 for n in range(len(seq)):
  d=(seq[n]+sum(C[i]*seq[n-i] for i in range(1,L+1)))%p
  if not d:shift+=1;continue
  T=C[:];coef=d*pow(b,-1,p)%p
  C += [0]*max(0,len(B)+shift-len(C))
  for i,v in enumerate(B):C[i+shift]=(C[i+shift]-coef*v)%p
  if 2*L<=n:L=n+1-L;B=T;b=d;shift=1
  else:shift+=1
 return C[:L+1]
def moments(p,n):
 v=e.copy();r=[]
 for k in range(n):r.append(int(v[0,0]));v=sq(v,p)
 return r
p=1000003; seq=moments(p,100);C=bm(seq,p);L=len(C)-1
assert 2*L<100
print('degree H squared',L,'modular polynomial',C,flush=True)
# Eigenvalue bound H^2 <= 162*84^2; monic coefficients bounded by binomial(L,k)*B^k.
from math import comb
bound=max(comb(L,k)*(162*84**2)**k for k in range(L+1))
primes=[p];cols=[C];mod=p
while mod<=2*bound:
 p=int(nextprime(p));c=bm(moments(p,2*L+5),p);assert len(c)==L+1
 primes.append(p);cols.append(c);mod*=p
co=[int(crt(primes,[c[k] for c in cols],symmetric=True)[0]) for k in range(L+1)]
z=symbols('z');poly=Poly.from_list(co,z);print('polynomial',factor(poly.as_expr()),flush=True)
# Exact integer annihilator: component norm bound via H^2 spectral bound.
# Horner evaluation has norm <= sum |c_k| B^(L-k).
B=162*84**2;annbound=sum(abs(c)*B**(L-k) for k,c in enumerate(co))
mod=1;verified=[];p=1000033
while mod<=2*annbound:
 v=e.copy()
 for c in co[1:]:v=(sq(v,p)+(c%p)*e)%p
 assert not v.any()
 verified.append(p);mod*=p;p=int(nextprime(p))
annmod=mod
assert annmod>2*annbound
# Stabilizer reflections generate all Clifford generators (simplex differences span V);
# their complex representation irreducible, so the complex group orbit of e spans all.
# Realification polynomial vanishes on complex-linear orbit and i times it.
# Exact trace moments from diagonal local trace; stabilizer Schur implies diagonal scalar.
mom_bound=B**(L-1);mod=1;ps=[];ms=[];p=1000033
while mod<=2*mom_bound:
 ps.append(p);ms.append(moments(p,L));mod*=p;p=int(nextprime(p))
mm=[int(crt(ps,[r[k] for r in ms],symmetric=True)[0]) for k in range(L)]
# H^2 roots might include algebraic factors. Characteristic polynomial multiplicities
# via Newton sums for each irreducible factor, no numeric eigenvalue guessing.
fac=poly.factor_list()[1];assert all(m==1 for f,m in fac)
def powersums(f,n):
 d=f.degree();cc=f.all_coeffs();r=[d]
 for k in range(1,n):
  r.append(-sum(cc[j]*r[k-j] for j in range(1,min(k-1,d)+1))-(k*cc[k] if k<=d else cc[d]*r[k-d]))
 return r
# correct recurrence for k>d: all j=1..d included in sum, no additional term
def powersums(f,n):
 d=f.degree();cc=f.all_coeffs();r=[d]
 for k in range(1,n):
  r.append(-sum(cc[j]*r[k-j] for j in range(1,min(k-1,d)+1))-(k*cc[k] if k<=d else 0))
 return r
V=Matrix.hstack(*(Matrix(powersums(f,L)) for f,m in fac));mul=list(V.gauss_jordan_solve(Matrix([30720*x for x in mm]))[0])
assert all(x.is_Integer and x>0 for x in mul) and sum(f.degree()*m for (f,_),m in zip(fac,mul))==30720
rows=[]
for (f,_),m in zip(fac,mul):
 roots=[float(x) for x in f.nroots(maxsteps=200)]
 assert min(roots)>=0
 rows.append(dict(factor=str(f.as_expr()),multiplicity_per_squared_root=int(m),squared_eigenvalues=roots,adjacency_abs=[float(np.sqrt(x/162)) for x in roots]))
out=dict(integer_squared_polynomial=str(poly.as_expr()),factors=rows,dimension=30720,annihilator_primes=verified,annihilator_CRT_modulus=str(annmod),annihilator_component_bound=str(annbound),moment_CRT_modulus=str(mod),moments=list(map(str,mm)),max_abs_adjacency=max(max(r['adjacency_abs']) for r in rows),scope='Exact polynomial and multiplicities, numerical root displays. Antipodal symmetry splits each nonzero squared multiplicity equally between signs; internal connection not physical spacetime.')
out['laplacian_gap']=84-out['max_abs_adjacency']
print(json.dumps(out,indent=2),flush=True)
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_pin_exact_spectrum.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
