"""Local CSS scale circuit, coupled mobile charge, independent gauge cone, non-Clifford RG, noisy Bell gadget."""
import itertools as it, math, json, sys
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
import sympy as s
# 1. Explicit elementary local Koszul reduction for z blocking.
g,Z,F=s.symbols('g Z F')
A=s.Matrix([[-g,0,Z],[1,-g,0],[0,1,-g]])
U=s.eye(3);V=s.eye(3);ops=[]
def row(i,j,c):
 A[i,:]=A[i,:]+c*A[j,:];U[i,:]=U[i,:]+c*U[j,:];ops.append(['row_add',i,j,str(c)])
def col(i,j,c):
 A[:,i]=A[:,i]+c*A[:,j];V[:,i]=V[:,i]+c*V[:,j];ops.append(['col_add',i,j,str(c)])
def swap(i,j):
 A.row_swap(i,j);U.row_swap(i,j);ops.append(['row_swap',i,j])
swap(0,1);row(1,0,g);col(1,0,g);swap(1,2);row(2,1,g*g);col(2,1,g)
G0=s.Matrix([[-g,0,Z],[1,-g,0],[0,1,-g]])
diag=s.diag(1,1,Z-g**3)
assert s.simplify(U*G0*V-diag)==s.zeros(3)
assert U.det()==V.det()==1
I=s.eye(3);O=s.zeros(3)
R=s.diag(V.inv(),U);d2=(F*I).col_join(G0);d1=(-G0).row_join(F*I)
assert s.simplify(R*d2*V-(F*I).col_join(diag))==s.zeros(6,3)
assert s.simplify(U*d1*R.inv()-(-diag).row_join(F*I))==s.zeros(3,6)
# Contract the unit branches; operations are elementary physical shears.
T=s.eye(6)
for j in [0,1]:T[j,3+j]=-F
assert T*(F*I).col_join(diag)==s.diag(0,0,F).col_join(diag)
assert (-diag).row_join(F*I)*T.inv()==(-diag).row_join(s.diag(0,0,F))
# Direct finite ring verifier: fine check complex, coarse equivalent after actual local basis transformations.
def rank(A):
 A=np.asarray(A,dtype=np.int64).copy()%3;r=0
 for j in range(A.shape[1]):
  ix=np.flatnonzero(A[r:,j])
  if not len(ix):continue
  k=r+ix[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  if r+1<len(A):A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%3
  r+=1
  if r==len(A):break
 return r
def shift(shape,axis,k=1):
 N=math.prod(shape);return np.eye(N,dtype=np.int64)[np.roll(np.arange(N).reshape(shape),k,axis=axis).ravel()]
def eye(shape):return np.eye(math.prod(shape),dtype=np.int64)
def block_reduce(shape,axis,faxis,g0,other):
 # order residue then coarse site, and express polynomial coefficient on coarse sites
 N=math.prod(shape);M=N//3;new=list(shape);new[axis]//=3
 inds=np.arange(N).reshape(shape)
 ids=np.concatenate([np.take(inds,np.arange(r,shape[axis],3),axis=axis).ravel() for r in range(3)])
 g1=g0[np.ix_(ids[:M],ids[:M])]%3;F1=other[np.ix_(ids[:M],ids[:M])]%3
 I=np.eye(M,dtype=np.int64);O=0*I;Z1=shift(new,axis);g2=g1@g1%3
 A=np.block([[-g1,O,Z1],[I,-g1,O],[O,I,-g1]])%3
 assert np.array_equal((faxis-g0)[np.ix_(ids,ids)]%3,A)
 U=np.block([[O,I,O],[O,O,I],[I,g1,g2]])%3
 V=np.block([[I,g1,g2],[O,I,g1],[O,O,I]])%3
 Ui=np.block([[-g1,-g2,I],[I,O,O],[O,I,O]])%3
 Vi=np.block([[I,-g1,O],[O,I,-g1],[O,O,I]])%3
 I3=np.eye(3*M,dtype=np.int64)
 assert np.array_equal(U@Ui%3,I3) and np.array_equal(V@Vi%3,I3)
 Zc=(Z1-g2@g1)%3;D=np.block([[I,O,O],[O,I,O],[O,O,Zc]])
 assert np.array_equal(U@A@V%3,D)
 F0=np.kron(np.eye(3,dtype=np.int64),F1)
 assert np.array_equal(other[np.ix_(ids,ids)]%3,F0)
 # physical basis R = diag(V^-1,U), its inverse, then contract two unit branches.
 R=np.block([[Vi,0*Vi],[0*U,U]])
 Ri=np.block([[V,0*V],[0*Ui,Ui]])
 T=np.eye(6*M,dtype=np.int64);T[:2*M,3*M:5*M]=-np.kron(np.eye(2,dtype=np.int64),F1)
 Ti=(2*np.eye(6*M,dtype=np.int64)-T)%3
 d2=np.vstack([F0,A]);d1=np.column_stack([-A,F0])
 final2=T@R@d2@V%3;final1=U@d1@Ri@Ti%3
 expected=np.block([[O,O,O],[O,O,O],[O,O,F1],[I,O,O],[O,I,O],[O,O,Zc]])
 expected1=np.block([[-I,O,O,O,O,O],[O,-I,O,O,O,O],[O,O,-Zc,O,O,F1]])%3
 assert np.array_equal(final2,expected%3) and np.array_equal(final1,expected1)
 return new,F1,Zc
rg=[]
for L in [1,2]:
 shape=[3*L]*3;I=eye(shape);x=shift(shape,0);y=shift(shape,1);z=shift(shape,2)
 shape,F1,G1=block_reduce(shape,2,z,(2*I-x@x)%3,(I+x+y)%3)
 I=eye(shape);x=shift(shape,0);y=shift(shape,1);z=shift(shape,2)
 assert np.array_equal(F1,(I+x+y)%3) and np.array_equal(G1,(I+shift(shape,0,6)+z)%3)
 shape,G2,F2=block_reduce(shape,1,y,(2*I-x)%3,G1)
 I=eye(shape);y=shift(shape,1);z=shift(shape,2)
 assert np.array_equal(F2,(I+shift(shape,0,3)+y)%3) and np.array_equal(G2,(I+shift(shape,0,6)+z)%3)
 N=math.prod(shape);ids=np.concatenate([np.arange(N).reshape(shape)[r::3].ravel() for r in range(3)])
 c=[L]*3;Ic=eye(c);Fc=(Ic+shift(c,0)+shift(c,1))%3;Gc=(Ic+shift(c,0,2)+shift(c,2))%3
 assert np.array_equal(F2[np.ix_(ids,ids)],np.kron(np.eye(3,dtype=int),Fc))
 assert np.array_equal(G2[np.ix_(ids,ids)],np.kron(np.eye(3,dtype=int),Gc))
 rg.append(dict(coarse_side=L,fine_qutrits=54*L**3,active_qutrits=6*L**3,product_qutrits=48*L**3))
# 2. Coupled charge extension with fractal and mobile sector, same local Koszul code.
# F=1+x+y; H=(z-1)*(1+x^2+z). Finite quotient dimension 2L-1.
coupled=[]
for L in [3,9]:
 shape=[L]*3;I=eye(shape);x=shift(shape,0);y=shift(shape,1);z=shift(shape,2)
 F0=(I+x+y)%3;G=(I+x@x+z)%3;H=(z-I)@G%3
 r=rank(np.column_stack([F0,H]));assert L**3-r==2*L-1
 # explicit mobile charge G, nonzero mod ideal: z translation annihilates it.
 assert np.array_equal((z-I)@G%3,H)
 coupled.append(dict(L=L,quotient_dimension=L**3-r,k=2*(L**3-r),physical=2*L**3))
# Finite truncated x-1 variable: t^2=h*t, t^L=h^(L-1)t, h=1-x^2 has valuation1.
for L in [3,9,27]:
 h=np.zeros(L,dtype=int);h[1]=h[2]=2
 a=np.zeros(L,dtype=int);a[0]=1
 for j in range(L-1):a=np.convolve(a,h)[:L]%3
 assert np.flatnonzero(a).tolist()==[L-1]
# 3. Gauge topology independent of spinor and metric.
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Zp=np.diag([1,-1]);I2=np.eye(2)
sig=[X,Y,Zp];tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
gam=[np.kron(X,X),np.kron(X,Y),np.kron(X,Zp),np.kron(Y,I2),np.kron(Zp,I2)]
rng=np.random.default_rng(1214);err=lambda x:float(np.max(np.abs(x)))
def sqrtpsd(A):
 e,U=np.linalg.eigh(A);assert e.min()>-1e-12
 return (U*np.sqrt(np.maximum(e,0)))@U.conj().T
def gauge_frame(n):
 P=(np.eye(4)+sum(a*b for a,b in zip(n,gam)))/2
 e,U=np.linalg.eigh(P);return U[:,2:]
Vs=[]
for v in tet:
 e,U=np.linalg.eigh(sum(a*b for a,b in zip(v,sig))/math.sqrt(3));Vs.append(U[:,-1].conj()/math.sqrt(2))
Vs=np.array(Vs);assert err(Vs.conj().T@Vs-I2)<1e-12
metric=[]
for j in range(32):
 n=rng.normal(size=5);n/=np.linalg.norm(n);G=gauge_frame(n)
 W=np.kron(Vs,G);assert err(W.conj().T@W-np.eye(4))<1e-12
 for a in range(3):
  D=np.kron(np.diag(tet[:,a]),np.eye(4))
  assert err(W.conj().T@D@W-np.kron(sig[a]/math.sqrt(3),I2))<1e-12
 # strict POVM interior, arbitrary local velocity matrices + tilt.
 B=np.eye(3)*.3+rng.normal(size=(3,3))*.015;t=rng.normal(size=3)*.01
 H=[t[a]*I2+sum(B[a,b]*sig[b] for b in range(3)) for a in range(3)]
 effects=[(I2+sum(v[a]*H[a] for a in range(3)))/4 for v in tet]
 W0=np.vstack([sqrtpsd(A) for A in effects]);W=np.kron(W0,G)
 assert err(W.conj().T@W-np.eye(4))<1e-12
 for a in range(3):
  D=np.kron(np.diag(np.repeat(tet[:,a],2)),np.eye(4))
  assert err(W.conj().T@D@W-np.kron(H[a],I2))<1e-12
 k=rng.normal(size=3)*.0001;C=2*W@W.conj().T-np.eye(32);Q=C@np.diag(np.exp(-1j*np.repeat(tet@k,8)))
 assert err(Q.conj().T@Q-np.eye(32))<1e-12
 vals=np.sort(-np.angle(np.linalg.eigvals(Q)[np.abs(np.angle(np.linalg.eigvals(Q)))<np.pi/2]))
 target=np.repeat(np.linalg.eigvalsh(sum(k[a]*H[a] for a in range(3))),2)
 assert err(vals-target)<1e-6
 metric.append(dict(tilt=t.tolist(),metric=(B@B.T).tolist(),cone_error=err(vals-target)))
# 4. Non-Clifford transversal phase in 8-qutrit punctured affine code.
pts=np.array([p for p in it.product(range(3),repeat=2) if any(p)])
lift=lambda a:(np.asarray(a,dtype=int)+1)%3-1
phase=[]
for a,b,c in it.product(range(3),repeat=3):
 word=(a+pts@np.array([b,c]))%3
 assert int(lift(word).sum()+lift(a))%9==0
 phase.append([a,b,c,int(lift(word).sum()%9)])
Xdist=min(np.count_nonzero((a+pts@np.array([b,c]))%3) for a in [1,2] for b,c in it.product(range(3),repeat=2))
Zdist=9
for p in it.product(range(3),repeat=8):
 p=np.array(p)
 if p.sum()%3 and not (pts.T@p%3).any():Zdist=min(Zdist,np.count_nonzero(p))
assert (Xdist,Zdist)==(5,2)
# SUM closure and cubic polarization -> CCZ^2.
for a,b,c in it.product(range(3),repeat=3):
 p=lift(a+b+c)-lift(a+b)-lift(a+c)-lift(b+c)+lift(a)+lift(b)+lift(c)
 assert int(p-6*a*b*c)%9==0
# 5. Complete base teleportation circuit fault signatures: resource prep, verified cats, Bell measurement.
# model: perfect preparation of encoded INPUT; independent Pauli faults at each other prep/gate/readout.
# Track classical parity checks linearly, no false acceptance due to ideal random outcomes.
# Data resource sites 0..5; input sites 6..8. Ancillas allocated separately.
gates=[];preps=[(i,'X' if i in [0,1,3] else 'Z') for i in range(6)]
def gate(typ,c,t,a=1):gates.append((typ,c,t,a))
for c,t,a in [(1,4,1),(1,2,-1),(1,5,-1),(0,1,1),(0,2,1),(3,4,1),(3,5,1)]:gate('SUM',c,t,a)
checks=[]
for b in [0,3]:
 for typ in ['SUM','CZ']:checks.append((typ,[(b+j,1) for j in range(3)]))
checks.extend([('SUM',[(1,1),(2,-1),(4,1),(5,-1)]),('CZ',[(1,-1),(2,1),(4,1),(5,-1)])])
nextid=9;meas=[];flagrows=[]
for typ,sites in checks:
 w=len(sites);cat=list(range(nextid,nextid+w));ver=list(range(nextid+w,nextid+2*w-1));nextid+=2*w-1
 preps.extend([(i,'X' if j==0 else 'Z') for j,i in enumerate(cat)])
 preps.extend([(i,'Z') for i in ver])
 for i in cat[1:]:gate('SUM',cat[0],i)
 for i,j in zip(cat[1:],ver):gate('SUM',cat[0],j,-1);gate('SUM',i,j)
 for i,(j,a) in zip(cat,sites):gate(typ,i,j,a)
 for j in ver:flagrows.append([(j,'Z',1)]);meas.append((j,'Z'))
 flagrows.append([(j,'X',1) for j in cat]);meas.extend((j,'X') for j in cat)
for i in range(3):gate('SUM',6+i,i,-1)
meas.extend((i,'Z') for i in range(3));meas.extend((i,'X') for i in range(6,9))
flagrows.extend([[(i,'Z',1) for i in range(3)],[(i,'X',1) for i in range(6,9)]])
N=nextid
# each measured ancilla is never touched again; read all at end equivalently.
def prop(x,z,g):
 typ,c,t,a=g
 if typ=='SUM':x[t]=(x[t]+a*x[c])%3;z[c]=(z[c]-a*z[t])%3
 else:z[t]=(z[t]+a*x[c])%3;z[c]=(z[c]+a*x[t])%3
def signature(k,sites,vals,read=None):
 x=np.zeros(N,dtype=int);z=x.copy()
 for j,i in enumerate(sites):x[i],z[i]=vals[2*j:2*j+2]
 for g in gates[k:]:prop(x,z,g)
 if read:
  i,typ,a=read
  if typ=='X':z[i]=(z[i]+a)%3
  else:x[i]=(x[i]+a)%3
 fl=tuple(sum(a*(z[i] if typ=='X' else x[i]) for i,typ,a in row)%3 for row in flagrows)
 # correct physical Bell outcome shift; X^-m Z^n.
 residual=np.r_[(x[3:6]-x[:3])%3,(z[3:6]+z[6:9])%3]
 return fl,tuple(residual)
def classify(v):
 a,b=v[:3],v[3:]
 if sum(a)%3 or sum(b)%3:return 'latent_syndrome'
 if len(set(a))==len(set(b))==1:return 'harmless'
 return 'logical'
loc=[];kinds=[]
for i,typ in preps:
 # prep fault occurs before all gates; ancillas idle until used.
 loc.append([signature(0,[i],p) for p in it.product(range(3),repeat=2) if any(p)]);kinds.append('prep')
for k,(_,c,t,_) in enumerate(gates):
 loc.append([signature(k+1,[c,t],p) for p in it.product(range(3),repeat=4) if any(p)]);kinds.append('gate')
for i,typ in meas:
 loc.append([signature(len(gates),[],[],(i,typ,a)) for a in [1,2]]);kinds.append('readout')
groups=defaultdict(list);single=Counter()
for i,ls in enumerate(loc):
 for f,v in ls:
  groups[f].append((i,v))
  single['flag' if any(f) else classify(v)]+=1
assert single['logical']==0
# exact two-location outcomes with zero total flags; count others by subtraction.
pairs_total=sum(len(a)*len(b) for a,b in it.combinations(loc,2));pair=Counter();weighted=Counter()
for f,ls in groups.items():
 opp=tuple(-x%3 for x in f)
 if opp not in groups or f>opp:continue
 other=groups[opp]
 for j,(a,v) in enumerate(ls):
  for b,w in other[j+1:] if f==opp else other:
   if a==b:continue
   k=classify(tuple((x+y)%3 for x,y in zip(v,w)));pair[k]+=1
   weighted[k]+=1/(len(loc[a])*len(loc[b]))
pair['flag']=pairs_total-sum(pair.values())
# With ideal terminal syndrome, logical error starts at p^2, and coefficient weighted by uniform fault choices.
assert pair['logical']>0
out=dict(local_RG_operations=ops,finite_RG=rg,active_per_coarse_cell=6,product_per_coarse_cell=48,coupled_charge=coupled,metric_gauge_samples=metric,independent_gauge_ambient=16,independent_full_metric_ambient=32,transversal_T_code={'n':8,'k':1,'dX':int(Xdist),'dZ':int(Zdist),'phase_cases':len(phase)},teleportation={'locations':len(loc),'location_kinds':dict(Counter(kinds)),'single_faults':dict(single),'pair_faults':dict(pair),'pair_coefficients':dict(weighted),'candidate_pairs':pairs_total,'flags':len(flagrows)})

# More: all equal-energy single-hop transitions of the mobile composite G.
Gpat={(0,0):1,(2,0):1,(0,1):1};Hpat={(0,2):1,(2,1):1,(2,0):2,(0,0):2}
moves=[]
for r in {tuple(a-b for a,b in zip(p,q)) for p in Gpat for q in Hpat}:
 for c in [1,2]:
  v=Gpat.copy()
  for p,w in Hpat.items():
   q=tuple(a+b for a,b in zip(p,r));a=(v.get(q,0)+c*w)%3
   if a:v[q]=a
   else:v.pop(q,None)
  if len(v)<=3:moves.append((r,c,len(v)))
assert set(moves)=={((0,0),1,3),((0,-1),2,3)}
out['mobile_equal_energy_moves']=[list(m) for m in sorted(moves)]
# Independent ideal teleportation check, actual state vectors rather than only symplectic labels.
om=np.exp(2j*np.pi/3);Venc=np.zeros((27,3),complex)
for a,t in it.product(range(3),repeat=2):Venc[np.ravel_multi_index((t,(t+a)%3,(t-a)%3),(3,)*3),a]=1/np.sqrt(3)
Res=Venc@Venc.T/np.sqrt(3);q=np.array([1,2j,-.3+.7j]);q/=np.linalg.norm(q);data=Venc@q
allowed=0;maxerr=0
for m,n in it.product(it.product(range(3),repeat=3),repeat=2):
 v=np.zeros(27,complex)
 for a in it.product(range(3),repeat=3):
  b=tuple((i+j)%3 for i,j in zip(a,m));v+=om**(-sum(i*j for i,j in zip(a,n)))*data[np.ravel_multi_index(a,(3,)*3)]*Res[np.ravel_multi_index(b,(3,)*3)]/np.sqrt(27)
 prob=np.vdot(v,v).real
 if prob<1e-14:continue
 assert abs(prob-1/81)<1e-12;allowed+=1
 v=v.reshape((3,)*3)
 for i,w in enumerate(m):v=np.roll(v,-w,axis=i)
 v=(v*om**np.einsum('i,iabc->abc',n,np.indices((3,)*3))).ravel()
 z=np.vdot(data,v);assert abs(abs(z)-1/9)<1e-12
 maxerr=max(maxerr,err(v-z*data))
assert allowed==81 and maxerr<1e-12
out['ideal_Bell_verification']=dict(allowed=allowed,max_residual=maxerr)
# Exact access polynomials for the punctured affine code.
Xs=[(1+pts@np.array([b,c]))%3 for b,c in it.product(range(3),repeat=2)]
Zs=[np.array(p) for p in it.product(range(3),repeat=8) if sum(p)%3==1 and not (pts.T@p%3).any()]
cx=[0]*9;cz=[0]*9;joint=Counter()
for mask in range(256):
 S=np.array([(mask>>i)&1 for i in range(8)],bool);a=any(not w[~S].any() for w in Xs);b=any(not w[~S].any() for w in Zs)
 cx[S.sum()]+=a;cz[S.sum()]+=b;joint[str((bool(a),bool(b)))]+=1
r=s.symbols('r');fx=s.expand(sum(n*r**k*(1-r)**(8-k) for k,n in enumerate(cx)));fz=s.expand(sum(n*r**k*(1-r)**(8-k) for k,n in enumerate(cz)))
assert s.expand(fx+fz.subs(r,1-r)-1)==0
px=s.Poly(s.cancel((fx-r)/(r*(r-1))),r);assert px.count_roots(0,1)==1
rt=float(next(v for v in s.nroots(px) if abs(s.im(v))<1e-9 and 0<float(s.re(v))<1))
out['nonclifford_code_access']=dict(Xcounts=cx,Zcounts=cz,access_types=dict(joint),Xpolynomial=str(fx),Zpolynomial=str(fz),quantum_erasure_threshold=1-rt,one_observable_erasure_threshold=rt)
# Exact leading probabilities (denominator 6400) for two consecutive teleportation gadgets.
# First gadget must pass all flags; its residual passes as an input Pauli to the next.
oneflags=Counter();accepted=Counter()
for i,ls in enumerate(loc):
 for f,v in ls:
  k='flag' if any(f) else classify(v)
  oneflags[k]+=80//len(ls)
  if not any(f):accepted[v]+=80//len(ls)
assert sum(oneflags.values())==80*len(loc)
# Verify every accepted single fault has at most one-site residual modulo output stabilizers.
for v in accepted:
 assert min(sum((v[i]-a)%3!=0 or (v[i+3]-b)%3!=0 for i in range(3)) for a,b in it.product(range(3),repeat=2))<=1
exactpair=Counter()
for f,ls in groups.items():
 opp=tuple(-x%3 for x in f)
 if opp not in groups or f>opp:continue
 other=groups[opp]
 for j,(a,v) in enumerate(ls):
  for b,w in other[j+1:] if f==opp else other:
   if a==b:continue
   k=classify(tuple((x+y)%3 for x,y in zip(v,w)))
   exactpair[k]+=6400//(len(loc[a])*len(loc[b]))
cross=Counter()
for v,ct in accepted.items():
 # Bell SUM^-1 maps input x to -x on target, input z unchanged.
 f=(0,)*(len(flagrows)-2)+(sum(v[:3])%3,(-sum(v[3:]))%3)
 for b,w in groups.get(f,[]):
  k=classify(tuple((x+y)%3 for x,y in zip(v,w)))
  cross[k]+=ct*(80//len(loc[b]))
assert exactpair['logical']>0 and cross['logical']>0
# For two-stage accepted logical events, two faults in either gadget, or one each.
two_logical=2*exactpair['logical']+cross['logical']
# A rigorous sufficient bound for the whole base gadget followed by ideal terminal syndrome and ideal outer RG.
from fractions import Fraction
p=Fraction(54,100000)
e= len(loc)*p
u=Fraction(exactpair['logical'],6400)*p*p+math.comb(len(loc),3)*p**3
assert e+4*u<Fraction(1,12)
out['teleportation'].update(single_probability_numerators_over80=dict(oneflags),exact_pair_numerators_over6400=dict(exactpair),two_stage_cross_pair_numerators_over6400=dict(cross),two_stage_logical_coefficient=two_logical/6400,ideal_outer_certified_uniform_location_p=float(p),ideal_outer_delta_upper=float(e+4*u))


# Coupled module RG on localization where g and f are units (in particular all 3^n tori).
# u=x-1; h=1-x^2=-u*(u+2). T=t^3, t=z-1, T on constant/t summands is [[0,0],[h^2,h^3]].
Uc=s.symbols('Uc')
C=s.Matrix([[0,0,Uc],[1,0,0],[0,1,0]])
I=s.eye(3);W=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
# w basis (u^2,1,u); first remove (u+2)^2 (unit) in v, then scale v1,v2 by -(U+2).
red=lambda a:s.Poly(s.expand(a),Uc,modulus=3).as_expr()
Hc=-Uc*(Uc+2)
assert (W.T*C**2*s.diag(1,-(Uc+2),-(Uc+2))).applyfunc(red)==s.diag(1,red(Hc),red(Hc))
assert (C**3-Uc*I).applyfunc(red)==s.zeros(3)
assert ((-C*(C+2*I))**3-Hc*I).applyfunc(red)==s.zeros(3)
for L in [1,3,9,27]:
 assert (2*(3*L)-1)==(2*L-1)+4*L
out['coupled_localized_module_RG']='one coupled branch, two pure mobile, two pure fractal; k(3L)=3k(L)+4'

print(json.dumps({k:v for k,v in out.items() if k!='metric_gauge_samples'},indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
