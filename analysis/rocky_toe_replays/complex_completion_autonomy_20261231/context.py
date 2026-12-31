"""Complex Kneser exchange Gram and toroidal contextual edge geometry."""
import itertools as it,json,math,numpy as np
from collections import Counter
# LBPC Eq. 1, arXiv:1308.6012. Encode 0 as '.', w,w² as 'a','b'.
rows=[
['1.....','.1....','..1...','...1..','....1.','.....1'],
['1.....','..1111','.1.1ab','.11.ba','.1ab.1','.1ba1.'],
['.1....','..1111','1..1ba','1.1.ab','1.ba.1','1.ab1.'],
['..1...','.1.1ab','1..1ba','11..11','ab.1.1','ba.11.'],
['...1..','.11.ba','1.1.ab','11..11','ba1..1','ab1.1.'],
['....1.','.1ab.1','1.ba.1','ab.1.1','ba1..1','1111..'],
['.....1','.1ba1.','1.ab1.','ba.11.','ab1.1.','1111..']]
Vrt=list(range(7)); Ed=list(it.combinations(Vrt,2)); ix={e:i for i,e in enumerate(Ed)}
rays=[]
for i,j in Ed:
 a=rows[i][[k for k in Vrt if k!=i].index(j)]
 b=rows[j][[k for k in Vrt if k!=j].index(i)]
 assert a==b;rays.append(a)
# arithmetic in Z[w], w²+w+1=0. Scaling to common norm is factor 1 or 1/2.
E={'.':(0,0),'1':(1,0),'a':(0,1),'b':(-1,-1)}
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):a,b=x;c,d=y;return a*c-b*d,a*d+b*c-b*d
def cj(x):return x[0]-x[1],-x[1]
def inner(a,b):
 s=(0,0)
 for x,y in zip(a,b):s=add(s,mul(cj(E[x]),E[y]))
 return s
w=np.exp(2j*np.pi/3)
z={k:a+b*w for k,(a,b) in E.items()}
V=np.array([[z[c] for c in r]for r in rays]).T
V=V/np.linalg.norm(V,axis=0)
M=2*V.conj().T@V
for i,j in it.combinations(range(21),2):
 assert abs(abs(M[i,j])-int(not(set(Ed[i])&set(Ed[j]))))<1e-12
# each star basis, Bessel equality. Verify exact orthogonality and modulus² in cyclotomic field.
for i,j in it.product(range(21),repeat=2):
 x=inner(rays[i],rays[j]); nx=inner(rays[i],rays[i])[0];ny=inner(rays[j],rays[j])[0]
 a,b=mul(x,cj(x));assert b==0
 expect=4 if i==j else int(not(set(Ed[i])&set(Ed[j])))
 assert 4*a==nx*ny*expect
assert np.max(abs(M@M-7*M))<1e-11
# Exact Z3 phase matrix from Eisenstein arithmetic. Entries with no edge = -1.
phase=np.full((21,21),-1,dtype=int)
units3=[(1,0),(0,1),(-1,-1)]
for i,j in it.combinations(range(21),2):
 if set(Ed[i])&set(Ed[j]):continue
 x=inner(rays[i],rays[j]);den=math.isqrt(inner(rays[i],rays[i])[0]*inner(rays[j],rays[j])[0])
 assert den*den==inner(rays[i],rays[i])[0]*inner(rays[j],rays[j])[0]
 phase[i,j]=next(k for k,v in enumerate(units3) if (2*x[0],2*x[1])==(den*v[0],den*v[1]))
 phase[j,i]=(-phase[i,j])%3
def edgeperm(p):return np.array([ix[tuple(sorted((p[i],p[j])))]for i,j in Ed])
def congruent(N,target):
 P=[None]*len(N); P[0]=0; queue=[0]
 for i in queue:
  for j in np.flatnonzero(target[i]>=0):
   assert N[i,j]>=0
   v=(P[i]+int(N[i,j])-int(target[i,j]))%3
   if P[j] is None:P[j]=v;queue.append(j)
   elif P[j]!=v:return False
 return True
units=[];antis=[]
conj=np.where(phase>=0,(-phase)%3,-1)
for p in it.permutations(Vrt):
 t=edgeperm(p);N=phase[np.ix_(t,t)]
 if congruent(N,phase):units.append(p)
 if congruent(N,conj):antis.append(p)
