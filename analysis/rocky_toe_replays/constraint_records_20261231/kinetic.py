import itertools as it, sympy as s, numpy as np, json
from collections import defaultdict
from math import factorial
g=s.eye(3)-s.ones(3)/4
edges=[v for v in it.product(range(2),repeat=3) if any(v)]
idx={e:i for i,e in enumerate(edges)}
local_edges=list(it.combinations(range(4),2))
T=s.Matrix([[-1,-1,-1],[1,0,0],[0,1,0],[0,0,1]])
K=defaultdict(lambda: s.zeros(7))
for perm in it.permutations(range(3)):
    pos=[s.zeros(3,1)]
    for i in perm:
        pos.append(pos[-1]+s.eye(3)[:,i])
    A=s.Matrix.hstack(*pos[1:])
    G=A.T*g*A
    inv=G.inv()
    Q=T*inv*T.T
    info=[]
    for i,j in local_edges:
        v=pos[j]-pos[i]
        info.append((idx[tuple(v)],pos[i], (v.T*g*v)[0]))
    # Derivative Gram from independent squared length x_j
    for j,(u,v) in enumerate(local_edges):
        dX=s.zeros(4);dX[u,v]=dX[v,u]=1
        dG=s.Matrix(3,3,lambda a,b:(dX[0,a+1]+dX[0,b+1]-dX[a+1,b+1])/2)
        dQ=-T*inv*dG*inv*T.T
        for i,(p,q) in enumerate(local_edges):
            a,b=[t for t in range(4) if t not in (p,q)]
            ei,ai,li=info[i];ej,aj,lj=info[j]
            assert Q[a,a]*Q[b,b]-Q[a,b]**2==4*li
            # Hessian full integrated scalar curvature R=2 sum_e l_e deficit_e
            val=-(dQ[a,b]-Q[a,b]/2*(dQ[a,a]/Q[a,a]+dQ[b,b]/Q[b,b]))/(2*li)
            K[tuple(aj-ai)][ei,ej]+=val
for t,M in K.items():
    assert M==K[tuple(-x for x in t)].T
# Exact polynomial convolution verifies vertex displacement gauge identity.
coeff=defaultdict(lambda:s.zeros(7,3))
for i,e in enumerate(edges):
    row=2*s.Matrix([e])*g
    for t,sign in [(e,1),((0,0,0),-1)]:
        for u,M in K.items():
            coeff[tuple(a+b for a,b in zip(t,u))]+=sign*M[:,i]*row
assert all(M==s.zeros(7,3) for M in coeff.values())
K0=sum(K.values(),s.zeros(7))
assert K0.rank()==1
# homogeneous metric projection row q=e^T h e. Off-diagonals are independent h_ij
L=s.Matrix([[e[0]**2,e[1]**2,e[2]**2,2*e[0]*e[1],2*e[0]*e[2],2*e[1]*e[2]] for e in edges])
assert K0*L==s.zeros(7,6)
# Exact gauge-fixing determinants.
z=s.symbols('x y z')
H=sum((M*s.prod(z[i]**int(t[i]) for i in range(3)) for t,M in K.items()),s.zeros(7))
determinants={}
for fixed in [[0,1,3],[3,5,4],[0,3,5]]:
    remain=[i for i in range(7) if i not in fixed]
    B=H.extract(remain,remain)
    active=[s.prod(z[r]**edges[i][r] for r in range(3)) for i in fixed]
    expected=s.prod((a-1)**2/a for a in active)
    assert s.cancel(B.det(method='domain-ge')-expected)==0
    determinants[str(fixed)]=str(s.factor(expected))
corner=H.subs(dict.fromkeys(z,-1))
assert corner.eigenvals()=={-8:1,-4:2,0:3,2:1}
# Vertex curvature allocation: R_v = sum incident edge length times deficit.
length2=[(s.Matrix([e])*g*s.Matrix(e))[0] for e in edges]
phase=[s.prod(z[i]**e[i] for i in range(3)) for e in edges]
c=s.Matrix([l*(1+p) for l,p in zip(length2,phase)])
cc=c.subs(dict(zip(z,[1/t for t in z])),simultaneous=True).T
scalar_expected=sum((s.Rational(3,2) if sum(e) in (1,3) else s.Rational(1,2))*(2-p-1/p) for e,p in zip(edges,phase))
assert s.expand((cc*H*c)[0]-scalar_expected)==0

from collections import defaultdict
aidx=[edges.index(tuple(1 if j==i else 0 for j in range(3))) for i in range(3)]
# polynomial dictionary representation of r=Hc
r=(H*c).applyfunc(s.expand)
def poly(f):
 d={}
 for term in s.Add.make_args(s.expand(f)):
  powers=term.as_powers_dict()
  t=tuple(int(powers.get(x,0)) for x in z)
  val=term/s.prod(x**j for x,j in zip(z,t))
  d[t]=d.get(t,0)+val
 return {t:s.Rational(a) for t,a in d.items() if a}
