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


AA=s.Matrix([["7/24","-5/24","-1/6","-5/24","-1/6","-1/6","-5/24"],["-5/24","7/24","-1/6","-5/24","-1/6","-1/6","-5/24"],["-1/6","-1/6","2/3","-1/6","-1/3","-1/3","-1/6"],["-5/24","-5/24","-1/6","7/24","-1/6","-1/6","-5/24"],["-1/6","-1/6","-1/3","-1/6","2/3","-1/3","-1/6"],["-1/6","-1/6","-1/3","-1/6","-1/3","2/3","-1/6"],["-5/24","-5/24","-1/6","-5/24","-1/6","-1/6","7/24"]]).applyfunc(s.Rational)
BB=s.Matrix([["-61/4704","181/1568","-817/2352","181/1568","-817/2352","817/2352","-181/1568"],["181/1568","-61/4704","-817/2352","181/1568","817/2352","-817/2352","-181/1568"],["-817/2352","-817/2352","-307/1176","817/2352","0","0","-817/2352"],["181/1568","181/1568","817/2352","-61/4704","-817/2352","-817/2352","-181/1568"],["-817/2352","817/2352","0","-817/2352","-307/1176","0","-817/2352"],["817/2352","-817/2352","0","-817/2352","0","-307/1176","-817/2352"],["-181/1568","-181/1568","-817/2352","-181/1568","-817/2352","-817/2352","-61/4704"]]).applyfunc(s.Rational)
w=s.symbols('a b d')
phasew=[s.prod(w[i]**e[i] for i in range(3)) for e in edges]
phasezw=[p*q for p,q in zip(phase,phasew)]
S=s.diag(*[1+1/p for p in phase]);D=s.diag(*[1-1/p for p in phase])
U=(AA*S*r).applyfunc(s.expand);V=(BB*D*r).applyfunc(s.expand)
Udif=U-U.subs(dict(zip(z,w)),simultaneous=True)
Vdif=V-V.subs(dict(zip(z,w)),simultaneous=True)
F=(s.diag(*[1+p for p in phasezw])*Udif+s.diag(*[1-p for p in phasezw])*Vdif).applyfunc(s.expand)

# All nineteen endpoint solutions, not just the previously chosen stable member.
basis,sys,Null,Bimg,Ms=search(0)
assert len(Null)==19
EE=s.Matrix(edges)
S0=s.diag(*[1+1/p for p in phase]);D0=s.diag(*[1-1/p for p in phase])
Q0=s.Matrix([p+1/p-2 for p in phase]);R0=s.Matrix([p-1/p for p in phase])
for coeffs,M0 in zip(Null,Ms):
 a0=M0/4;b0=s.zeros(7)
 for i in range(7):
  for j in range(i,7):
   vv={tuple(int(x) for x in t):a for a,bb in zip(coeffs,basis) for ii,jj,t in bb if (ii,jj)==(i,j)}
   b0[i,j]=b0[j,i]=a0[i,j]-vv[tuple(-x for x in edges[j])]
 u0=(a0*S0*r).applyfunc(s.expand);v0=(b0*D0*r).applyfunc(s.expand)
 alpha=poly(u0[aidx[0]]).get(edges[aidx[0]],0)
 assert (u0-alpha*Q0).applyfunc(s.expand)==s.zeros(7,1)
 wa=s.Matrix([v0[j]-alpha*R0[j] for j in aidx])
 assert (v0-alpha*R0-EE*wa).applyfunc(s.expand)==s.zeros(7,1)


one=s.ones(7,1)
twow=s.Matrix([p-1/p for p in phase])
EE=s.Matrix(edges)
W=s.Matrix([V[j]-twow[j] for j in aidx])
assert (U-s.Matrix([p+1/p-2 for p in phase])).applyfunc(s.expand)==s.zeros(7,1)
assert (V-twow-EE*W).applyfunc(s.expand)==s.zeros(7,1)
xi= -g.inv()*(W-W.subs(dict(zip(z,w)),simultaneous=True))/2
Gzw=s.diag(*[2*(p-1) for p in phasezw])*EE*g
assert (F-Gzw*xi).applyfunc(s.expand)==s.zeros(7,1)
# Opposite mode lapses real sin/cos linear combinations (phase z_j=i^k_j).
rrows=[];shiftrows=[];momenta=list(it.product(range(4),repeat=3))
for kk in momenta:
 subs=dict(zip(z,[s.I**v for v in kk]))
 rrows.append([s.simplify((p-1/p).subs(subs)/(2*s.I)) for p in phase])
 shiftrows.append([s.simplify(v.subs(subs)/s.I) for v in W])