assert set(units).isdisjoint(antis) and len(units)==len(antis)==2520
assert all(sum(p[i]>p[j]for i in range(7) for j in range(i+1,7))%2==0 for p in units)
tri=[]
for a,b,c in it.combinations(range(21),3):
 if min(phase[a,b],phase[b,c],phase[c,a])>=0:
  tri.append((a,b,c,int((phase[a,b]+phase[b,c]+phase[c,a])%3)))
assert len(tri)==105 and all(t[-1]==0 for t in tri)
def flat_subset(n):
 count=Counter();emin=10.;ranks=Counter()
 for S in it.combinations(Vrt,n):
  idx=[i for i,e in enumerate(Ed) if set(e)<=set(S)];A=M[np.ix_(idx,idx)]
  eig=np.linalg.eigvalsh(A);ranks[int(sum(eig>1e-9))]+=1;emin=min(emin,eig[0])
  N=phase[np.ix_(idx,idx)];target=np.where(N>=0,0,-1)
  balanced=congruent(N,target)
  # Z3 loop phase is real iff it is +1, hence real switching equivalent iff flat.
  count['all_positive_switchable']+=int(balanced);count['real_switchable']+=int(balanced)
 return dict(count),dict(ranks),float(emin)
# Fano STS on same seven labels, cyclic triangles {i,i+1,i+3} and mirror orientation.
F1=[tuple(sorted((i,(i+1)%7,(i+3)%7))) for i in Vrt]
F2=[tuple(sorted((i,(i-1)%7,(i-3)%7))) for i in Vrt]
assert not set(F1)&set(F2)
# Actual toroidal oriented triangulation, dual adjacency.
oriented=[(i,(i+1)%7,(i+3)%7)for i in Vrt]+[(i,(i-1)%7,(i-3)%7)for i in Vrt]
for e in Ed:
 hits=[]
 for t in oriented:
  for a,b in zip(t,t[1:]+t[:1]):
   if tuple(sorted((a,b)))==e:hits.append(1 if a<b else -1)
 assert sorted(hits)==[-1,1]
for v in Vrt:
 links=[tuple(x for x in t if x!=v)for t in oriented if v in t]
 assert len(links)==6 and all(sum(u in l for l in links)==2 for u in Vrt if u!=v)
 reached={links[0][0]}
 while True:
  r=reached|{u for l in links if set(l)&reached for u in l}
  if r==reached:break
  reached=r
 assert len(reached)==6
def tri_proj(t):
 ids=[ix[e] for e in it.combinations(t,2)];W=V[:,ids]
 assert np.max(abs(W.conj().T@W-np.eye(3)))<1e-12
 return W@W.conj().T
Ps=[[tri_proj(t) for t in F]for F in [F1,F2]]
assert all(np.max(abs(sum(P)-3.5*np.eye(6)))<1e-12 for P in Ps)
faceangles={}
for i,j in it.product(range(2),repeat=2):
 c=Counter()
 for a,b in it.product(range(7),repeat=2):
  if i==j and a==b:continue
  t,u=[F1,F2][i][a],[F1,F2][j][b]
  X,Y=Ps[i][a],Ps[j][b]
  vals=np.linalg.eigvalsh(X@Y@X)[-3:]
  # store spectrum rounded six decimals
  c[(len(set(t)&set(u)),tuple(round(float(v),7) for v in vals))]+=1
 faceangles[f'{i},{j}']=[dict(shared_vertices=k[0],squared_cosines=k[1],count=v)for k,v in sorted(c.items())]
# geometric symmetries of paired Fano systems and quantum compatibility.
def maps_pair(p):
 F=lambda B:{tuple(sorted(p[i]for i in b))for b in B}
 return {frozenset(F(F1)),frozenset(F(F2))}=={frozenset(F1),frozenset(F2)}
geom=[p for p in it.permutations(Vrt) if maps_pair(p)]
# projective ray projector span rank, and commutator closure
P=[np.outer(V[:,i],V[:,i].conj()) for i in range(21)]
basis=[]
def insert(A):
 a=np.concatenate([A.real.ravel(),A.imag.ravel()])
 for q in basis:a-=np.dot(a,q)*q
 norm=np.linalg.norm(a)
 if norm>1e-9:basis.append(a/norm);return True
 return False
for A in P:insert(A-np.eye(6)/6)
initial=len(basis)
def mat(a):return (a[:36]+1j*a[36:]).reshape(6,6)
i=0
while i<len(basis):
 A=mat(basis[i])
 for b in basis[:i]:B=mat(b);insert(1j*(A@B-B@A))
 i+=1