def add(a,b):
 d=defaultdict(lambda:0,a)
 for t,c in b.items(): d[t]+=c
 return {t:c for t,c in d.items() if c}
def mult(a,b):
 d=defaultdict(lambda:0)
 for t,c in a.items():
  for u,f in b.items(): d[tuple(x+y for x,y in zip(t,u))]+=c*f
 return {t:c for t,c in d.items() if c}
def scale(a,b): return {t:c*b for t,c in a.items() if c*b}
def shift(a,t): return {tuple(x+y for x,y in zip(u,t)):c for u,c in a.items()}
rp=list(map(poly,r))
# condition using product of coordinate differences
diff=[poly(x-1) for x in z]
all3=poly(s.prod(x-1 for x in z))
other=[poly(s.prod(z[j]-1 for j in range(3) if j!=i)) for i in range(3)]
def cond(v):
 out={}
 for i,e in enumerate(edges):
  if i in aidx: continue
  p=mult(v[i],all3)
  for j in range(3):
   if e[j]: p=add(p,scale(mult(v[aidx[j]],mult(other[j],poly(phase[i]-1))),-1))
  for t,c in p.items(): out[(i,t)]=c
 return out
def search(R):
 basis=[]
 for i in range(7):
  for j in range(i,7):
   ei=np.array(edges[i]); ej=np.array(edges[j])
   if R==0: ts={tuple(e) for e in [np.zeros(3,int),ei,-ej,ei-ej]}
   else:
    ts=set(tuple(t) for t in it.product(range(-R,R+1),repeat=3) if all(abs(t[q]-(ei[q]-ej[q])/2)<=R+.0001 for q in range(3)))
   done=set()
   for t in sorted(ts):
    if t in done: continue
    tt=tuple(int(ei[k]-ej[k]-t[k]) for k in range(3))
    assert tt in ts
    done.update([t,tt]); terms=set([(i,j,t),(i,j,tt),(j,i,tuple(-v for v in t)),(j,i,tuple(-v for v in tt))])
    basis.append(sorted(terms))
 cols=[]
 for b in basis:
  v=[{} for i in range(7)]
  for i,j,t in b: v[i]=add(v[i],shift(rp[j],t))
  cols.append(cond(v))
 keys=sorted(set().union(*[set(c) for c in cols]))
 A=s.Matrix([[c.get(k,0) for c in cols] for k in keys])

 N=A.nullspace()

 # analyze M(1) map rank
 def mat(v):
  M=s.zeros(7)
  for a,b in zip(v,basis):
   for i,j,t in b: M[i,j]+=a
  return M
 images=[mat(v) for v in N]
 V=s.Matrix.hstack(*[m.reshape(49,1) for m in images]) if N else s.zeros(49,0)

 return basis,A,N,V,images

# Endpoint-only inversion-symmetric Laurent search.
b,A,N,V,ims=search(0)
assert A.shape==(262,56) and len(N)==19 and V.rank()==1
index=next(i for i,m in enumerate(ims) if m!=s.zeros(7))
u=s.Matrix([1,1,-1,1,-1,-1,1])
T=L.row_join(u); invT=T.inv()
M0=ims[index]; Mc=invT*M0*invT.T
def bh(i):
 m=s.zeros(3); a,b0=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)][i]
 m[a,b0]=m[b0,a]=1
 return m
gn=g.inv()
Bmetric=s.Matrix(6,6,lambda i,j:s.trace(gn*bh(i)*gn*bh(j))-s.trace(gn*bh(i))*s.trace(gn*bh(j)))
Dmetric=4*Bmetric.inv()
Meff=Mc[:6,:6]-Mc[:6,6]*Mc[6,:6]/Mc[6,6]
ratio=s.cancel(Meff[0,0]/Dmetric[0,0])
assert ratio==s.Rational(12,7) and Meff==ratio*Dmetric
# Least Euclidean coefficient-norm choice within the exact affine kernel,
# followed by normalization to the continuum unit-speed convention.
W=s.Matrix.hstack(*N); b0=s.Matrix(N[index])
Z=s.Matrix.hstack(*V.nullspace())
W0=W*Z
best=(b0-W0*(W0.T*W0).inv()*W0.T*b0)/ratio
assert A*best==s.zeros(A.rows,1)
AA=M0/(4*ratio)
BB=s.zeros(7)
for i in range(7):
 for j in range(i,7):
  vv={tuple(int(x) for x in t):a for a,bb in zip(best,b) for ii,jj,t in bb if (ii,jj)==(i,j)}
  BB[i,j]=BB[j,i]=AA[i,j]-vv[tuple(-x for x in edges[j])]
# Verify entire Laurent representation M=S* A S + D* B D, not just M(1).
Mr=s.zeros(7)
for a,bb in zip(best,b):
 for i,j,t in bb:
  Mr[i,j]+=a*s.prod(z[q]**int(t[q]) for q in range(3))
