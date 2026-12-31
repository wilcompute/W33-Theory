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

# Exact bivariate inversion-even correction.
DiffW=W-W.subs(dict(zip(z,w)),simultaneous=True)
Xi=g.inv()*DiffW/2  # physical H=-C+K
varr=s.Matrix([t-1/t for t in phasew])
raw=s.Matrix([4*(p-t) for p,t in zip(phase,phasew)])
cmp=(raw - s.diag(*[1-p for p in phasezw])*Udif - s.diag(*[1+p for p in phasezw])*Vdif + s.diag(*[1+p for p in phasezw])*EE*DiffW).applyfunc(s.expand)
assert cmp==s.zeros(7,1)
wts=[s.Rational(3,8) if sum(e) in (1,3) else s.Rational(1,8) for e in edges]
v0=s.Rational(1,2)
assert EE.T*s.diag(*wts)*EE==v0*g.inv()
# Define derivatives for finite real torus, with shift T_e f(x)=f(x+e).
E=np.array(edges,dtype=int); Af=np.array(AA,float); Bf=np.array(BB,float)
gf=np.array(g,float); gn=np.linalg.inv(gf); weights=np.array(wts,float)
vol=.5
Ax=(1,2,3)
def tr(arr,t):
 return np.roll(arr,tuple(-int(x) for x in t),axis=tuple(range(arr.ndim-3,arr.ndim)))
def mul(A,p):return np.einsum('ij,jxyz->ixyz',A,p)
def cvec(N):
 return np.array([float(l)*(N+tr(N,e)) for l,e in zip(length2,E)])
def Hvec(C):
 return sum(mul(np.array(M,float),tr(C,t)) for t,M in K.items())
def SD(p):
 pe=np.array([tr(p[i],-e) for i,e in enumerate(E)])
 return p+pe,p-pe
def uv(p):
 Sp,Dp=SD(p)
 return mul(Af,Sp),mul(Bf,Dp)
def lapse_fields(N):
 u,v=uv(Hvec(cvec(N)))
 w=v[aidx]-np.array([tr(N,e)-tr(N,-e) for e in E[aidx]])
 return u,v,w
def currents(phi,pi):
 J=np.array([(pi+tr(pi,e))*(phi-tr(phi,e)) for e in E])
 Jm=np.array([tr(J[i],-e) for i,e in enumerate(E)])
 return J,Jm
def bracket_raw(N,M,phi,pi):
 J,Jm=currents(phi,pi)
 return sum(weights[i]/(2*vol)*np.sum((M*tr(N,e)-N*tr(M,e))*J[i]) for i,e in enumerate(E))
def gradV(N,phi):
 out=np.zeros_like(phi)
 for i,e in enumerate(E):
  flux=weights[i]/2*(N+tr(N,e))*(phi-tr(phi,e))
  out+=flux-tr(flux,-e)
 return out
def bracket_correct(N,M,phi,pi):
 uN,vN,wN=lapse_fields(N);uM,vM,wM=lapse_fields(M)
 J,Jm=currents(phi,pi)
 a=weights[:,None,None,None]/(8*vol)
 cross=np.sum(a*((N*uM-M*uN)*(J-Jm)+(N*vM-M*vN)*(J+Jm)))
 xi=np.einsum('ab,bxyz->axyz',gn,M*wN-N*wM)/2
 Dm=-np.sum(weights[:,None,None,None]/(4*vol)*np.einsum('ia,ab,bxyz->ixyz',E,gf,xi)*(J+Jm))
 raw=bracket_raw(N,M,phi,pi)
 brute=np.sum((M*gradV(N,phi)-N*gradV(M,phi))*pi)/vol
 return raw,cross,Dm,brute,xi
def mix_energy(N,pg,phi,pi):
 u,v=uv(pg);J,Jm=currents(phi,pi)
 return float(np.sum(N*weights[:,None,None,None]/(8*vol)*(u*(J-Jm)+v*(J+Jm))))
