#!/usr/bin/env python3
"""Two characteristic toroidal curve and local simultaneous winding-charge dynamics."""
from itertools import combinations,product,permutations
from collections import Counter,deque
from pathlib import Path
import numpy as np
import sympy as sp
import json, math
from scipy.linalg import eigvalsh
P=7
def rref(a,p=P):
 a=np.array(a,dtype=int)%p;r=0;piv=[]
 for j in range(a.shape[1]):
  nz=np.flatnonzero(a[r:,j])
  if not len(nz):continue
  k=r+nz[0];a[[r,k]]=a[[k,r]];a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
  for i in range(len(a)):
   if i!=r:a[i]=(a[i]-a[i,j]*a[r])%p
  piv.append(j);r+=1
  if r==len(a):break
 return a,piv
def rank(a):return len(rref(a)[1])
def null(a):
 a,piv=rref(a);out=[]
 for j in range(a.shape[1]):
  if j in piv:continue
  v=np.zeros(a.shape[1],int);v[j]=1
  for i,k in enumerate(piv):v[k]=-a[i,j]%7
  out.append(v)
 return np.array(out,dtype=int).reshape(-1,a.shape[1])
def inv(a):
 a=np.array(a,int);n=len(a);b,piv=rref(np.hstack([a,np.eye(n,dtype=int)]))
 assert piv==list(range(n));return b[:,n:]
def norm(v):
 v=np.asarray(v,int)%7
 return tuple(v*pow(int(v[np.flatnonzero(v)[0]]),-1,7)%7) if np.any(v) else tuple(v)
def canon(v):
 v=tuple(v);w=v[::-1]
 return min([v[i:]+v[:i]for i in range(len(v))]+[w[i:]+w[:i]for i in range(len(w))])
def js(x):
 if isinstance(x,np.integer):return int(x)
 if isinstance(x,np.ndarray):return x.tolist()
 raise TypeError(type(x))
# Arithmetic F7[x], ascending coefficient tuples; zero is ().
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return tuple(a)
def add(a,b):
 return trim(((a[i]if i<len(a)else 0)+(b[i]if i<len(b)else 0))%7 for i in range(max(len(a),len(b))))
def scale(a,s):return trim(x*s%7 for x in a)
def sub(a,b):return add(a,scale(b,-1))
def mul(a,b):
 if not a or not b:return ()
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%7
 return trim(c)
def div(a,b):
 if not b:raise ValueError
 a=list(a);c=[0]*max(0,len(a)-len(b)+1);bi=pow(b[-1],-1,7)
 while len(a)>=len(b):
  k=len(a)-len(b);s=a[-1]*bi%7;c[k]=s
  for j,y in enumerate(b):a[k+j]=(a[k+j]-s*y)%7
  a=list(trim(a))
 return trim(c),tuple(a)
def exact(a,b):
 q,r=div(a,b);assert not r;return q
def mod(a,b):return div(a,b)[1]
def monic(a):return scale(a,pow(a[-1],-1,7))
def egcd(a,b):
 s,t,u,v=(1,),(),(),(1,)
 while b:
  q,r=div(a,b);a,b=b,r;s,t=t,sub(s,mul(q,t));u,v=v,sub(u,mul(q,v))
 k=pow(a[-1],-1,7)
 return scale(a,k),scale(s,k),scale(u,k)
f=(0,6,0,0,0,0,0,1)
def jadd(D,E):
 u1,v1=D;u2,v2=E;d0,s1,s2=egcd(u1,u2);d,c1,c2=egcd(d0,add(v1,v2))
 s1=mul(c1,s1);s2=mul(c1,s2);s3=c2
 u=exact(mul(u1,u2),mul(d,d))
 v=mod(exact(add(add(mul(mul(s1,u1),v2),mul(mul(s2,u2),v1)),mul(s3,add(mul(v1,v2),f))),d),u)
 while len(u)>4:
  u=monic(exact(sub(f,mul(v,v)),u));v=mod(scale(v,-1),u)
 assert not mod(sub(f,mul(v,v)),u)
 return u,v