S=s.diag(*[1+1/p for p in phase]); Ss=s.diag(*[1+p for p in phase])
D=s.diag(*[1-1/p for p in phase]); Ds=s.diag(*[1-p for p in phase])
assert (Mr-Ss*AA*S-Ds*BB*D).applyfunc(s.expand)==s.zeros(7)
assert Mr.subs(dict.fromkeys(z,1))==M0/ratio
l=s.Matrix(length2);EE=s.Matrix(edges)
Q1=s.Matrix.hstack(*l.T.nullspace());Q2=s.Matrix.hstack(*EE.T.nullspace())
matA=Q1.T*AA*Q1;matB=Q2.T*BB*Q2
minorsA=[matA[:j,:j].det() for j in range(1,7)]
minorsB=[matB[:j,:j].det() for j in range(1,5)]
assert minorsA==list(map(s.Rational,["1","32/27","7/9","29/36","5/6","4/9"]))
assert minorsB==list(map(s.Rational,["4/3","5/3","2","4/3"]))
# The gauge scalar can always set l^T S p=0 since c^* H c>0.
# These positive minors certify the exact reduced positivity globally.
optical_gap2=2*(u.T*(M0/ratio)*u)[0]
assert optical_gap2==s.Rational(64,3)
# Optional wider-range search; endpoint itself already solves the task.
b1,A1,N1,V1,ims1=search(1)
assert A1.shape==(844,245) and len(N1)==59 and V1.rank()==2
# Numerical physical dispersion and constraints, independent of symbolic rank.
arr={}
for a,bb in zip(best,b):
 for i,j,t in bb:
  tt=tuple(int(x) for x in t)
  if tt not in arr:arr[tt]=np.zeros((7,7))
  arr[tt][i,j]+=float(a)
harr={tuple(int(x) for x in t):np.array(M,dtype=float) for t,M in K.items()}
g_np=np.array(g,dtype=float)
E=np.array(edges,dtype=float)
l2=np.array(length2,dtype=float)
def evaluate(k):
 HH=sum(M*np.exp(1j*np.dot(k,t)) for t,M in harr.items())
 MM=sum(M*np.exp(1j*np.dot(k,t)) for t,M in arr.items())
 GG=(2*(E@g_np))*(np.exp(1j*E@k)-1)[:,None]
 hh=HH@(l2*(1+np.exp(1j*E@k)))
 U,sv,_=np.linalg.svd(np.column_stack([GG,hh]),full_matrices=True)
 assert sv[-1]>1e-12
 Vv=U[:,4:]
 Mred=Vv.conj().T@MM@Vv
 Rred=-Vv.conj().T@HH@Vv
 assert np.linalg.eigvalsh(Mred)[0]>0 and np.linalg.eigvalsh(Rred)[0]>0
 w=np.sort(np.linalg.eigvals(Mred@Rred).real)
 return np.linalg.eigvalsh(Mred)[0],w,np.linalg.norm(Vv.conj().T@MM@hh)
minimum=999; worst=None; residual=0.
checked=0
for kk in it.product(range(12),repeat=3):
 k=2*np.pi*np.array(kk)/12
 if not np.any(k):continue
 val,w,rr=evaluate(k)
 if val<minimum:minimum=float(val);worst=kk
 residual=max(residual,float(rr));checked+=1
dispersion=[]
for v in [[1,0,0],[1,1,0],[1,2,3],[-1,2,-3]]:
 for eps in [.1,.05,.025,.0125]:
  k=np.array(v)*eps/np.linalg.norm(v)
  val,w,rr=evaluate(k)
  cone=w[:2]/(k@np.linalg.inv(g_np)@k)
  if eps==.0125:assert np.max(abs(cone-1))<3e-5 and abs(w[2]-float(optical_gap2))<.0002
  dispersion.append(dict(direction=v,epsilon=eps,acoustic_squared_ratios=cone.tolist(),optical_squared=float(w[2])))
def matstrings(M):return [[str(M[i,j]) for j in range(M.cols)] for i in range(M.rows)]
out=dict(endpoint_equations=list(A.shape),endpoint_nullity=len(N),endpoint_M0_image_rank=V.rank(),
 midpoint_range_one_equations=list(A1.shape),midpoint_range_one_nullity=len(N1),midpoint_range_one_M0_image_rank=V1.rank(),
 endpoint_kinetic_A=matstrings(AA),endpoint_kinetic_B=matstrings(BB),
 coefficients=[str(x) for x in best],continuum_DeWitt_before_calibration=str(ratio),
 normalized_DeWitt_match=True,optical_gap_squared=str(optical_gap2),
 positive_A_minors=list(map(str,minorsA)),positive_B_minors=list(map(str,minorsB)),
 global_positivity_by_scalar_gauge=True,momentum_mesh=checked,mesh_reduced_min_kinetic_eigenvalue=minimum,mesh_minimizer_index=worst,
 mesh_constraint_max_residual=residual,dispersion=dispersion,all_assertions_passed=True)
print(json.dumps(out,indent=2))
