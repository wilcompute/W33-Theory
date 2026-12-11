"""Exact ample zero-slope and integral quotient Bianchi certificate
for balanced Tian-Yau twisted-cubic triple, plus flat-character / Wilson
line mass texture audit. Uses parallel divisor construction, new exact
closed-form chamber and nonzero-cubic consequences."""
import itertools as it,numpy as np,sympy as sp
from pathlib import Path
from collections import Counter
# Only read deterministic lattice setup.
p=Path(__file__).with_name('explore_pass12882a_balanced_tianyau_bundles.py')
exec(p.read_text().split('# search balanced triples')[0])
E=sum(X['line_cls'][i] for i in [0,13,18]);R=Hcls-E
assert R@Q@R==-2 and R@Q@Hcls==0
assert max(abs(R@Q@l) for l in X['line_cls'])==1
# Same invariant class on y since action inverse. All line intersections
# positive because Jx=H+(5/6)R and Jy=cH+dR with 0<d<c.
assert np.array_equal(Y['M']@R,R)
h=sp.Matrix(Hcls.tolist());r=sp.Matrix(R.tolist());q=sp.diag(1,*[-1]*6)
dot=lambda a,b:(a.T*q*b)[0]
a=sp.Rational(1);b=sp.Rational(5,6)
hy=(3*a*a-2*b*b)/(4*b-2*a);c=hy/3
yy=2*(-3*a+4*b)*hy/3;d=sp.sqrt((3*c*c-yy)/2)
jx=a*h+b*r;jy=c*h+d*r
assert c>d>0 and min(dot(jx,sp.Matrix(l.tolist())) for l in X['line_cls'])>0
assert min(dot(jy,sp.Matrix(l.tolist())) for l in Y['line_cls'])>0
assert dot(jx,jx)>0 and dot(jy,jy)>0
L=[(2*h+r,-h),(-h+r,h),(-h-2*r,sp.zeros(7,1))]
def tri(D1,D2,D3):
 (x,y),(z,w),(u,v)=D1,D2,D3
 return dot(x,z)*dot(v,h)+dot(x,u)*dot(w,h)+dot(z,u)*dot(y,h)+dot(x,h)*dot(w,v)+dot(z,h)*dot(y,v)+dot(u,h)*dot(y,w)
assert all(sp.simplify(tri(l,(jx,jy),(jx,jy)))==0 for l in L)
print('exact ample J coefficients',a,b,c,d,'Jx²',dot(jx,jx),'Jy²',sp.simplify(dot(jy,jy)),flush=True)
# Invariant lattice is saturated; free C3 quotient H4 torsion-free
# from prior integral_bianchi_extension_obstruction certificate.
# Integral H^2 free basis descends (H²(C3,C*)=0); cover intersection
# pairing divided by3. Flat twists do not change H4 class.
divs=[(sp.Matrix(X['K'][:,i].tolist()),sp.zeros(7,1)) for i in range(3)]+[(sp.zeros(7,1),sp.Matrix(Y['K'][:,i].tolist())) for i in range(3)]
W=[sp.simplify((12*(dot(x,h)+dot(y,h))+sum(tri(l,l,(x,y)) for l in L)/2)/3) for x,y in divs]
assert W==[-6,0,0,-6,0,0]
curves=[]
for S,target in [(X,W[:3]),(Y,W[3:])]:
 vec=[tuple(map(int,S['K'].T@Q@S['line_cls'][o[0]])) for o in S['orbits']]
 # Each quotient line image has H degree1; 6 curves necessary.
 sol=next(comb for comb in it.combinations_with_replacement(range(9),6) if tuple(sum(vec[j][k] for j in comb) for k in range(3))==tuple(target))
 curves.append([S['orbits'][j][0] for j in sol])