def main():
 global f
 A=[{i,(i+1)%7,(i+3)%7}for i in range(7)]
 edges=[(p,7+a)for a,s in enumerate(A)for p in sorted(s)]
 adj=[[]for _ in range(14)]
 for u,v in edges:adj[u].append(v);adj[v].append(u)
 seen={0};queue=deque([0]);tree=set()
 while queue:
  u=queue.popleft()
  for v in adj[u]:
   if v not in seen:seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
 chords=[e for e in edges if e not in tree];idx={e:i for i,e in enumerate(chords)}
 B=np.zeros((14,21),int)
 for j,(u,v)in enumerate(edges):B[u,j]=1;B[v,j]=-1
 chi=[edges.index(e)for e in chords];ti=[j for j in range(21)if j not in chi]
 C=np.zeros((21,8),int)
 for k in range(8):
  v=np.eye(8,dtype=int)[k]
  y=sp.Matrix(B[:,ti].tolist()).gauss_jordan_solve(sp.Matrix((-B[:,chi]@v).tolist()))[0]
  C[chi,k]=v;C[ti,k]=np.array(y,dtype=int).ravel()
 assert not np.any(B@C)
 G=C.T@C;N=null(G).T;D=(C@N).T%7
 assert N.shape==(8,5) and rank(G)==3
 # Five-vector harmonic potentials, root set to zero; all edge charge columns.
 phi=np.zeros((14,5),int);seen={0};q=[0]
 for u in q:
  for v in adj[u]:
   e=tuple(sorted((u,v)))
   if e not in tree or v in seen:continue
   phi[v]=(phi[u]-(1 if u<7 else -1)*D[:,edges.index(e)])%7
   seen.add(v);q.append(v)
 assert np.array_equal(B.T@phi%7,D.T) and not np.any(B@B.T@phi%7)
 assert len({norm(x)for x in D.T})==21
 def pathvec(path):
  v=np.zeros(8,int)
  for u,w in zip(path,path[1:]):
   e=tuple(sorted((u,w)))
   if e in idx:v[idx[e]]+=1 if u<7 else -1
  return v
 # independently reconstruct eight toroidal face charts
 darts=[(u,v)for u in range(14)for v in adj[u]];di={x:i for i,x in enumerate(darts)}
 nexts=[[di[(v,adj[v][(adj[v].index(u)+sgn)%3])]for u,v in darts]for sgn in [1,-1]]
 T={}
 for bits in range(1<<14):
  perm=[nexts[(bits>>v)&1][i]for i,(u,v)in enumerate(darts)];seen=set();loops=[]
  for i in range(42):
   if i in seen:continue
   c=i;path=[]
   while c not in seen:seen.add(c);path.append(darts[c][0]);c=perm[c]
   if len(path)!=6:break
   loops.append(canon(path))
  if len(loops)==7:T.setdefault(tuple(sorted(loops)),[]).append(bits)
 assert len(T)==8 and all(len(x)==2 for x in T.values())
 T=sorted(T)
 F=np.array([[pathvec(list(c)+[c[0]])for c in t]for t in T])
 W=np.array([[np.array(b,dtype=int).ravel()for b in sp.Matrix(fm).nullspace()]for fm in F])
 assert not np.any(np.einsum('tij,tkj->tik',F,W))
 # quartic code points and conic code points in complementary quotients, same tags.
 tags=[0,1,7,2,6,4,3,5]
 Y4=np.array([norm(next(x for x in (N.T@w.T%7).T if np.any(x)))for w in W]).T
 U4=np.array([[1,1,2,2,1],[0,1,5,4,4],[3,4,5,4,5],[0,3,3,6,2],[4,2,1,1,2]])
 assert all(norm(U4@Y4[:,i])==norm([pow(t,j,7)for j in range(5)] if t!=7 else [0,0,0,0,1])for i,t in enumerate(tags))
 J=next(list(s)for s in combinations(range(8),3)if rank(G[:,s])==3);H=G[:,J]
 rows=next(list(s)for s in combinations(range(8),3)if rank(H[list(s)])==3)
 Hinv=inv(H[rows])
 def coord(x):
  a=Hinv@np.asarray(x)[rows]%7;assert np.array_equal(H@a%7,x%7);return a
 Y=[]
 for w in W:
  ns=null(N.T@w.T%7);assert ns.shape==(1,2);Y.append(norm(coord(ns[0]@w%7)))
 Y=np.array(Y).T
 U=np.array([[1,0,0],[4,4,3],[0,2,1]])
 assert all(norm(U@Y[:,i])==norm([1,t,t*t%7]if t!=7 else [0,0,1])for i,t in enumerate(tags))
 def tang(t):return np.array([t*t%7,-2*t%7,1]if t!=7 else [1,0,0])
 Pairs={norm(null([tang(tags[i]),tang(tags[j])])[0]):(i,j)for i,j in combinations(range(8),2)}
 cycles=set()
 for i in range(14):
  def go(path):
   if len(path)==6:
    if i in adj[path[-1]]:cycles.add(canon(path))
    return
   for j in adj[path[-1]]:
    if j not in path:go(path+[j])
  go([i])
 assert len(cycles)==28
 cycmap={};vec={}
 for cyc in sorted(cycles):
  w=G@pathvec(list(cyc)+[cyc[0]])%7;x=norm(U@coord(w));cycmap[cyc]=Pairs[x];vec[cyc]=coord(w)
 assert len(set(cycmap.values()))==28
 # complement of every 6-cycle is exactly a three-path theta, endpoints antiflag
 endpoint_map={};thcheck=0
 for cyc,pair in cycmap.items():
  remain=set(range(14))-set(cyc);adj2={u:[v for v in adj[u]if v in remain]for u in remain}
  ends=tuple(sorted(u for u in remain if len(adj2[u])==3))
  assert len(ends)==2 and ends[1]not in adj[ends[0]]
  paths=[]
  for u in adj2[ends[0]]:
   v=next(x for x in adj2[u]if x!=ends[0]);assert ends[1]in adj2[v]
   paths.append((ends[0],u,v,ends[1]));thcheck+=1
  assert set().union(*map(set,paths))==remain
  endpoint_map[pair]=(ends,cyc)
 assert len({v[0]for v in endpoint_map.values()})==28
 # local support exact census, gauge trivial below five and no connected nontrivial support before six.
 def conn(S):
  es=[edges[j]for j in S];s={es[0][0]}
  while True:
   old=len(s)
   for u,v in es:
    if u in s or v in s:s|={u,v}
   if len(s)==old:break
  return all(u in s for u,v in es)
 support={};minshapes={};connected=[];localproj=set()
 for k in range(1,7):
  stats=Counter()
  for S in combinations(range(21),k):
   con=conn(S)
   if k==6 and not con:continue
   ns=null(D[:,S])
   if not len(ns):continue
   proj=ns@C[list(S)]%7
   if not np.any(proj):stats['gauge_only']+=1;continue
   stats['nontrivial']+=1
   if not con:stats['disconnected']+=1;continue
   count=0
   for a in product(range(7),repeat=len(ns)):
    w=np.array(a)@ns%7
    if not np.all(w):continue
    v=w@C[list(S)]%7
    if not np.any(v):continue
    count+=1;connected.append(v);localproj.add(norm(coord(v)))
   if count:
    stats['connected_full_nonzero']+=1
    shape=str(tuple(sorted(Counter(v for j in S for v in edges[j]).values())))
    minshapes[shape]=minshapes.get(shape,0)+1
  support[k]=dict(stats)
 assert support[5]['nontrivial']==1050 and support[5]['disconnected']==1050 and not any('nontrivial'in support[k]for k in range(1,5))
 assert support[6]['connected_full_nonzero']==532 and rank(connected)==3 and len(localproj)==28
 assert localproj=={norm(v)for v in vec.values()}
 # explicit root-pinned mobile-token Hamiltonian with charge feedthrough.
 # For every root and incidence edge, path-coordinate gauge trivialization.
 root_ranks=Counter();roots=[]
 for root in range(14):
  through=[c for c in cycles if root in c];assert len(through)==12
  roots.append(through);root_ranks[rank([vec[c]for c in through])]+=1
 assert root_ranks=={3:14}
 r=0;X=np.zeros((14,8),int);seen={r};q=[r]
 for u in q:
  for v in adj[u]:
   if v in seen:continue
   j=edges.index(tuple(sorted((u,v))));X[v]=(X[u]+(1 if u<7 else -1)*C[j])%7
   q.append(v);seen.add(v)
 assert np.array_equal(X@N%7,(phi[r]-phi)%7)
 offsets=np.array([coord((X[u]+C[j]-X[v])%7)for j,(u,v)in enumerate(edges)])
 assert not np.any(np.einsum('ij,jk->ik',offsets,H.T)@N%7)
 Ks=np.array(list(product(range(7),repeat=3)))
 trans=np.array([vec[c]for c in roots[r]])
 target=2*np.sum(1-np.cos(2*np.pi*Ks@trans.T/7),axis=1)
 assert min(target[1:])>0
 bands=[];spectral=[]
 for h in (.10,.065,.04,.025):
  Es=[]
  for k in Ks:
   M=np.diag([0]+[1.]*13).astype(complex)
   phase=np.exp(2j*np.pi*offsets@k/7)
   for j,(u,v)in enumerate(edges):M[v,u]=-h*phase[j];M[u,v]=-h*phase[j].conjugate()
   Es.append(eigvalsh(M,subset_by_index=[0,0])[0])
  E=np.array(Es);ratio=(E-E[0])/h**6
  bands.append(dict(h=h,max_absolute_residual=float(np.max(abs(ratio-target))),max_relative_residual=float(np.max(abs(ratio[1:]/target[1:]-1))),gap=float(np.min(E[1:]-E[0])),gap_over_h6=float(np.min(ratio[1:]))))
 assert bands[-1]['max_relative_residual']<.05
 # algebraic curve count F49 = F7(i), i^2=-1.
 def fm(a,b):return ((a[0]*b[0]-a[1]*b[1])%7,(a[0]*b[1]+a[1]*b[0])%7)
 def fp(a,n):
  out=(1,0)
  while n:
   if n&1:out=fm(out,a)
   a=fm(a,a);n//=2
  return out
 fq=list(product(range(7),repeat=2));sq=Counter(fm(a,a)for a in fq)
 points49=1+sum(sq[((fp(x,7)[0]-x[0])%7,(fp(x,7)[1]-x[1])%7)]for x in fq)
 assert points49==92
 # y²=x^7-x has 8 rational branch points; all classes counted by Mumford forms.
 els=[]
 for n in range(4):
  for u0 in product(range(7),repeat=n):
   u=u0+(1,);fr=mod(f,u)
   for v0 in product(range(7),repeat=n):
    v=trim(v0)
    if mod(mul(v,v),u)==fr:els.append((u,v))
 assert len(els)==512 and len(set(els))==512
 Eset=set(els);zero=((1,),());orders=Counter()
 for e in els:
  d=e;o=1
  while d!=zero:
   d=jadd(d,d);assert d in Eset;o*=2
   assert o<=8
  orders[o]+=1
 assert orders[2]==63 and orders[1]==1
 # binary label subsets; missing infinity handled by complement in seven finite roots
 labels=[s for s in range(128)if s.bit_count()%2==0]
 def mm(s):
  fs=[tags[i]for i in range(8)if s>>i&1 and tags[i]!=7]
  if len(fs)>3:fs=sorted(set(range(7))-set(fs))
  q=(1,)
  for t in fs:q=mul(q,((-t)%7,1))
  return q,()
 ms={s:mm(s)for s in labels}
 assert len(set(ms.values()))==64
 assert all(jadd(ms[a],ms[b])==ms[a^b]for a,b in product(labels,repeat=2))
 # quadratic refinement from even subsets: q=|S|/2 mod2, polar intersection parity.
 qpol={s:(s.bit_count()//2)%2 for s in labels}
 assert all(qpol[a]^qpol[b]^qpol[a^b]==((a&b).bit_count()%2)for a,b in product(labels,repeat=2))
 assert Counter(qpol.values())=={0:36,1:28}
 # Halvable two-torsion distinguishes the two Fano planes of vertices.
 rev={v:k for k,v in ms.items()}
 Lplus={rev[jadd(e,e)]for e in els}
 assert len(Lplus)==8
 f_orig=f;f=scale(f,-1)
 twist=[]
 for n in range(4):
  for u0 in product(range(7),repeat=n):
   u=u0+(1,);fr=mod(f,u)
   for v0 in product(range(7),repeat=n):
    v=trim(v0)
    if mod(mul(v,v),u)==fr:twist.append((u,v))
 assert len(twist)==512
 Lminus={rev[jadd(e,e)]for e in twist}
 f=f_orig
 assert len(Lminus)==8 and Lplus&Lminus=={0}
 assert all(qpol[s]==0 for s in Lplus|Lminus)
 assert all((a&b).bit_count()%2==0 for L in (Lplus,Lminus) for a,b in product(L,repeat=2))
 split={a^b:(a,b)for a,b in product(Lplus,Lminus)}
 assert set(split)==set(labels)
 point_map={};block_map={}
 for pair,(ep,cyc) in endpoint_map.items():
  s=sum(1<<i for i in pair)
  if s&128:s^=255
  a,b=split[s]
  assert a and b and (a&b).bit_count()%2==1
  if a in point_map:assert point_map[a]==ep[0]
  if b in block_map:assert block_map[b]==ep[1]
  point_map[a]=ep[0];block_map[b]=ep[1]
 assert set(point_map.values())==set(range(7)) and set(block_map.values())==set(range(7,14))
 for a,u in point_map.items():
  for b,v in block_map.items():
   assert (a&b).bit_count()%2==int((u,v)not in edges)
 # Nonsquare determinant projective involution x→−x exchanges the two halving spaces.
 def actneg(mask):
  s=0
  for i,t in enumerate(tags):
   if mask>>i&1:s|=1<<tags.index((-t)%7 if t!=7 else 7)
  return s^255 if s&128 else s
 assert {actneg(s)for s in Lplus}==Lminus

 # homogeneous quartic products for all complementary four-sets, invariants I,J
 qi=Counter();count42=Counter();quartic=[]
 def cr(ts):
  pts=[(t,1)if t!=7 else(1,0)for t in ts]
  det=lambda i,j:(pts[i][0]*pts[j][1]-pts[i][1]*pts[j][0])%7
  return det(0,2)*det(1,3)*pow(det(0,3)*det(1,2)%7,-1,7)%7
 def quart(S):
  p=(1,)
  for i in S:
   if tags[i]!=7:p=mul(p,((-tags[i])%7,1))
  return tuple(p)+(0,)*(5-len(p))
 for S in combinations(range(8),4):
  p=quart(S);q=quart(set(range(8))-set(S));assert mul(p,q)==f # homogenized degree 8
  e,d,c,b,a=p
  I=(12*a*e-3*b*d+c*c)%7;Jj=(72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c*c*c)%7
  z=cr([tags[i]for i in S]);typ='harmonic'if z in(2,4,6)else'equianharmonic'
  assert (Jj==0 and I!=0)if typ=='harmonic'else(I==0 and Jj!=0)
  ji=1728*4*I**3*pow((4*I**3-Jj**2)%7,-1,7)%7
  assert ji==(6 if typ=='harmonic'else 0)
  qi[(typ,ji)]+=1
  # smooth projective weighted model: affine y²=p(x), infinity solutions lead coefficient of X⁴.
  squares=Counter(x*x%7 for x in range(7));num=sum(squares[sum(p[j]*pow(t,j,7)for j in range(5))%7]for t in range(7))+squares[a]
  count42[(typ,num)]+=1
  quartic.append(dict(half=S,I=I,J=Jj,j=ji,curve_points=num,polynomial=p))
 # canonical hyperelliptic lift of PGL2: normalize leading A entry, square root det in F49
 lifts=set();rat_lifts=0
 for a,b,c,d in product(range(7),repeat=4):
  mat=(a,b,c,d);det=(a*d-b*c)%7
  if not det or next(x for x in mat if x)!=1:continue
  for z in fq:
   if fm(z,z)==(det,0):
    lifts.add((mat,z));rat_lifts+=int(z[1]==0)
 assert len(lifts)==672 and rat_lifts==336
 # test all 672 lifts times fixed simple Mobius generators; canonical renormalization.
 def lm(x,y):
  (a,b,c,d),v=x;(e,f,g,h),w=y
  A=((a*e+b*g)%7,(a*f+b*h)%7,(c*e+d*g)%7,(c*f+d*h)%7)
  fac=pow(next(x for x in A if x),-1,7)
  return tuple(x*fac%7 for x in A),fm((pow(fac,4,7),0),fm(v,w))
 gens=[((1,1,0,1),(1,0)),((1,0,0,6),(0,1)),((0,1,1,0),(0,1))]
 assert all(g in lifts for g in gens)
 assert all(lm(x,y)in lifts for x in lifts for y in gens)
 assert lm(gens[1],gens[1])==((1,0,0,1),(6,0))
 # complete subgroup generated =672
 one=((1,0,0,1),(1,0));seen={one};qq=[one]
 for x in qq:
  for y in gens:
   z=lm(x,y)
   if z not in seen:seen.add(z);qq.append(z)
 assert seen==lifts
 result=dict(tags=['inf'if t==7 else t for t in tags],conic_transform=U,conic_basis=Y,cycle_pair_complement=[dict(tori=pair,antiflag=val[0],hex=val[1])for pair,val in sorted(endpoint_map.items())],
             theta_path_checks=thcheck,neutral_support_census=support,connected_six_shapes=minshapes,local_projective_directions=len(localproj),harmonic_vertex_potentials=phi,root_through_hexs=12,root_rank_census=dict(root_ranks),same_charge_sector_dimension=14*7**3,pinned_sixth_order_gap=float(min(target[1:])),pinned_sixth_order_bandwidth=float(max(target)),pinned_band_checks=bands,
             curve_F7_points=8,curve_F49_points=points49,Jacobian_F7_count=len(els),Jacobian_F7_element_orders=dict(orders),Jacobian_two_torsion_group_checks=4096,twist_Jacobian_count=len(twist),rational_halving_Lagrangian=sorted(Lplus),twist_halving_Lagrangian=sorted(Lminus),point_halving_dictionary=point_map,block_halving_dictionary=block_map,Fano_pairing_incidence_checks=49,binary_polar_checks=4096,binary_quadratic_class_census={str(k):v for k,v in Counter(qpol.values()).items()},quartic_invariant_census={str(k):v for k,v in qi.items()},quartic_point_census={str(k):v for k,v in count42.items()},quartic_records=quartic,curve_PGL_lifts=len(lifts),rational_lifts=rat_lifts,central_extension_generator_checks=len(lifts)*len(gens))
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,default=js)+'\n')
 print('winding: support',support,'root',root_ranks,'bands',bands,flush=True)
 print('curve: F49',points49,'J(F7)',orders,'quartic',qi,count42,'lifts',len(lifts),flush=True)
if __name__=='__main__':main()
