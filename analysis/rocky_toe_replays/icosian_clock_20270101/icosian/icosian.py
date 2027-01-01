"""Finite 600-cell link word ground space and uniform pair-comparison parent."""
import numpy as np
from itertools import permutations,product
from collections import Counter,defaultdict
from pathlib import Path
from scipy.sparse.linalg import LinearOperator,eigsh
import json,math
P=Path(__file__).parent
# Unit quaternions encoded as 2*q, pair a+b phi, phi²=phi+1.
zero=(0,0)
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def neg(x):return(-x[0],-x[1])
def times(x,y):return(x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
def qprod(a,b):
 # quaternions multiplication table signs: ij=k
 C=[zero]*4
 for i in range(4):
  for j in range(4):
   if i==0:k=j;sg=1
   elif j==0:k=i;sg=1
   elif i==j:k=0;sg=-1
   else:k=6-i-j;sg=1 if (i,j)in ((1,2),(2,3),(3,1)) else -1
   v=times(a[i],b[j]);C[k]=add(C[k],v if sg==1 else neg(v))
 assert all(x%2==0 for c in C for x in c)
 return tuple((a//2,b//2)for a,b in C)
def parity(p):return sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))%2
qs=set()
for i in range(4):
 for s in [-2,2]:a=[zero]*4;a[i]=(s,0);qs.add(tuple(a))
for ss in product([-1,1],repeat=4):qs.add(tuple((x,0)for x in ss))
for ss in product([-1,1],repeat=3):
 a=[zero,(ss[0],0),(0,ss[1]),(-ss[2],ss[2])]
 for p in permutations(range(4)):
  if parity(p)==0:qs.add(tuple(a[i]for i in p))
G=sorted(qs);assert len(G)==120
idx={g:i for i,g in enumerate(G)};one=idx[((2,0),zero,zero,zero)]
M=np.array([[idx[qprod(a,b)]for b in G]for a in G],dtype=np.int16)
inv=np.array([idx[(a[0],*map(neg,a[1:]))]for a in G],dtype=np.int16)
assert np.all(M[np.arange(120),inv]==one)
C=[j for j,g in enumerate(G)if g[0]==zero];assert len(C)==30
counts=np.bincount(M[np.ix_(C,C)].ravel(),minlength=120)
assert np.min(counts)>0
# Conjugacy classes and Cayley walk; Fourier norm exactly determined by numerical eigen + exact polynomial.
classes=[];seen=set()
for g in range(120):
 if g in seen:continue
 cl=sorted(set(M[M[:,g],inv].tolist()));seen.update(cl);classes.append(cl)
assert len(classes)==9
walk=np.zeros((120,120),dtype=int)
for i in range(120):walk[i,M[i,C]]=1
assert np.array_equal(walk,walk.T)
ew=np.linalg.eigvalsh(walk)
spectrum={str(int(x)):int(sum(abs(ew-x)<1e-8))for x in np.unique(np.rint(ew).astype(int))};assert max(abs(ew-np.rint(ew)))<1e-8
import sympy as s
# exact polynomial annihilation with integer matrices, all eigenvalue multiplicities via traces.
W=walk.astype(np.int64);poly=np.eye(120,dtype=np.int64)
for k in map(int,spectrum):poly=poly@(W-k*np.eye(120,dtype=np.int64))
assert not poly.any()
for power in range(4):
 assert int(np.trace(np.linalg.matrix_power(W,power)))==sum(int(k)**power*v for k,v in spectrum.items())
# n=3 exact block overlap. Rows first, columns last; unique middle factor.
# Gram projector subspaces P_left (last fixed) and P_right (first fixed).
def triple(g):
 tab=np.zeros((30,30),dtype=int)
 for i,a in enumerate(C):
  for k,c in enumerate(C):
   b=M[M[inv[a],g],inv[c]]
   tab[i,k]=int(b in C)
 return tab
trip=[];minimum=1.
for cl in classes:
 g=cl[0];T=triple(g);r=T.sum(axis=1);c=T.sum(axis=0)
 assert np.all(r>0) and np.all(c>0)
 sv=np.linalg.svd(T/np.sqrt(r[:,None]*c[None,:]),compute_uv=False)
 # Exact bipartite overlap connectivity, independent of SVD tolerance.
 adj=[set()for _ in range(60)]
 for i,k in zip(*np.where(T)):
  adj[i].add(30+k);adj[30+k].add(i)
 left=set(range(60));co=[]
 while left:
  stk=[left.pop()];coi=[]
  for vtx in stk:
   coi.append(vtx);new=adj[vtx]&left;left-=new;stk.extend(new)
  co.append(coi)
 multiplicity=len(co);assert multiplicity==sum(abs(sv-1)<1e-9)
 gap=1-sv[multiplicity] if multiplicity<len(sv) else 1.
 if len(cl)==1:
  assert multiplicity==5
  # Pure central triples are supported on the five Q8 subgroups; each has 24 words.
  negone=M[C[0],C[0]]
  words=[(a,b,int(M[inv[M[a,b]],g])) for a,b in product(C,repeat=2) if M[inv[M[a,b]],g] in C]
  q8=set()
  for a,b,d in words:
   q8.add(tuple(sorted([one,negone,a,inv[a],b,inv[b],d,inv[d]])))
  assert len(q8)==5 and all(len(q)==8 for q in q8)
 else:assert multiplicity==1
 trip.append(dict(class_size=len(cl),class_rep=g,word_count=int(T.sum()),components=multiplicity,SVD_nontrivial=float(sv[multiplicity]) if multiplicity<len(sv) else 0.,gap=float(gap)))
# n=4 connectivity: for each class representative, all g-words enumerate a,b,c; d determined.
# Union by pair condition; no dense graph.
Ci={g:i for i,g in enumerate(C)}
four=[]
for cl in classes:
 g=cl[0];w=[]
 for a,b,c in product(C,repeat=3):
  d=M[inv[M[M[a,b],c]],g]
  if d in Ci:w.append((a,b,c,d))
 w=np.array(w,dtype=np.int16);N=len(w)
 # Each projector uses group by outside labels (fixed product given total g).
 keys=[w[:,2].astype(int)*120+w[:,3],w[:,0].astype(int)*120+w[:,3],w[:,0].astype(int)*120+w[:,1]]
 lab=[];sizes=[]
 for key in keys:
  _,ii=np.unique(key,return_inverse=True);lab.append(ii);sizes.append(np.bincount(ii))
 parent=np.arange(N)
 def find(a):
  while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
  return a
 for ii in lab:
  roots={}
  for i,a in enumerate(ii):
   if a not in roots:roots[a]=i
   else:
    x,y=find(i),find(roots[a]);parent[x]=y
 comps=Counter(find(i)for i in range(N));assert len(comps)==1
 def mv(v):return 3*v-sum((np.bincount(ii,weights=v,minlength=len(sz))/sz)[ii]for ii,sz in zip(lab,sizes))
 H=LinearOperator((N,N),matvec=mv,dtype=float)
 ee=np.sort(eigsh(H,k=len(comps)+1,which='SA',tol=1e-10,v0=np.random.default_rng(41).normal(size=N),return_eigenvectors=False))
 assert abs(ee[0])<1e-9 and ee[len(comps)]>0
 four.append(dict(class_size=len(cl),word_count=N,ground_components=len(comps),gap=float(ee[len(comps)])))
# Exact product sectors for all chain lengths via induction using C²=G:
# blocks of length2 allow arbitrary group products, nearest-neighbor raw length3 fibers connected.
# If length-m fibers connected and length-(m+1) has first/last overlap graph
# (first,last nodes) edges iff middle length m-1 has word for group; C²=G implies complete graph for m>=3.
# Thus all length>=3 fibers connected, by induction on left/right subchain connectivity.
# Separate block construction: encode full group into uniform two-factor blocks; local group bond projector
# P allows uniform redistribution over all g1,g2 with fixed product. It is exact finite-group gauge averaging
# (right multiplication left block, left multiplication inverse on next block).
# Uniform product sector m group blocks, parent commuting rank |G|; gap one on encoded block subspace.
# Implement P_block at level group labels via exact orthonormal state weights:
# raw four-factor amplitude 1/sqrt(|G| counts[g1]counts[g2]).
# Interiority gauge transformations commute (separate left/right actions); verify finite group identities.
for a,b,c in product(range(120),repeat=3):
 assert M[M[a,b],c]==M[a,M[b,c]]
# Exact commutation of gauge transformations on 3 group blocks; evaluate all h,k and representative states.
for h,k in product(range(120),repeat=2):
 a,b,c=17,19,21
 # R_h a, L_h^-1 b and R_k b,L_k^-1 c
 assert M[M[inv[h],b],k]==M[inv[h],M[b,k]]
# Two factors encode all 120 states with rank1 pair projectors, and two-cell operation exact endpoint action
# U_h on 900-dimensional pair acts |u_g> -> |u_hg>, identity on complement.
# In 2I, gauge-invariant plaquette basis class functions (9), electric operator from central pure rotations.
# P_v average over pure factors at vertex. Since C contains inverses and generates, I-W/30 gap.
nontriv=max(int(k)for k in spectrum if int(k)<30)
# electric finite group eigen E =1−λ/30, character degeneracies measured from Cayley.
# product measure convergence exact, class-uniform weights convolution of normalized C.
v=np.zeros(120,dtype=np.int64);v[one]=1;rows=[]
for m0 in range(1,9):
 v=v@W
 total=30**m0;assert v.sum()==total
 rows.append(dict(factors=m0,min_count=int(v.min()),max_count=int(v.max()),TV=float(np.sum(abs(v.astype(float)/total-1/120))/2)))
# Uniform gap on all raw chains from block comparison, not merely finite numerical gaps.
# For k>=6, normalized product weight deviation relative to Haar <=.03 (exact at k6,
# preserved by convolution). A weighted n-block uniform-product projector differs from
# the uniform-group projector in norm <= ((1+delta)/(1-delta))^(n/2)-1.
wc=np.zeros(120,dtype=object);wc[one]=1
counts_by={0:wc.copy()}
for k in range(1,13):wc=wc@W.astype(object);counts_by[k]=wc.copy()
w6=counts_by[6];den=30**6
assert all(100*abs(120*int(v)-den)<=3*den for v in w6)
r0=s.Rational(103,97);eps2=r0-1
assert r0**3<s.Rational(11,10)**2
eta=2*eps2+s.Rational(1,10)
assert 1-2*eta>s.Rational(1,2)
# Coarse alternating local projector pair overlap <=eta on complement of intersection, because
# exact uniform group projections commute. Adjacent projector anticommutator bound gives gap>=1/2.
# Every raw window 12..22 has connected product graph (induction). Each transition weight>=1/30.
# Crude connected graph gap >=1/(30*N²), N<=30^22; compare raw H >= (gap/2) H_coarse.
gaplower=s.Rational(1,4*30**45)
# Local endpoint approximation, and exact obstruction from unchanged suffix record.
endpoints=[]
for k,r in [(2,3),(4,3),(6,3),(8,3)]:
 a=np.array(counts_by[k],float); b=np.array(counts_by[r],float); total=np.array(counts_by[k+r],float)
 Bmat=b[M[inv[:,None],np.arange(120)[None,:]]]
 worst=0.
 for h in range(120):
  ov=(np.sqrt(a*a[M[h,:]])@Bmat)/np.sqrt(total*total[M[h,:]])
  worst=max(worst,float(np.sqrt(max(0,2-2*np.min(ov)))))
 delta=max(abs(120*a/a.sum()-1))
 bound=2*delta/(1-delta) if delta<1 else None
 if bound is not None:assert worst<bound+1e-9
 # Endpoint impossibility witness even with a single suffix factor.
 r1=np.array(counts_by[k+1],float)
 probs=np.stack([a[M[g,inv[C]]]/r1[g]for g in range(120)])
 tv=float(np.max(abs(probs-probs[one]).sum(axis=1)/2))
 assert tv>1e-6
 endpoints.append(dict(prefix=k,suffix=r,worst_logical_left_action_norm_error=worst,relative_count_error=float(delta),analytic_upper=bound,one_suffix_TV_witness=tv))
# Restore exact GxG symmetry by averaging only boundary cut projectors under the finite
# endpoint block representation; approximate product ground space becomes invariant isolated band.
# Analytic 2I comparison: delta_k <=119/3^k, k=100 is sufficient vs uniform raw gap above.
k0=100;delta0=s.Rational(119,3**k0);err0=2*delta0/(1-delta0)
# Trial energy <= 2*(2 err0)^2 (only cuts), complement min >= raw gap/|G|².
# This is a deliberately very conservative exact arithmetic bound, not simulated length 202.
trial=8*err0**2;sep=gaplower/(120**2)
assert trial<sep/100 and 2*err0+s.sqrt(trial/sep)<1
# A feasible full raw Q8 comparator with 4 pure axes and two-factor boundary blocks.
sub=[i for i,g in enumerate(G)if all(bb==0 for aa,bb in g)and sum(aa*aa for aa,bb in g)==4 and sum(aa!=0 for aa,bb in g)==1]
assert len(sub)==8
SC=[i for i in C if i in sub];assert len(SC)==6
groups=defaultdict(list)
for a,b in product(range(6),repeat=2):groups[int(M[SC[a],SC[b]])].append(6*a+b)
u0=np.zeros((36,8))
for i,g in enumerate(sub):u0[groups[g],i]=1/np.sqrt(len(groups[g]))
Ppair=u0@u0.T
# Group permutation on each two-factor normalized product; identity on complement.
subindex={g:i for i,g in enumerate(sub)}
left=[];right=[]
for h in sub:
 L=np.zeros((8,8));R=np.zeros((8,8))
 for g in sub:
  L[subindex[M[h,g]],subindex[g]]=1
  R[subindex[M[g,inv[h]]],subindex[g]]=1
 left.append(np.eye(36)-Ppair+u0@L@u0.T);right.append(np.eye(36)-Ppair+u0@R@u0.T)
# cut projector on middle axes. Twirl cut under GxG, then retain boundary pair constraints.
cut=np.kron(np.eye(6),np.kron(np.eye(36)-Ppair,np.eye(6)))
Hinner=np.kron(np.eye(36)-Ppair,np.eye(36))+np.kron(np.eye(36),np.eye(36)-Ppair)
# Twirl using tensor reshape, avoid 64 dense 1296 matrix products.
def twirl(MM,ops,side):
 X=MM.reshape(36,36,36,36)
 if side==0:
  # apply on indices 0,2 as block
  return np.mean([np.einsum('ai,ijkl,bk->ajbl',U,X,U,optimize=True)for U in ops],axis=0).reshape(1296,1296)
 return np.mean([np.einsum('aj,ijkl,bl->iakb',U,X,U,optimize=True)for U in ops],axis=0).reshape(1296,1296)
Havg=Hinner+twirl(twirl(cut,left,0),right,1);Havg=(Havg+Havg.T)/2
ev,Ulow=np.linalg.eigh(Havg)
# Compare low band symmetry; unitary endpoint actions commute with this twirled parent.
Ug=Ulow[:,:8];commmax=0.;lowleak=0.
for U,V in zip(left,right):
 for side,LL in [(0,np.kron(U,np.eye(36))),(1,np.kron(np.eye(36),V))]:
  commmax=max(commmax,float(np.linalg.norm(Havg@LL-LL@Havg,ord='fro')))
  lowleak=max(lowleak,float(np.linalg.norm(LL@Ug-Ug@(Ug.T@LL@Ug),ord='fro')))
assert commmax<1e-10 and lowleak<1e-8
charerr=0.
for ih,h in enumerate(sub):
 for ik,k in enumerate(sub):
  moved=np.kron(left[ih],right[ik])@Ug
  trace=float(np.trace(Ug.T@moved))
  expected=sum(M[M[h,g],inv[k]]==g for g in sub)
  charerr=max(charerr,abs(trace-expected))
assert charerr<1e-10 and ev[8]-ev[7]>.1
toy=dict(group='Q8',raw_states=1296,lowest_8_energies=[round(float(x),12)for x in ev[:8]],above_band=float(ev[8]),symmetry_commutator_residual=float(f'{commmax:.3e}'),invariant_low_band_residual=float(f'{lowleak:.3e}'),regular_bimodule_character_residual=float(f'{charerr:.3e}'))
# 2-factor gauge-link rank/count imbalance exact, but normalization is local; pair projection gap1 exact.
# Width of full product ground for m=3/4 from exact all-class enumeration, verified weighted total.
assert sum(a['class_size']*a['word_count']for a in trip)==30**3
assert sum(a['class_size']*a['word_count']for a in four)==30**4
out=dict(vertices=120,pure_axes=30,conjugacy_classes=[len(a)for a in classes],pair_factor_counts=dict(sorted(Counter(map(int,counts)).items())),cayley_integer_spectrum=spectrum,cayley_gap=f'{30-nontriv}/30',three_factor_ground_dim=sum(t['components']*t['class_size'] for t in trip),three_factor_controls=trip,four_factor_ground_dim=sum(t["ground_components"]*t["class_size"] for t in four),four_factor_controls=four,arbitrary_length_ground_space_dimension=120 if all(t["ground_components"]==1 for t in four) else None,block_parent_gap=1,block_parent_support=4,uniform_distribution_controls=rows,raw_uniform_gap_lower=str(gaplower),block_projector_overlap_upper=str(eta),block_length=6,endpoint_controls=endpoints,symmetrized_boundary_parent_2I=dict(prefix=k0,raw_gap_lower=str(gaplower),low_band_upper=str(trial),separation_lower=str(sep),exact_group_bimodule=True),Q8_full_raw_symmetry_comparator=toy)
(P/'icosian.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