print('integral residual quotient pairings',W,'six line images each factor, representative line indices',curves)
# Wilson order3 and standard SM gauge root census; avoid expensive
# native 128-spin calculation; same doubled E8 weights reconstructed.
R8=np.array([tuple(2*(a*np.eye(8,dtype=int)[i]+b*np.eye(8,dtype=int)[j])) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]+[v for v in it.product([-1,1],repeat=8) if np.prod(v)==1])
E6=R8[(R8[:,0]==R8[:,1])&(R8[:,1]==R8[:,2])];assert len(E6)==72
# At prime3 E6 lattice determinant3 means simple coordinate residue
# representation not faithful; enumerate actual simple-root cocharacters
# modulo3, and deduplicate their E6/27 phases only after computation.
h0=np.array([1,4,16,64,256,1024,4096,16384]);pos=[v for v in E6 if v@h0>0];ss=set(map(tuple,pos))
decomp={tuple(a+b) for a,b in it.combinations_with_replacement(pos,2)}&ss
simple=np.array([v for v in pos if tuple(v) not in decomp]);assert len(simple)==6
# Select E6 27 from mixed roots using A2 projection, ensure charge signs.
mix=R8[~np.all(R8[:,:3]==R8[:,0,None],axis=1)]
a2=lambda r:tuple(3*r[:3]-sum(r[:3]))
groups={}
for v in mix:groups.setdefault(a2(v),[]).append(v)
W27=next(np.array(v) for v in groups.values() if len(v)==27 and sorted(Counter(np.array(v)[:,:3].sum(1)).items())==[(-2,10),(1,16),(4,1)])
charge=W27[:,:3].sum(1);Yh=np.array([-2,-2,-2,3,3]);sm=E6[(E6[:,:3].sum(1)==0)&(E6[:,3:]@Yh==0)]
assert len(sm)==8
triples=[t for t in it.combinations(range(27),3) if not np.any(3*W27[list(t)].sum(0)-np.r_[np.repeat(W27[list(t),:3].sum(),3),np.zeros(5,int)])]
# E6 projected weights sum zero: first3 sum zero, last5 sum zero.
triples=[t for t in it.combinations(range(27),3) if W27[list(t),:3].sum()==0 and not np.any(W27[list(t),3:].sum(0))]
assert len(triples)==45
hist=Counter();hs=[]
for x in it.product(range(3),repeat=6):
 v=np.array(x)@simple;assert np.all(E6@v%4==0) and np.all(W27@v%4==0)
 if np.any(sm@v%12):continue
 qv=W27@v//4%3;n=sum(E6@v%12==0);hist[n]+=1;hs.append((n,qv))
print('SM-preserving order3 E6 torus cocharacters neutral roots histogram',dict(hist),'minimum',min(hist))
# For cover character eigenlabels 0,1,2 with natural determinant
# identification, choose L1/L2 base chars i,j. For a weight with
# Wilson q, family1 character i-q, family2 j-q. Nonzero exactly
# if unequal. For singlet vector masses, family matrices have zero
# diagonal (split structure). Determinant nonzero if either cyclic
# orientation survives without cancellation; coefficients +/- depend
# on alternating cup and E6 invariant. Use actual epsilon sign.
sing=int(np.flatnonzero(charge==4)[0]);pairs=[tuple(x for x in t if x!=sing) for t in triples if sing in t];assert len(pairs)==5
def eps(i,j,k):
 if len({i,j,k})<3:return 0
 return (-1)**sum(a>b for a,b in it.combinations([i,j,k],2))
def mass(q,i,j,a,b):
 # Third cover family dual Lambda²U identified with U⊗det U*;
 # pick k=-i-j (det character0), sign basis can absorb global scale.
 k=(-i-j)%3;M=np.zeros((3,3),int)
 for x,y in it.permutations(range(3),2):
  z=3-x-y;chars=[None]*3
  for slot,weight in [(x,a),(y,b),(z,sing)]:chars[slot]=([i,j,k][slot]-q[weight])%3
  # full cubic family coefficients symmetric under swapping distinct
  # line-summand factors (graded cohomology and bundle wedge cancel).
  M[x,y]=eps(*chars)
 return M
hist2=Counter();witness=None
for n,qv in hs:
 if n!=min(hist):continue
 for i,j in it.product(range(3),repeat=2):
  ranks=[int(sp.Matrix(mass(qv,i,j,a,b)).rank()) for a,b in pairs]
  hist2[tuple(sorted(ranks))]+=1
  if min(ranks)==3 and witness is None:witness=(qv.tolist(),i,j)
print('conditional equal singlet VEV vector mass ranks at minimal Wilson centralizers',dict(hist2),'full-rank witness',witness)
print('PASS exact balanced slope + quotient Bianchi; Wilson texture is holomorphic control only, no D-flat vacuum')