def inversion(a):return np.take(np.take(np.take(a,(-np.arange(a.shape[-3]))%a.shape[-3],axis=-3),(-np.arange(a.shape[-2]))%a.shape[-2],axis=-2),(-np.arange(a.shape[-1]))%a.shape[-1],axis=-1)
def invertp(p):return np.array([tr(inversion(p[i]),e) for i,e in enumerate(E)])
# inversion p'_e(x)=p_e(-x-e) => tr(inversion(p),e).
rng=np.random.default_rng(20261231)
max_closure=0.;max_raw=0.;max_inversion=0.;max_time=0.;max_fd=0.;test_count=0
for Lbox in [3,4,5]:
 for _ in range(12):
  N,M,phi,pi=[rng.standard_normal((Lbox,)*3) for a in range(4)]
  pg=rng.standard_normal((7,Lbox,Lbox,Lbox))
  a,b,c,brute,xi=bracket_correct(N,M,phi,pi)
  max_raw=max(max_raw,abs(a-brute))
  max_closure=max(max_closure,abs(a+b-c))
  val=mix_energy(N,pg,phi,pi)
  max_inversion=max(max_inversion,abs(val-mix_energy(inversion(N),invertp(pg),inversion(phi),inversion(pi))))
  max_time=max(max_time,abs(val-mix_energy(N,-pg,phi,-pi)))
  # exact central difference in pg along -r(N) and -r(M), independent contraction check
  eps=.001
  rN=Hvec(cvec(N));rM=Hvec(cvec(M))
  cross_fd=(mix_energy(M,pg-eps*rN,phi,pi)-mix_energy(M,pg+eps*rN,phi,pi)-mix_energy(N,pg-eps*rM,phi,pi)+mix_energy(N,pg+eps*rM,phi,pi))/(2*eps)
  max_fd=max(max_fd,abs(cross_fd-b))
  test_count+=1
assert max_closure<1e-9 and max_raw<1e-9 and max_inversion<1e-9 and max_time<1e-9 and max_fd<1e-8
# The exact preceding zero-shift obstruction witness is now repaired.
Lbox=4
phi=np.zeros((Lbox,)*3);pi=np.zeros_like(phi)
phi[0,0,1]=1;pi[0,0,0]=1
xx=np.indices([Lbox]*3)
before=after=target=correction=0.;xisum=np.zeros((3,Lbox,Lbox,Lbox))
witness=[((0,0,1),s.Rational(85,137)),((0,1,0),s.Rational(85,137)),((0,1,1),s.Rational(-392,137)),((1,0,0),s.Integer(1))]
for q,cc in witness:
 ph=np.pi/2*np.tensordot(np.array(q),xx,axes=1)
 a,b,c,br,xi=bracket_correct(np.cos(ph),np.sin(ph),phi,pi)
 before+=float(cc)*a;after+=float(cc)*(a+b);target+=float(cc)*c;correction+=float(cc)*b;xisum+=float(cc)*xi
assert abs(before-float(s.Rational(-921,1096)))<1e-12 and abs(after)<1e-12 and np.max(abs(xisum))<1e-12
# Next mixed spatial-normal bracket obstruction at constant xi and phi=0.
xi0=s.Matrix([0,0,1])
lambda_sym=sum(w/(2*v0)*(s.Matrix([e])*g*xi0)[0]*(p-1/p) for w,e,p in zip(wts,edges,phase))
dlam=s.diff(lambda_sym,z[2])*z[2]
assert dlam.subs(dict.fromkeys(z,1))==1
assert dlam.subs(dict(zip(z,[1,1,-1])))==-1
# r(k) vanishes through first order about zero momentum.
assert r.subs(dict.fromkeys(z,1))==s.zeros(7,1)
for var in z:assert r.diff(var).subs(dict.fromkeys(z,1))==s.zeros(7,1)
# The difference of matter pi-pi bracket coefficients has a first derivative, not O(k^2):
# use exp(ik) via formal Laurent t; s=1 versus s=(1,1,-1).
t=s.symbols('t')
a0=lambda_sym.subs(dict(zip(z,[1,1,t])))
a1=lambda_sym.subs(dict(zip(z,[1,1,-t])))
assert s.diff(a0-a1,t).subs(t,1)==2
N=np.zeros((4,4,4));N[0,0,0]=1
xic=np.array(xi0,dtype=float).reshape(3)
vals=[]
for sign in [1,-1]:
 pi=np.zeros_like(N);pi[0,0,0]=1;pi[0,0,1]=sign
 Lpi=sum(weights[i]/(2*vol)*(e@gf@xic)*(tr(pi,e)-tr(pi,-e)) for i,e in enumerate(E))
 vals.append(-np.sum(N*pi*Lpi)/vol)
assert np.allclose(vals,[-9/16,9/16])
out=dict(all_symbolic_laurent_identities=True,arbitrary_lapse_tests=test_count,
 real_space_bracket_closure_max_residual=max_closure,raw_independent_gradient_max_residual=max_raw,
 mix_inversion_max_residual=max_inversion,mix_time_reversal_max_residual=max_time,mixed_bracket_fd_max_residual=max_fd,
 previous_zero_shift_witness_before=before,previous_zero_shift_witness_correction=correction,
 previous_zero_shift_witness_after=after,previous_zero_shift_max_residual=float(np.max(abs(xisum))),
 next_bracket_opposite_sign_pi_values=vals,
 normalized_constant_shift_lambda_derivative_at_zero="1",normalized_constant_shift_lambda_derivative_at_pi="-1",
 r_and_first_derivatives_at_zero="exact zero",difference_of_pi_pair_coefficients_linear_order="2 (formal Laurent derivative); finite-range cubic correction O(k^2)",
 all_assertions_passed=True)
print(json.dumps(out,indent=2))