R=s.Matrix(rrows);Q=s.Matrix(shiftrows)
assert R.rank()==7 and Q.rank()==3
# An exact combination of opposite-lapse pairs with zero gravity shift but nonzero scalar currents.
rel=next(a for a in Q.T.nullspace() if R.T*a!=s.zeros(7,1))
witness=R.T*rel
assert witness==s.Matrix(list(map(s.Rational,["-307/137","-307/137","170/137","1","-170/137","-170/137","307/137"])))
assert Q.T*rel==s.zeros(3,1)
# direct real lapse test on periodic 4³, p=delta0, phi=delta_e; native v=.5 weights.
j0=next(i for i,a in enumerate(witness) if a)
Lbox=4
def calc_NM(kk):
 x=np.indices([4]*3)
 ph=np.pi/2*np.tensordot(np.asarray(kk),x,axes=1)
 NN=np.cos(ph);MM=np.sin(ph)
 phi=np.zeros((4,4,4));pi=np.zeros_like(phi)
 phi[tuple(edges[j0])]=1;pi[0,0,0]=1
 def gradV(N):
  gV=np.zeros_like(phi)
  for e in edges:
   ar=tuple(range(3)); ef=tuple(-u for u in e)
   w=.375 if sum(e) in (1,3) else .125
   dy=phi-np.roll(phi,ef,axis=ar)
   flux=w/2*(N+np.roll(N,ef,axis=ar))*dy
   gV+=flux-np.roll(flux,e,axis=ar)
  return gV
 return float(np.sum((gradV(NN)*MM-gradV(MM)*NN)*pi*2))
ans=sum(float(v)*calc_NM(kk) for kk,v in zip(momenta,rel) if v)
assert abs(ans-float(s.Rational(-921,1096)))<1e-12

# Exact seven-link continuum tensor and the cubic beginning of W correction:
wts=[s.Rational(3,8) if sum(e) in (1,3) else s.Rational(1,8) for e in edges]
assert EE.T*s.diag(*wts)*EE==g.inv()/2
for a,Wa in enumerate(W):
 for j,zz in enumerate(z):
  assert s.diff(Wa,zz).subs(dict.fromkeys(z,1))==(-2 if j==a else 0)
# W contains all seven positive binary displacements, with distinct inverse partners.
windict=[poly(v) for v in W]
allowed=set(edges)|{tuple(-v for v in e) for e in edges}
assert set().union(*[set(p) for p in windict])==allowed
wind=s.Matrix(3,7,lambda i,j:windict[i].get(edges[j],0))
assert wind.rank()==3 and all(wind[:,j]!=s.zeros(3,1) for j in range(7))
for dct in windict:
 assert all(dct.get(tuple(-x for x in t),0)==-v for t,v in dct.items())
# All endpoint pair link choices using 3 distinct spanning directions would require
# exactly 3 columns of the gravitational shift to be nonzero, contrary to all 7.
out=dict(endpoint_family_size=len(Null),all_family_bivariate_closure=True,stable_selected_solution_closure=True,
 shift_laurent_support_size=len(allowed),shift_coefficients_positive_edges=[[str(wind[i,j]) for j in range(7)] for i in range(3)],
 continuum_shift_jacobian="-2 I for W; shared metric",
 native_scalar_gradient_tensor="g^-1/2",opposite_lapse_matter_rank=R.rank(),gravity_shift_rank=Q.rank(),
 zero_shift_real_lapse_witness=[dict(quarter_turn_wavevector=list(kk),coefficient=str(v)) for kk,v in zip(momenta,rel) if v],
 witness_directional_coefficients=list(map(str,witness)),exact_zero_shift_matter_bracket="-921/1096",
 direct_bracket=ans,all_assertions_passed=True)
print(json.dumps(out,indent=2))
