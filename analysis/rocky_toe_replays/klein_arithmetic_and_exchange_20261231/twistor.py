"""Actual toroidal labels -> split and elliptic conformal charts -> Hermitian twistor incidence.
Standalone, NumPy only. No prior input files.
"""
from itertools import combinations,product
from collections import Counter,deque
import json
import numpy as np
from math import pi
def mask(S):return sum(1<<i for i in S)
def canonmask(x):return min((x,255^x),key=lambda y:(y.bit_count(),y))
def q(x):return (x.bit_count()//2)%2
def B(x,y):return (x&y).bit_count()%2
def bits(x):return [i for i in range(8) if (x>>i)&1]
V=sorted({canonmask(x) for x in range(256) if x.bit_count()%2==0})
Q=[x for x in V if x and q(x)==0];S=[x for x in V if q(x)]
assert len(V)==64 and len(Q)==35 and len(S)==28
def label(x):return [bits(x),bits(x^255)]
# Actual Heawood graph and eight face systems, independent reconstruction.
A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
adj=[[v for v in range(14) if tuple(sorted((u,v))) in edges] for u in range(14)]
def cat(v):
 v=tuple(v);w=v[::-1]
 return min([v[i:]+v[:i] for i in range(len(v))]+[w[i:]+w[:i] for i in range(len(v))])
darts=[(u,v) for u in range(14) for v in adj[u]]
didx={e:i for i,e in enumerate(darts)}
nxt=[[didx[(v,adj[v][(adj[v].index(u)+s)%3])] for s in (1,-1)] for u,v in darts]
tori={}
for rot in range(1<<14):
 seen=set();cycles=[]
 for i in range(42):
  if i in seen:continue
  j=i;cyc=[]
  while j not in seen:
   seen.add(j);a,b=darts[j];cyc.append(a);j=nxt[j][(rot>>b)&1]
  if len(cyc)!=6:break
  cycles.append(cat(cyc))
 if len(cycles)==7:tori.setdefault(tuple(sorted(cycles)),[]).append(rot)
assert len(tori)==8 and all(len(z)==2 for z in tori.values())
tori=sorted(tori)
hexmap={c:mask(i for i,t in enumerate(tori) if c in t) for t in tori for c in t}
assert len(hexmap)==28 and set(hexmap.values())==set(S)
ctx={}
for p in range(7):
 for j in range(7):
  if p in A[j]:continue
  paths=[(p,7+next(k for k,s in enumerate(A) if p in s and y in s),y,j+7) for y in sorted(A[j])]
  rel=[hexmap[cat(x+y[2:0:-1])] for x,y in combinations(paths,2)]
  assert sum(x.bit_count() for x in rel)==6 and (rel[0]|rel[1]|rel[2]).bit_count()==6
  central=255^(rel[0]|rel[1]|rel[2]);assert central in S and central not in ctx
  ctx[central]=dict(endpoints=(p,j+7),matching=[central]+rel)
assert len(ctx)==28
# Winding rank independently reconstruct from chord basis over F3.
seen={0};queue=deque([0]);tree=set()
while queue:
 u=queue.popleft()
 for v in adj[u]:
  if v not in seen:seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
chords=[e for e in edges if e not in tree];ci={e:i for i,e in enumerate(chords)}
def pathvec(p):
 z=np.zeros(8,dtype=int)
 for u,v in zip(p,p[1:]):
  a,b=(u,v) if u<7 else (v,u)
  if (a,b) in ci:z[ci[a,b]]+=1 if u<7 else -1
 return z
def rank3(a):
 a=a.copy()%3;r=0
 for j in range(a.shape[1]):
  idx=np.flatnonzero(a[r:,j])
  if not len(idx):continue
  i=r+idx[0];a[[r,i]]=a[[i,r]];a[r]=a[r]*pow(int(a[r,j]),-1,3)%3
  for i in range(r+1,len(a)):a[i]=(a[i]-a[i,j]*a[r])%3
  r+=1
  if r==len(a):break
 return r
allf=np.array(list(product(range(3),repeat=8)))
flats=[]
for faces in tori:
 F=np.stack([pathvec(c+(c[0],)) for c in faces])
 fl=allf[np.all((allf@F.T)%3==0,axis=1)];assert len(fl)==9;flats.append(fl)
rank={u:rank3(np.concatenate([flats[i] for i in bits(u)])) for u in Q}
assert Counter(rank.values())=={7:21,8:14}
# Standard GF4 arithmetic with w^2=w+1; two-bit encoding.
def mul(x,y):
 z=0
 for i in range(2):
  if (y>>i)&1:z^=x<<i
 if z&4:z^=7
 return z
def star(x):return mul(x,x)
assert [mul(x,star(x)) for x in range(4)]==[0,1,1,1]
def scale(a,v):return tuple(mul(a,b) for b in v)
def add(u,v):return tuple(a^b for a,b in zip(u,v))
def proj(v):
 a=next(a for a in v if a);return scale(star(a),v)
def herm(u,v):
 return mul(star(u[0]),v[2])^mul(star(u[1]),v[3])^mul(star(u[2]),v[0])^mul(star(u[3]),v[1])
points=sorted({proj(v) for v in product(range(4),repeat=4) if any(v)})
iso=[v for v in points if herm(v,v)==0]
lines=set()
for u,v in combinations(iso,2):
 if herm(u,v):continue
 L=frozenset(proj(add(scale(a,u),scale(b,v))) for a,b in product(range(4),repeat=2) if a or b)
 assert len(L)==5
 lines.add(L)
lines=list(sorted(lines,key=lambda s:sorted(s)))
assert len(iso)==45 and len(lines)==27
assert all(sum(p in L for L in lines)==3 for p in iso)
def hermline(r,s,z):
 # L_X={(v,Xv):v nonzero}; X=[[r,z],[z^2,s]].
 L=frozenset(proj((a,b,mul(r,a)^mul(z,b),mul(star(z),a)^mul(s,b))) for a,b in product(range(4),repeat=2) if a or b)
 assert L in lines;return L
H={ (r,s,z):hermline(r,s,z) for r,s,z in product(range(2),range(2),range(4))}
assert len(set(H.values()))==16
inf=frozenset(proj((0,0,a,b)) for a,b in product(range(4),repeat=2) if a or b)
assert inf in lines
# Matrix utilities on each local chart.
def graph(Q0,S0):
 x=np.array([[int(a!=b and B(a,b)==0) for b in Q0] for a in Q0],int)
 return x
def srg(M,v,k,l,m):
 J=np.ones_like(M);I=np.eye(v,dtype=int)
 assert np.all(M.sum(1)==k) and np.array_equal(M@M,k*I+l*M+m*(J-I-M))
def q2(x):return int(x!=0)
def hyperbasis(l):
 # l is a nonzero linear form on 2-bits, q2+l=xy in basis of two nulls.
 null=[a for a in range(1,4) if q2(a)^l(a)==0]
 assert len(null)==2
 return {0:(0,0),null[0]:(1,0),null[1]:(0,1),null[0]^null[1]:(1,1)}
def extend(Qe,aff,Qa,qa):
 chartL=[qa[x] for x in aff];sig={}
 for y in Qe:
  if y in aff:continue
  sig[y]=tuple(B(y,x)==0 for x in aff)
 assert len(set(sig.values()))==len(sig)==11
 sigL={L:tuple(bool(L&K) for K in chartL) for L in lines if L not in chartL}
 assert set(sigL.values())==set(sig.values())
 qq={**qa,**{y:next(L for L,s in sigL.items() if s==w) for y,w in sig.items()}}
 assert qq[Qe[0]] in lines and len(set(qq.values()))==27
 n=0
 for y,z in combinations(Qe,2):
  assert (B(y,z)==0)==bool(qq[y]&qq[z]);n+=1
 tri=0
 for y,z in combinations(Qe,2):
  if B(y,z) or y>=z:continue
  w=canonmask(y^z)
  if w<z:continue
  assert len(qq[y]&qq[z]&qq[w])==1;tri+=1
 assert tri==45
 return n,tri,qq
out=[];checks=Counter();sample=None
for u in Q:
 # Canonical 4x4 chart, rows/cols index the two complementary halves.
 A0=bits(u);B0=bits(255^u)
 grid=[canonmask((1<<a) | (mask(B0)^(1<<b))) for a,b in product(A0,B0)]
 assert len(set(grid))==16 and set(grid)=={x for x in Q if B(u,x)}
 M=graph(grid,S);srg(M,16,9,4,6)
 Sp=np.ones((16,16),int)-np.eye(16,dtype=int)-2*M
 assert np.array_equal(Sp@Sp,2*Sp+15*np.eye(16,dtype=int))
 cut={}
 for v in S:
  if B(u,v):continue
  # u and v share parity zero, so q_v on u is also zero.
  Qe=[x for x in V if x and (q(x)^B(v,x))==0]
  assert len(Qe)==27 and u in Qe and len(set(Q)&set(Qe))==15
  F=[canonmask(x^(u if B(v,x) else 0)) for x in grid]
  assert len(set(F))==16 and all(x in Qe for x in F)
  W=[(-1)**B(v,x) for x in grid];D=np.diag(W)
  assert Counter(W)=={-1:8,1:8}
  N=graph(F,S);srg(N,16,5,0,2)
  Se=np.ones((16,16),int)-np.eye(16,dtype=int)-2*N
  assert np.array_equal(D@Sp@D,Se)
  cuts=tuple(W[i]*W[0] for i in range(16));cut.setdefault(cuts,[]).append(v)
  # row or column quadratic becomes hyperbolic; its two null directions
  # give a basis. The other two coordinates are exactly GF4's norm z^3.
  vrows=(v&u)==v
  half=A0 if vrows else B0
  l=lambda d: ((v>>half[d])^(v>>half[0]))&1
  hb=hyperbasis(l)
  qa={}
  for i,(a,b) in enumerate(product(range(4),repeat=2)):
   x,z=(a,b) if vrows else (b,a)
   r,s=hb[x];qa[F[i]]=H[r,s,z]
  nn,tt,qq=extend(Qe,F,Q,qa)
  assert qq[u]==inf
  checks['Hermitian_complete_pairs']+=nn;checks['Hermitian_complete_triples']+=tt
  # Matrix equality to direct Hermitian determinant-null adjacency.
  for i,j in combinations(range(16),2):
   assert bool(qa[F[i]]&qa[F[j]])==bool(N[i,j])
   checks['affine_null_pairs']+=1
  # At pi/4 both unsigned walks are uniform (spectral and matrix verification).
  def evo(A,t):
   e,V0=np.linalg.eigh(A)
   return (V0*np.exp(-1j*t*e))@V0.T
  U=evo(M,pi/4);V1=evo(N,pi/4)
  err=max(float(np.max(abs(abs(U)**2-1/16))),float(np.max(abs(abs(V1)**2-1/16))))
  assert err<1e-13
  assert np.max(abs(U-np.exp(-1j*pi/4)*(np.eye(16)-Sp)/4))<1e-13
  assert np.max(abs(V1-np.exp(-1j*pi/4)*(np.eye(16)-Se)/4))<1e-13
  assert np.max(abs(V1-D@U@D))<1e-13
  checks['integer_tick_intertwiners']+=256
  checks['mixing_probabilities']+=512
  if sample is None:
   ys=[]
   for t in (.05,.15,.25,pi/4):
    U=evo(M,t);V1=evo(N,t);Us=evo(Sp,t);Vs=evo(Se,t)
    assert np.max(abs(Vs-D@Us@D))<1e-13
    ys.append(dict(t=t,split_return=float(abs(U[0,0])**2),elliptic_return=float(abs(V1[0,0])**2),
          signed_max_probability_difference=float(np.max(abs(abs(Us)**2-abs(Vs)**2))),
          unsigned_event_distribution_total_variation=float(np.sum(abs(abs(U[0])**2-abs(V1[0])**2))/2)))
   sample=dict(infinity=label(u),probe=bits(v),split_spectrum=sorted(Counter(np.rint(np.linalg.eigvalsh(M)).astype(int)).items()),elliptic_spectrum=sorted(Counter(np.rint(np.linalg.eigvalsh(N)).astype(int)).items()),signed_spectrum=sorted(Counter(np.rint(np.linalg.eigvalsh(Sp)).astype(int)).items()),walk=ys)
 assert len(cut)==6 and all(len(vs)==2 and (vs[0]^vs[1] in (u,u^255)) for vs in cut.values())
 native=[v for v in S if all(B(u,w)==0 for w in ctx[v]['matching'])]
 assert len(native)==(4 if rank[u]==7 else 0)
 if native: assert sum((x&u)==x for x in native)==2
 contextcuts=sum(any(v in native for v in vv) for vv in cut.values())
 # Every cut character on the chart is reachable by products of the
 # six switches. Elliptic exactly when it selects a nonzero row cut
 # or nonzero column cut, but not both.
 allcuts={tuple(int(x!=y) for x,y in zip(a,b)) for a,b in product([[0]*16]+[[int(z<0) for z in k] for k in cut],repeat=2)}
 assert len(allcuts)==16
 census=Counter()
 for c in allcuts:
  T=np.diag([(-1)**x for x in c]);P=T@Sp@T
  C=(np.ones((16,16),int)-np.eye(16,dtype=int)-P)//2
  ks=set(C.sum(1));assert len(ks)==1
  census[int(ks.pop())]+=1
 assert census=={9:10,5:6}
 checks['all_cut_quadric_types']+=16
 out.append(dict(half=bits(u),winding_rank=rank[u],optical_probes=12,distinct_cuts=6,
    native_context_labels=[bits(v) for v in native],native_context_cuts=contextcuts))
 checks['charts']+=12;checks['cuts']+=6;checks['rank7_chart_families']+=int(rank[u]==7)
# General-q Fourier spectrum and no-go amplitude bound, prime-field
# explicit test. Mathematical formula extends to any finite field.
def general_q():
 rows=[]
 for p in (2,3,5,7,11):
  for sign in (1,-1):
   r,s,x,y=np.indices((p,p,p,p))
   if sign==1:Form=(r*s+x*y)%p
   elif p==2:Form=(r*s+x*x+x*y+y*y)%p
   else:
    d=next(z for z in range(1,p) if z not in {a*a%p for a in range(p)})
    Form=(r*s+x*x-d*y*y)%p
   a=((Form==0)&((r+s+x+y)>0)).astype(int)
   k=p**3+sign*p*p-sign*p-1;lam0=sign*p*(p-1)-1;lam1=-sign*p-1
   lam=np.fft.fftn(a)
   assert np.max(abs(lam-np.rint(lam.real)))<1e-7
   counts=Counter(np.rint(lam.real).astype(int).ravel())
   assert counts=={k:1,lam0:k,lam1:p**4-1-k}
   non=a==0;non[(0,0,0,0)]=False
   upper=(2*p+2 if sign==1 else 2*p)/p**4
   mx=0;res=0
   for time in (.05,.1,.25,.5,pi/4,1.,1.75,2.):
    U=np.fft.ifftn(np.exp(-1j*time*lam.real))
    fk,fr,fs=np.exp(-1j*time*np.array([k,lam0,lam1]))
    c=(fk-fs-(fr-fs)*(1+sign*p))/p**4
    err=float(np.max(abs(U[non]-c)));res=max(res,err)
    mx=max(mx,float(np.max(abs(U[non]))))
   assert mx<=upper+1e-14 and res<1e-13
   if p>=3:assert upper<1/p**2
   rows.append(dict(q=p,type=sign,spectrum=sorted(counts.items()),nonneighbor_amplitude_bound=upper,
       uniform_amplitude=1/p**2,all_time_uniform_mixing_excluded=upper<1/p**2,
       max_sampled_amplitude=mx,formula_residual=res))
 return rows
# Orbit-independent finite metric and causality census.
# In either chart a nonzero step has order 2; hence no translation-invariant acyclic directed step is possible.
# Hermitian affine chart: five null increments, sum zero, any four independent over F2.
null=[]
for r,s,z in product(range(2),range(2),range(4)):
 if r or s or z:
  if (r*s)^mul(z,star(z))==0:null.append(r+2*s+4*z)
assert len(null)==5 and np.bitwise_xor.reduce(null)==0
assert all(len({int(np.bitwise_xor.reduce([0]+list(w))) for k in range(5) for w in combinations(v,k)})==16 for v in combinations(null,4))
def item(o):
 if isinstance(o,np.integer):return int(o)
 raise TypeError(type(o))
print(json.dumps(dict(toroidal_face_systems=len(tori),optical_contexts=len(ctx),rank_census=Counter(rank.values()),checks=checks,chart_census=out,
 native_cut_census=dict((str(k),v) for k,v in Counter((r['winding_rank'],r['native_context_cuts']) for r in out).items()),general_q_null_walks=general_q(),
 GF4_Hermitian_points=len(iso),GF4_Hermitian_lines=len(lines),GF4_affine_chart_lines=len(H),
 elliptic_null_increments=null,zero_sum_five_cycle=True,translation_orientation_obstruction=True,sample=sample),indent=2,default=item))