assert len(basis)==35
# Face-pair Lie algebra: exact finite-field rank lower bound; exact cyclotomic
# symplectic form upper bound.  Work in rational complex arithmetic for invariance.
import sympy as sy
W=sy.symbols('w'); ww=(-1+sy.I*sy.sqrt(3))/2
# Eisenstein symbolic polynomial reductions, no float input
def red(x):return sy.rem(sy.expand(x),W**2+W+1,W)
def matred(A):return A.applyfunc(red)
def cp(A):return A.applyfunc(lambda x:red(x.subs(W,-1-W))).T
vv=[]
for r in rays:
 nx=inner(r,r)[0];vec=sy.Matrix([E[c][0]+E[c][1]*W for c in r])
 vv.append(matred(vec*cp(vec)/nx))
Jraw=[]
for t in F1:
 u=next(u for u in F2 if not set(t)&set(u))
 R=2*sum((vv[ix[e]]for e in it.combinations(t,2)),sy.zeros(6))-sy.eye(6)
 S=2*sum((vv[ix[e]]for e in it.combinations(u,2)),sy.zeros(6))-sy.eye(6)
 U=matred(R*S)
 assert matred(U*U-U+sy.eye(6))==sy.zeros(6)
 Jraw.append(matred((-sy.Rational(2,3))*(1+2*W)*(U-sy.eye(6)/2)))
# 1/(i sqrt3)=-(1+2w)/3.  Integer form from invariant symplectic test.
Omega=sy.Matrix([[0,1,-W,-W**2,-1,0],[-1,0,-W,W**2,0,-1],
[W,W,0,0,W,-W], [W**2,-W**2,0,0,-W**2,-W**2],
[1,0,-W,W**2,0,1],[0,1,W,W**2,-1,0]])
assert Omega.T==-Omega and matred(cp(Omega)*Omega)==4*sy.eye(6)
for i,J in enumerate(Jraw):
 assert matred(J*J)==sy.eye(6) and matred(cp(J)-J)==sy.zeros(6)
 assert matred(J.T*Omega+Omega*J)==sy.zeros(6)
 for j,K in enumerate(Jraw):assert red(sy.trace(J*K))== (6 if i==j else -sy.Rational(2,3))
# Modular commutator closure gives exact rational-field lower bound.
def modrank(prime):
 root=next(x for x in range(2,prime) if (x*x+x+1)%prime==0)
 def conv(z):
  r=sy.Rational(z.subs(W,root));return int(r.p)*pow(int(r.q),-1,prime)%prime
 mats=[np.array([conv(z)for z in J],dtype=np.int64).reshape(6,6)for J in Jraw]
 B={};L=[]
 def push(M):
  a=M.ravel().copy()%prime
  for k,b in B.items():a=(a-a[k]*b)%prime
  idx=np.flatnonzero(a)
  if not len(idx):return
  k=int(idx[0]);a=a*pow(int(a[k]),-1,prime)%prime;B[k]=a;L.append(a.reshape(6,6))
 for J in mats:push(J)
 i=0
 while i<len(L):
  a=L[i]
  for b in L[:i]:push(a@b-b@a)
  i+=1
 return len(B)
modr={p:modrank(p)for p in [31,37,61]}
assert set(modr.values())=={21}
# normalized measurement transition matrix: Johnson scheme spectrum.
T=(abs(M)**2/4)*2/7
assert np.max(abs(np.sum(T,axis=1)-1))<1e-12
out=dict(exact_gram_entries=441,toroidal_euler=0,vertex_links_six_cycles=7,rank=6,gram_nonzero_eigenvalue=7,phase_triangle_census=dict(Counter(p[-1]for p in tri)),unitary_symmetries=len(units),antiunitary_symmetries=len(antis),paired_fano_geom_symmetries=len(geom),paired_fano_unitary_overlap=sum(p in units for p in geom),paired_fano_anti_overlap=sum(p in antis for p in geom),pentads=flat_subset(5),hexads=flat_subset(6),face_principal_angles=faceangles,projector_traceless_span=initial,lie_dimension=len(basis),face_pair_symplectic_rank_mod=modr,face_pair_order=6,face_pair_cube_minus_identity=True,face_pair_trace_offdiag="-1/9",transition_eig=np.round(np.linalg.eigvalsh(T),9).tolist())
print(json.dumps(out,indent=2))
