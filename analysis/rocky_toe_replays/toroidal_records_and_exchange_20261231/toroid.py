"""Csaszar × S1 actual periodic flat metric and geometric Pachner moves."""
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
from scipy.optimize import linprog
import json, math
from fractions import Fraction
D={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
metric=np.array([[1.,-.5,0.],[-.5,1.,0.],[0.,0.,1.]])
def canon(t): return tuple(sorted(t))
class Mesh:
 def __init__(self):
  faces={canon((i,(i+1)%7,(i+j)%7)) for i in range(7) for j in (3,5)}
  self.cells=set();self.vertices=21;self.faces=defaultdict(set);self.deg=Counter();self.w={}
  for l in range(3):
   for f in sorted(faces):
    lo=[7*l+i for i in f];hi=[7*((l+1)%3)+i for i in f]
    for j in range(3): self.edit(canon(lo[:j+1]+hi[j:]),1)
  for i,j in self.deg:
   self.w[i,j]=np.array([*D[(j-i)%7],(j//7-i//7+1)%3-1],float)
  self.check()
 def edit(self,T,s):
  T=canon(T); assert len(T)==4 and len(set(T))==4
  if s==1: assert T not in self.cells;self.cells.add(T)
  else:self.cells.remove(T)
  for e in combinations(T,2):
   self.deg[e]+=s
   if self.deg[e]==0: del self.deg[e]
  for f in combinations(T,3):
   if s==1:self.faces[f].add(T)
   else:
    self.faces[f].remove(T)
    if not self.faces[f]: del self.faces[f]
 def W(self,i,j):
  if i==j:return np.zeros(3)
  return self.w[i,j] if i<j else -self.w[j,i]
 def addW(self,i,j,w):
  e=canon((i,j));ww=np.array(w) if i<j else -np.array(w)
  if e in self.w: assert np.max(abs(self.w[e]-ww))<1e-9
  else:self.w[e]=ww
 def check(self):
  assert len(self.deg)==self.vertices+len(self.cells)
  for i,j,k in self.faces:
   assert len(self.faces[i,j,k])==2
   assert np.max(abs(self.W(i,j)+self.W(j,k)-self.W(i,k)))<1e-9
 def neigh(self,T):return {f:next(iter(self.faces[f]-{T})) for f in combinations(T,3)}
 def marked(self,T):return len({next(iter(set(U)-set(T))) for U in self.neigh(T).values()})==4
 def coords(self,T,root):return np.array([self.W(root,i) for i in T])
 def beta(self,T,f,U):
  y=next(iter(set(U)-set(f)));ref=f[0]; o=T[0]
  yz=self.W(o,ref)+self.W(ref,y)
  A=np.vstack([self.coords(T,o).T,np.ones(4)])
  b=np.linalg.solve(A,np.r_[yz,1])
  return y,yz,b
 def birth(self,T,a):
  n=self.neigh(T);z=self.coords(T,T[0]).T@a;x=self.vertices;self.vertices+=1
  for i in T:self.addW(i,x,z-self.W(T[0],i))
  self.edit(T,-1)
  for f in n:self.edit((*f,x),1)
  return x,z,n
 def flip(self,T,oldface,U,x,z):
  y,yz,b=self.beta(T,oldface,U)
  self.addW(y,x,z-yz)
  self.edit((*oldface,x),-1);self.edit(U,-1)
  for e in combinations(oldface,2):self.edit((*e,x,y),1)
 def volumes(self):
  return [abs(np.linalg.det(self.coords(T,T[0])[1:]))*math.sqrt(np.linalg.det(metric))/6 for T in self.cells]
def solve(M,T,faces):
 # a is barycentric location; maximize common positivity margin epsilon
 A=[np.eye(4)[i] for i in range(4)];B=[]
 for f in faces:
  U=M.neigh(T)[f];y,yz,b=M.beta(T,f,U);o=next(i for i,t in enumerate(T) if t not in f)
  assert b[o]<-1e-10
  for j in range(4):
   if j==o:continue
   row=b[j]*np.eye(4)[o]-b[o]*np.eye(4)[j]
   A.append(row)
  B.append(b.tolist())
 A=np.array(A)
 # all constraints homogeneous; strict iff maximized minimum >0
 r=linprog([0,0,0,0,-1], A_ub=np.c_[-A,np.ones(len(A))], b_ub=np.zeros(len(A)),A_eq=[[1,1,1,1,0]],b_eq=[1],bounds=[(None,None)]*5,method='highs')
 assert r.success
 return r.x,A,np.array(B)
def census():
 M=Mesh();c=Counter();rows=[]; patterns=Counter()
 for T in sorted(M.cells):
  if not M.marked(T):continue
  for omit in T:
   faces=[f for f in M.neigh(T) if omit in f]
   assert len(faces)==3
   for k in (2,3):
    # prescribed first k of parallel rule, plus all pairs in a separate count
    f=faces[:k]
    r,A,B=solve(M,T,f)
    bar=min(A@np.full(4,.25))
    case=(k, bool(r[-1]>1e-8),bool(bar>1e-8))
    c[case]+=1
    if k==3:
     patterns[tuple(sorted(tuple(map(int,np.rint(b))) for b in B))]+=1
    rows.append((T,omit,k,r,A,B,bar))
 return M,c,rows,patterns
local_edges=list(combinations(range(4),2))
B=np.vstack([-np.ones(3),np.eye(3)])
def tetangles_derivative(lengths):
 s=np.zeros((4,4))
 for k,(i,j) in enumerate(local_edges):s[i,j]=s[j,i]=lengths[k]**2
 g=.5*(s[1:,0,None]+s[None,0,1:]-s[1:,1:])
 assert np.linalg.det(g)>1e-15
 ginv=np.linalg.inv(g);N=B@ginv@B.T
 a=[];d=np.zeros((6,6))
 for i,j in local_edges:
  k,l=[q for q in range(4) if q not in (i,j)]
  c=-N[k,l]/np.sqrt(N[k,k]*N[l,l]);a.append(np.arccos(np.clip(c,-1,1)))
 for t,(i,j) in enumerate(local_edges):
  ds=np.zeros((4,4));ds[i,j]=ds[j,i]=2*lengths[t]
  dg=.5*(ds[1:,0,None]+ds[None,0,1:]-ds[1:,1:])
  dN=-B@ginv@dg@ginv@B.T
  for q,(m,n) in enumerate(local_edges):
   k,l=[z for z in range(4) if z not in (m,n)]
   root=np.sqrt(N[k,k]*N[l,l]);c=-N[k,l]/root
   dc=-dN[k,l]/root-c*.5*(dN[k,k]/N[k,k]+dN[l,l]/N[l,l])
   d[q,t]=-dc/np.sqrt(1-c*c)
 return np.array(a),d
def hessian(M):
 es=sorted(M.deg);idx={e:i for i,e in enumerate(es)}
 ws=np.array([M.W(*e) for e in es]);lengths=np.sqrt(np.einsum('ni,ij,nj->n',ws,metric,ws))
 H=np.zeros((len(es),len(es)));deficit=np.full(len(es),2*np.pi)
 for T in M.cells:
  ids=[idx[e]for e in combinations(T,2)]
  a,d=tetangles_derivative(lengths[ids])
  deficit[ids]-=a;H[np.ix_(ids,ids)]-=d
 assert np.max(abs(H-H.T))<1e-8
 assert max(abs(deficit))<1e-9
 # vertex displacement and global metric strain Jacobian
 F=np.zeros((len(es),3*M.vertices+6))
 for t,(i,j) in enumerate(es):
  w=ws[t];l=lengths[t];v=metric@w/l
  F[t,3*i:3*i+3]=-v;F[t,3*j:3*j+3]=v;F[t,3*M.vertices:]=[w[k]*w[l0]*(1 if k==l0 else 2)/(2*l) for k,l0 in combinations_with_replacement3()]
 ev=np.linalg.eigvalsh(H);sv=np.linalg.svd(F,compute_uv=False)
 inertia=[int(sum(ev < -1e-8)),int(sum(abs(ev)<=1e-8)),int(sum(ev>1e-8))]
 r=int(sum(sv>1e-8))
 assert r==3*M.vertices+3
 assert max(abs(H@F).ravel())<1e-8
 assert inertia[1]==r
 return H,es,F,dict(vertices=M.vertices,edges=len(es),tetra=len(M.cells),volume=sum(M.volumes()),min_tetra_volume=min(M.volumes()),inertia=inertia,flat_null_jacobian_rank=r,min_nonzero_abs=float(min(abs(ev[abs(ev)>1e-8]))),max_nonzero_abs=float(max(abs(ev))),asymmetry=float(max(abs(H-H.T).ravel())),max_deficit=float(max(abs(deficit))),null_residual=float(max(abs(H@F).ravel())))
def combinations_with_replacement3():
 return [(i,j)for i in range(3)for j in range(i,3)]
def local_rank1(points,old,new,sgn):
 edges=list(combinations(range(5),2));idx={e:i for i,e in enumerate(edges)}
 ws=np.array([points[j]-points[i] for i,j in edges]);ls=np.sqrt(np.einsum('ni,ij,nj->n',ws,metric,ws))
 H=np.zeros((10,10))
 for cells,sign in [(old,-1),(new,1)]:
  for T in cells:
   ids=[idx[e] for e in combinations(sorted(T),2)];_,d=tetangles_derivative(ls[ids])
   H[np.ix_(ids,ids)]-=sign*d
 X=np.vstack([np.ones(5),points.T]);u=np.array([(-1)**i*np.linalg.det(np.delete(X,i,axis=1))*math.sqrt(np.linalg.det(metric))/6 for i in range(5)])
 assert max(abs(X@u))<1e-10 and min(abs(u))>1e-10
 n=np.array([u[i]*u[j]*l for (i,j),l in zip(edges,ls)])
 pred=sgn*np.outer(n,n)/(6*np.prod(abs(u)))
 err=max(abs(H-pred).ravel())/max(abs(H).ravel())
 assert err<1e-8
 return err
def local_census(M,rows):
 errs={1:[],2:[]};minvol=100.
 for T,omit,k,r,A,b,bar in rows:
  if k!=3:continue
  a=r[:4];P=M.coords(T,T[0]);z=P.T@a
  pp=np.vstack([P,z])
  errs[1].append(local_rank1(pp,[(0,1,2,3)],[t for t in combinations(range(5),4) if 4 in t],1))
  # flip oldface with new x on one side, opposite y on other
  for f in [f for f in M.neigh(T) if omit in f]:
   U=M.neigh(T)[f];_,y,_=M.beta(T,f,U)
   pp=np.vstack([P[[T.index(i) for i in f]],z,y])
   errs[2].append(local_rank1(pp,[(0,1,2,3),(0,1,2,4)],[(i,j,3,4) for i,j in combinations(range(3),2)],-1))
 return {str(k):dict(cases=len(e),max_relative_factorization_err=float(max(e)))for k,e in errs.items()}
def growth_hessian(blocks=8):
 M=Mesh();H,es,F,seed=hessian(M);out=[seed];hist=[];T=next(t for t in sorted(M.cells)if M.marked(t));Acount=Bcount=0
 theta=np.arccos(1/3)/np.pi;c=3-6*theta;p=3*c-1;q=1-c;r=0.
 for j in range(blocks):
  r+=p;k=int(r/q);r-=k*q;assert k in (2,3)
  omit=T[0];faces=[f for f in M.neigh(T)if omit in f][:k]
  a,mat,bb=solve(M,T,faces)
  if a[-1]<=1e-9:
   hist.append(dict(block=j+1,legal=False,margin=float(a[-1]),T=T,omit=omit,k=k));break
  # Choose a less singular feasible point where possible; strict small margin suffices
  x,z,n=M.birth(T,a[:4]);Acount+=1;M.check();H2,e2,F2,d=hessian(M)
  assert d['inertia']==[seed['inertia'][0]+Bcount,seed['inertia'][1]+3*Acount,seed['inertia'][2]+Acount]
  out.append(d)
  for f in faces:
   M.flip(T,f,n[f],x,z);Bcount+=1;M.check()
   H2,e2,F2,d=hessian(M)
   assert d['inertia']==[seed['inertia'][0]+Bcount,seed['inertia'][1]+3*Acount,seed['inertia'][2]+Acount]
   out.append(d)
  hist.append(dict(block=j+1,legal=True,margin=float(a[-1]),T=T,omit=omit,k=k,curvature_carry=r))
  T=canon((*[i for i in T if i!=omit],x)); assert M.marked(T)
 return dict(moves=out,blocks=hist,As=Acount,Bs=Bcount)
# Actual 2D Csaszar primal and oriented Szilassi face-dual response.
def dual_model():
 faces=sorted({canon((i,(i+1)%7,(i+j)%7))for i in range(7)for j in (3,5)})
 edges=sorted({e for f in faces for e in combinations(f,2)})
 ei={e:i for i,e in enumerate(edges)}
 B=np.zeros((21,7));C=np.zeros((14,21))
 for i,(a,b) in enumerate(edges):B[i,a]=-1;B[i,b]=1
 for i,f in enumerate(faces):
  for j,e in enumerate(combinations(f,2)):C[i,ei[e]]=1 if j!=1 else -1
 sg=np.zeros(14);sg[0]=1
 for _ in range(14):
  for j in range(21):
   i,k=np.flatnonzero(C[:,j])
   if sg[i]:sg[k]=-C[i,j]*C[k,j]*sg[i]
   elif sg[k]:sg[i]=-C[i,j]*C[k,j]*sg[k]
 assert all(sg)
 C=sg[:,None]*C;assert not np.any(C@B) and not np.any(C.sum(axis=0))
 W=np.array([D[(b-a)%7]for a,b in edges]);assert not np.any(C@W)
 # Each direction class gives a perfect matching between primal faces.
 classes=np.array([0 if x and not y else 1 if y and not x else 2 for x,y in W])
 assert all(np.array_equal(np.sum(abs(C[:,classes==k]),axis=1),np.ones(14))for k in (0,1,2))
 # Cannot flip a primal edge with same vertices: opposite vertices already adjacent.
 for e in edges:
  old=[f for f in faces if set(e)<=set(f)]
  a,b=[next(iter(set(f)-set(e)))for f in old]
  assert a!=b and canon((a,b))in ei
 # Actual dual adjacency, verify it is the incidence Heawood graph.
 adj=abs(C)@abs(C).T-3*np.eye(14)
 assert np.all((adj==0)|(adj==1)) and np.array_equal(adj.sum(1),np.full(14,3))
 assert np.array_equal(np.linalg.matrix_power(adj,2)[np.ix_(np.flatnonzero(sg==1),np.flatnonzero(sg==1))],2*np.eye(7)+np.ones((7,7)))
 # Inertia of weighted reciprocal Hodge dual is available exactly in Fourier.
 # Define translation action on face labels; find the relative shifts of the 3 classes.
 plus=sorted(np.flatnonzero(sg==1));minus=sorted(np.flatnonzero(sg==-1))
 def orbit(l):
  f=faces[l[0]]
  return [faces.index(canon((x+k)%7 for x in f))for k in range(7)]
 plus=orbit(plus);minus=orbit(minus)
 shifts=[]
 for k in range(3):
  ids=np.flatnonzero((abs(C[plus[0]])!=0)&(classes==k));assert len(ids)==1
  j=next(i for i in minus if abs(C[i,ids[0]])>0)
  s=minus.index(j);shifts.append(s)
  for i in range(7):assert int(sum(abs(C[plus[i],classes==k])*abs(C[minus[(i+s)%7],classes==k])))==1
 # Native dual-cycle basis and actual period coordinates. C columns orient
 # dual edges from the + face to the - face.
 ddual=[];u=[];v=[]
 for j,(a,b) in enumerate(edges):
  fp=int(np.flatnonzero(C[:,j]==1)[0]);fm=int(np.flatnonzero(C[:,j]==-1)[0])
  ddual.append((sum(np.array(D[(z-a)%7]) for z in faces[fm])-sum(np.array(D[(z-a)%7]) for z in faces[fp]))/3)
  u.append(fp);v.append(fm)
 ddual=np.array(ddual)
 parent={0:None};tree=[]
 while len(parent)<14:
  for e,(i,j) in enumerate(zip(u,v)):
   if i in parent and j not in parent:parent[j]=i;tree.append(e)
   elif j in parent and i not in parent:parent[i]=j;tree.append(e)
 chords=[j for j in range(21)if j not in tree]
 # Solve fundamental circulation with each chord=1 (drop one incidence row).
 Z=np.zeros((21,len(chords)));Z[chords]=np.eye(len(chords))
 Z[tree]=np.linalg.solve(C[1:,tree],-C[1:,chords])
 assert np.array_equal(C@Z,np.zeros((14,8)))
 Per=np.array([[7,-2],[0,1]],float)
 periods=Z.T@ddual@np.linalg.inv(Per).T
 assert np.max(abs(periods-np.rint(periods)))<1e-10
 periods=np.rint(periods);assert np.linalg.matrix_rank(periods)==2
 # Exact rational Whitney mass at the seam. This certifies nonlocality
 # independently of the floating-point support threshold.
 import sympy as sp
 M0=sp.zeros(21)
 for f in faces:
  R=sp.Matrix([[0,0],*[list(D[(v-f[0])%7]) for v in f[1:]]])
  mat=sp.ones(1,3).col_join(R.T);gl=mat.inv()[:,1:]
  assert abs(sp.Matrix(R[1:,:]).det())==1
  lm=sp.ones(3)/24+sp.eye(3)/24
  le=list(combinations(range(3),2));ids=[ei[e]for e in combinations(f,2)]
  for ii,(i,j) in enumerate(le):
   for kk,(k,l) in enumerate(le):
    M0[ids[ii],ids[kk]]+=lm[i,k]*gl[j,:].dot(gl[l,:])-lm[i,l]*gl[j,:].dot(gl[k,:])-lm[j,k]*gl[i,:].dot(gl[l,:])+lm[j,l]*gl[i,:].dot(gl[k,:])
 Cd=sp.Matrix(C.astype(int));D0=Cd*M0.inv()*Cd.T
 assert sum(D0[i,j]!=0 and adj[i,j]==0 for i,j in combinations(range(14),2))==70
 W0=sp.Matrix(W.astype(int));P0=sp.Matrix([[7,-2],[0,1]])
 K0=P0.inv()*W0.T*M0*W0*P0.inv().T
 assert K0==sp.Matrix([[sp.Rational(5,7),2],[2,7]]) and K0.det()==1
 # No integer harmonic star in this family: n=K22, m=K12,
 # n^2-(2n-7m)^2=49. All positive integer factor pairs enumerated.
 star_candidates=[]
 for a in (1,7,49):
  c=49//a
  n=(a+c)//2;d=(c-a)//2
  if (2*n-d)%7==0:star_candidates.append((n,(2*n-d)//7))
 assert star_candidates==[(7,2)] and K0[0,0].q==7
 results=[]
 for b in [-.9,-.5,-.2,-.05,-.001,0,.001,.05,.2,.5,.9,.99]:
  g=np.array([[1.,b],[b,1.]]) / np.sqrt(1-b*b) # fixed determinant, so exact fixed area
  gi=np.linalg.inv(g)
  A=np.zeros((21,21))
  vol=0.
  for f in faces:
   R=np.vstack((np.zeros(2),np.array([D[(v-f[0])%7]for v in f[1:]])))
   J=np.vstack([np.ones(3),R.T]);gl=np.linalg.inv(J)[:,1:] # each row grad lambda
   ar=abs(np.linalg.det(R[1:]))*np.sqrt(np.linalg.det(g))/2
   vol+=ar
   lm=np.full((3,3),ar/12);np.fill_diagonal(lm,ar/6)
   local=np.zeros((3,3));le=list(combinations(range(3),2))
   for ii,(i,j) in enumerate(le):
    for kk,(k,l) in enumerate(le):
     local[ii,kk]=lm[i,k]*(gl[j]@gi@gl[l])-lm[i,l]*(gl[j]@gi@gl[k])-lm[j,k]*(gl[i]@gi@gl[l])+lm[j,l]*(gl[i]@gi@gl[k])
   ids=[ei[e]for e in combinations(f,2)]
   A[np.ix_(ids,ids)]+=local
  diag=np.array([1+b if k!=2 else -b for k in classes])/np.sqrt(1-b*b)
  L=B.T@A@B
  Lcot=B.T@np.diag(diag)@B
  invA=np.linalg.inv(A);Ld=C@invA@C.T
  ef=np.linalg.eigvalsh(L);em=np.linalg.eigvalsh(A);ed=np.linalg.eigvalsh(Ld)
  assert ef[1]>0 and em[0]>0 and ed[1]>0
  assert np.max(abs(L-Lcot))<1e-10
  assert np.max(abs(W.T@A@W-vol*gi))<1e-10
  assert np.max(abs(B.T@A@W))<1e-10
  assert np.max(abs(C@W))<1e-10
  K= np.linalg.inv(Per)@W.T@A@W@np.linalg.inv(Per).T
  J0=np.array([[0.,-1.],[1.,0.]])
  Sstar=np.linalg.lstsq(periods,Z.T@A@W@np.linalg.inv(Per).T,rcond=None)[0]
  assert np.max(abs(Sstar@Sstar+np.eye(2)))<1e-10
  assert np.max(abs(periods@Sstar-Z.T@A@W@np.linalg.inv(Per).T))<1e-10
  assert abs(np.linalg.det(K)-1)<1e-10
  assert np.max(abs(Sstar+J0@K))<1e-10
  assert np.max(abs(K-np.array([[(5-4*b)/7,2-b],[2-b,7]])/np.sqrt(1-b*b)))<1e-10
  row=dict(harmonic_period_energy=K.tolist(),harmonic_period_star=Sstar.tolist(),harmonic_star_square_residual=float(np.max(abs(Sstar@Sstar+np.eye(2)))),harmonic_star_dual_residual=float(np.max(abs(periods@Sstar-Z.T@A@W@np.linalg.inv(Per).T))),harmonic_star_period=2*np.pi,whitney_vs_circumcentric_harmonic_residual=float(np.max(abs(A@W-np.diag(diag)@W))),b=b,area=vol,primal_gap=float(ef[1]),whitney_Hodge_min=float(em[0]),whitney_dual_gap=float(ed[1]),cotan_identity_residual=float(np.max(abs(L-Lcot))),
      harmonic_gram_residual=float(np.max(abs(W.T@A@W-vol*gi))),
      reciprocal_dense_nonneighbor_pairs=int(sum(abs(Ld[i,j])>1e-8 and not adj[i,j] for i,j in combinations(range(14),2))),
      harmonic_closed_residual=float(np.max(abs(C@W))),harmonic_coclosed_residual=float(np.max(abs(B.T@A@W))))
  if b:
   r=np.array([1/diag[np.flatnonzero(classes==i)[0]]for i in range(3)])
   S=sum(r);four=[]
   for n in range(7):
    z=sum(r*np.exp(2j*np.pi*n*np.array(shifts)/7))
    four +=[float(S-abs(z)),float(S+abs(z))]
   Ldual=C@np.diag(1/diag)@C.T
   ev=np.linalg.eigvalsh(Ldual)
   assert max(abs(ev-np.sort(four)))<1e-8
   inertia=[int(sum(ev<-1e-8)),int(sum(abs(ev)<=1e-8)),int(sum(ev>1e-8))]
   assert inertia==([0,1,13] if b<0 else [7,1,6])
   row.update(cotan_dual_inertia=inertia,cotan_dual_min=float(ev[0]),cotan_dual_spectral_fourier_residual=float(max(abs(ev-np.sort(four)))))
  else:row.update(cotan_dual_singularity_count=int(sum(diag==0)))
  results.append(row)
 return dict(vertices=7,edges=21,faces=14,dual_direction_shifts=shifts,blocked_2_2_flips=21,exact_seam_nonneighbor_pairs=70,exact_seam_period_K=[[str(K0[i,j])for j in range(2)]for i in range(2)],integer_star_candidates=star_candidates,results=results)

if __name__=='__main__':
 M,c,rows,patterns=census()
 assert sum(c.values())==1008 and all(key[1]for key in c)
 local=local_census(M,rows)
 growth=growth_hessian(4);assert growth['As']==4 and growth['Bs']==10
 assert all(abs(x['volume']-growth['moves'][0]['volume'])<1e-9 for x in growth['moves'])
 out=dict(scope="actual periodic flat 3D torus Regge Hessian and 2D primal-dual metric response; supplied comparator",local_regge_factors=local,global_growth=growth,dual_metric=dual_model())
 print(json.dumps(out,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x)))
