"""Native H27 on the actual Tian-Yau syzygy carrier: exact projective
commutator via determinant kernel, not just matching dimensions.
Surface automorphisms are on Sx; only specified C3 assumed on X."""
import itertools as it,numpy as np,sympy as sp
from sympy.polys.matrices import DomainMatrix
from toe_20261211_tianyau_balanced_twisted_cubic_yukawa import xx,L,f,Kf,omega,red,lines,u,v
p=19;w=7
assert pow(w,3,p)==1 and w!=1
def rref(a):
 a=np.array(a,dtype=int)%p;i=0
 for j in range(a.shape[1]):
  q=next((q for q in range(i,len(a)) if a[q,j]),None)
  if q is None:continue
  a[[i,q]]=a[[q,i]];a[i]=a[i]*pow(int(a[i,j]),-1,p)%p
  for k in range(len(a)):
   if k!=i:a[k]=(a[k]-a[k,j]*a[i])%p
  i+=1
 return a[:i]
ls=[]
for (i,j),(k,l) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
 for a,b in it.product(range(3),repeat=2):
  z=np.zeros((2,4),int);z[0,i]=-w**a;z[0,j]=1;z[1,k]=-w**b;z[1,l]=1;ls.append(rref(z))
ix={tuple(l.ravel()):i for i,l in enumerate(ls)}
G=np.array([[(-1 if i==j else 4-len(rref(np.vstack([a,b])))) for j,b in enumerate(ls)] for i,a in enumerate(ls)])
assert np.all(np.sum(G==1,axis=1)==10)
E=[0,13,18];cl=G[E].sum(0);st=[];actual=[]
for pi in it.permutations(range(4)):
 for h in it.product(range(3),repeat=3):
  ex=(0,)+h;M=np.zeros((4,4),int)
  for j,k in enumerate(pi):M[j,k]=pow(w,ex[j],p)
  perm=[ix[tuple(rref(l@M.T).ravel())] for l in ls]
  if np.array_equal(cl[perm],cl):st.append((pi,ex))
  if set(perm[i] for i in E)==set(E):actual.append((pi,ex))
assert len(st)==36 and len(actual)==4
assert sum(pi==tuple(range(4)) for pi,ex in st)==9
print('Fermat monomial stabilizer: class36, actual divisor4, diagonal subgroup9',flush=True)
# Exact projective action on U via kernel of L(x) (line O(-E) in U).
# Reconstruct from line points and certify polynomial identity modulo f.
J=L.adjugate().applyfunc(lambda x:sp.Poly(x,*xx,extension=omega).as_expr())
def subs(M,x):return M.subs(dict(zip(xx,x)),simultaneous=True).applyfunc(red)
def linevec(x):
 M=subs(J,x)
 for i in range(3):
  a=M[:,i]
  if any(a):return a
 raise AssertionError('smooth surface rank2 expected')
pts=[]
for l in lines:
 for a,b in [(1,0),(0,1),(1,1),(1,2),(2,1)]:
  pts.append([red(x.subs({u:a,v:b})) for x in l])
def get(ex):
 rows=[]
 for x in pts:
  a=linevec(x);b=linevec([red(t*omega**e) for t,e in zip(x,ex)])
  for i,j in it.combinations(range(3),2):
   row=[0]*9
   for k in range(3):row[3*i+k]=red(b[j]*a[k]);row[3*j+k]=red(-b[i]*a[k])
   rows.append(row)
  if len(rows)%30==0:
   N=DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(Kf).nullspace().to_Matrix()
   if N.rows==1:break
 assert N.rows==1
 A=sp.Matrix(3,3,list(N));assert red(A.det())!=0
 A=A.applyfunc(lambda x:red(x/next(t for t in A if t)))
 JJ=J.subs(dict(zip(xx,[x*omega**e for x,e in zip(xx,ex)])),simultaneous=True)
 # All nine pairs of adjugate columns are projectively collinear on S.
 F=sp.Poly(f,*xx,extension=omega)
 for i,j in it.product(range(3),repeat=2):
  for q in (A*J[:,i]).cross(JJ[:,j]):
   assert sp.Poly(q,*xx,extension=omega).rem(F).is_zero
 return A
# Polynomial remainder certifies exact char0 on dense domain, extends
# everywhere on S because blowdown map is basepoint-free.
Z=get((0,0,1,2));X=get((0,1,0,1))
def clean(M):return M.applyfunc(red)
c=[k for k in range(3) if clean(Z*X-omega**k*X*Z)==sp.zeros(3)]
assert len(c)==1 and c[0]!=0
if c[0]==2:X=clean(X**2)
assert clean(Z*X-omega*X*Z)==sp.zeros(3)
for M in [Z,X]:
 C=clean(M**3);assert C==C[0,0]*sp.eye(3) and C[0,0]!=0
 assert red(sp.trace(M))==0
print('exact projective U matrices Z',Z.tolist(),'X',X.tolist(),flush=True)
print('commutator omega; cubes',clean(Z**3)[0,0],clean(X**3)[0,0],flush=True)
# Normalize over C (cube-root scalar, projective choice) and identify
# native operator H27 clock and shift. Exact determinant covariance
# follows from det=1 after rescaling; numerical basis is only a check.
z=np.array(Z.evalf(),complex);x=np.array(X.evalf(),complex)
z/=np.linalg.det(z)**(1/3);x/=np.linalg.det(x)**(1/3)
e,V=np.linalg.eig(z);i=np.argmin(abs(e-1));v0=V[:,i]
B=np.column_stack([v0,x@v0,x@x@v0])
W=np.exp(2j*np.pi/3);clock=np.diag([1,W,W**2]);shift=np.roll(np.eye(3),1,axis=0)
assert np.linalg.norm(z@B-B@clock)<1e-8 and np.linalg.norm(x@B-B@shift)<1e-8
# Unique alternating determinant tensor; native clock-shift alone has
# 3 invariant tensors on U^3, so geometry is extra selection data.
T=np.zeros((3,3,3),int)
for a in it.permutations(range(3)):T[a]=(-1)**sum(i>j for i,j in it.combinations(a,2))
assert np.allclose(np.einsum('ia,jb,kc,abc->ijk',clock,clock,clock,T),T)
assert np.array_equal(np.einsum('ia,jb,kc,abc->ijk',shift,shift,shift,T),T)
# H27 regular address center acts freely, not scalar; this bridge is to
# operator copy only. Surface automorphisms need not lift to CY bilinear.
print('PASS exact surface projective H27 on actual U, native clock-shift intertwiner, alternating cubic invariant; no extension of full H27 to X asserted')
