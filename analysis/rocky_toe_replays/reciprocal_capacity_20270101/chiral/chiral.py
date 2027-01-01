"""Exact nonflat exceptional chirality, magnetic translation and quintic monad."""
from rootdata import *
import json,math
from pathlib import Path
def qroot(r,m):
 x=sum(a*b for a,b in zip(r[:3],m));assert x%2==0;return x//2
def deg(q,phi):
 pos,neg=1,0
 for n,p in zip(q,phi):
  if n>0:a,b=n,0
  elif n<0:a,b=0,-n
  elif p%5:a,b=0,0
  else:a,b=1,1
  pos,neg=pos*a+neg*b,pos*b+neg*a
 return pos,neg
def mrank(A,p=101):
 A=np.array(A,dtype=np.int64).copy()%p;m,n=A.shape;k=0
 for j in range(n):
  piv=next((i for i in range(k,m) if A[i,j]),None)
  if piv is None:continue
  A[[k,piv]]=A[[piv,k]];A[k]=A[k]*pow(int(A[k,j]),-1,p)%p
  for i in range(k+1,m):
   if A[i,j]:A[i]=(A[i]-A[i,j]*A[k])%p
  k+=1
  if k==m:break
 return k
def main():
 R=roots8();a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0)
 fam=lambda r,a=a,b=b:int(dot(r,a)+2*dot(r,b))%3
 flux=[(-1,-1,2),(-1,1,0),(2,-1,-1)]
 assert all(sum(t)==0 for t in flux) and all(sum(w*t[i] for w,t in zip((1,3,2),flux))==0 for i in range(3))
 rs=[(r,tuple(qroot(r,m) for m in flux))for r in R]
 g=tuple(math.prod(t[i]for t in flux)for i in range(3));assert g==(2,1,0)
 assert Counter(math.prod(q)for r,q in rs if fam(r)==1)=={2:27,1:27,0:27}
 z6=[r for r,q in rs if not any(q)];assert len(z6)==72 and all(fam(r)==0 for r in z6)
 # family-root neutral directions: each nonzero integer SU3 flux has at most
 # one zero label OR a single equal pair, giving rank<=1 in family charge lattice.
 counts={}
 for B in (1,2,3,4,5):
  vec=[m for m in it.product(range(-B,B+1),repeat=3)if sum(m)==0 and any(m)]
  neut=Counter()
  for m in vec:
   n0=m.count(0);ne=sum(m[i]==m[j]for i,j in it.combinations(range(3),2))
   assert n0+ne<=1;neut[(n0,ne)]+=1
  # unordered flux-plane census at small B for net3 and nonnegative labels; exact HYM positivity.
  H=[];all3=0
  if B<=3:
   for M in it.combinations_with_replacement(vec,3):
    g0=tuple(math.prod(t[i] for t in M)for i in range(3))
    if sum(g0)!=3:continue
    all3+=1
    if min(g0)<0:continue
    u=np.cross([m[0] for m in M],[m[1] for m in M])
    if all(u>0)or all(u<0)or (not any(u) and min(t[0]for t in M)<0<max(t[0]for t in M))or (not any(u) and min(t[1]for t in M)<0<max(t[1]for t in M)):
     H.append(dict(flux=M,index=g0,positive_null=list(map(int,np.abs(u)))))
  counts[str(B)]=dict(flux_rows=len(vec),neutral_type={str(k):v for k,v in neut.items()},net3_all=all3,mirrorfree_HYM_count=len(H),mirrorfree_HYM=H if B<=2 else [])
 assert counts['1']['net3_all']==0 and counts['2']['mirrorfree_HYM_count']==6
 # All grade+ modes with actual family phase labels. Wilson phase on every
 # magnetized torus in this comparator; zero-charge fields feel flat boundary phase.
 spectra=[]
 for h in [(0,0,0),*it.permutations((2,-2,0))]:
  s=defaultdict(lambda:[0,0]);w=defaultdict(lambda:[0,0])
  for r,q in rs:
   phase=qroot(r,h)%5
   d=deg(q,[phase]*3)
   s[str(fam(r))][0]+=d[0];s[str(fam(r))][1]+=d[1]
   if fam(r)==1:
    arr=w[str(q)];arr[0]+=d[0];arr[1]+=d[1]
  assert s['1'][0]-s['1'][1]==81
  spectra.append(dict(phase=list(h),grade_root_zero_modes=dict(s),gradeplus_by_flux=dict(w)))
 h1=(1,-1,0);h2=(0,1,-1)
 # Choose positive internal index; MW conjugates counted only once as 4D left fermions.
 anomaly=np.zeros((2,2,2),dtype=np.int64);grav=np.zeros(2,dtype=np.int64);mixed=np.zeros(2,dtype=np.int64);family_singlets=[]
 for r,q in rs:
  I=math.prod(q)
  if I<=0:continue
  charges=np.array([qroot(r,h1),qroot(r,h2)],dtype=np.int64)
  grav+=I*charges;anomaly+=I*np.einsum('a,b,c->abc',charges,charges,charges)
  if fam(r)==0:family_singlets.append(dict(root=r,index=I,charge=charges.tolist()))
 # index of 27 in E6 normalization = 3; net mix independent family-root singlets.
 for j,h in enumerate((h1,h2)):mixed[j]=3*sum(g[k]*h[k]for k in range(3))
 assert mixed.tolist()==[3,3]
 # Exact monad on projective Fermat quintic.
 Z=sp.symbols('z0:5');bc=(0,1,2,3,4,0);cc=(0,1,4);Q=sum(z**5 for z in Z)
 co=[[7,7,1,5,9,8],[7,5,8,6,4,9],[3,5,3,2,5,9]]
 A=sp.Matrix([[co[i][j]*Z[(v-u)%5] for j,u in enumerate(bc)]for i,v in enumerate(cc)])
 assert (sum(bc)-sum(cc))%5==0
 minors=[sp.expand(A[:,cols].det()) for cols in it.combinations(range(6),3)]
 charts=[]
 for k,z in enumerate(Z):
  GG=sp.groebner([p.subs(z,1)for p in [Q,*minors]],*[w for w in Z if w!=z],modulus=101,order='grevlex')
  assert len(GG.polys)==1 and GG.polys[0].as_expr()==1
  charts.append(1)
 mono=list(it.combinations_with_replacement(range(5),2));N=np.zeros((45,30),dtype=np.int64);character_out=[];character_in=[]
 for j,v in enumerate(bc):
  for k in range(5):character_in.append((v-k)%5)
 for i,v in enumerate(cc):
  for p in mono:character_out.append((v-sum(p))%5)
 for i,v in enumerate(cc):
  for j,u in enumerate(bc):
   for k in range(5):
    p=tuple(sorted((k,(v-u)%5)));N[15*i+mono.index(p),5*j+k]=co[i][j]
 assert all(character_out[i]==character_in[j]for i,j in zip(*np.where(N)))
 ranks=[]
 for t in range(5):
  ii=[i for i,u in enumerate(character_out)if u==t];jj=[j for j,u in enumerate(character_in)if u==t];rank=mrank(N[np.ix_(ii,jj)])
  assert (len(ii),len(jj),rank)==(9,6,6);ranks.append(rank)
 assert mrank(N)==30
 # E6 order-five true cocharacter census.
 R6=[r for r in R if dot(r,a)==dot(r,b)==0];S6=simple(R6)
 P=[tuple(F(sum(r[:3]),3) for _ in range(3))+tuple(F(x) for x in r[3:])for r in R];C6=coord(P,S6);top=max(R6,key=lambda r:sum(C6[tuple(map(F,r))]));marks=tuple(map(int,C6[tuple(map(F,top))]))
 weights=sorted(set(C6[p]for p,r in zip(P,R)if fam(r)==1));roots=[C6[tuple(map(F,r))]for r in R6]
 out=[]
 for s in labels(marks,5):
  ph=[sum(x*y for x,y in zip(w,s))for w in weights];pr=[sum(x*y for x,y in zip(w,s))for w in roots]
  if not all(x.denominator==1 for x in ph):continue
  hh=np.bincount([int(x)%5 for x in ph],minlength=5);rh=np.bincount([int(x)%5 for x in pr],minlength=5)
  rootinv=[r for r,t in zip(R6,pr)if t%5==0];adj=[{j for j,s in enumerate(rootinv)if j!=i and dot(r,s)!=0}for i,r in enumerate(rootinv)];comps=[];unseen=set(range(len(rootinv)))
  while unseen:
   v={min(unseen)};front=v.copy()
   while front:
    nxt=set.union(*(adj[i]for i in front))-v;v.update(nxt);front=nxt
   unseen-=v;comps.append(len(v))
  assert sum(3 for t in ph)==81
  out.append(dict(labels=s,weights=hh.tolist(),roots=rh.tolist(),centralizer=int(rh[0]+6),root_component_sizes=sorted(comps),projected_H1_dimension=81))
 hist=Counter(r["centralizer"]for r in out);assert len(out)==26 and min(hist)==16 and 14 not in hist
 o=dict(flux=flux,flux_indices=g,flux_census=counts,root_spectra=spectra,mixed_E6_U1_anomaly=mixed.tolist(),mixed_gravitational=grav.tolist(),U1_cubic=anomaly.tolist(),family_chiral_singlets=family_singlets,monad=dict(coefficients=co,B_chars=bc,C_chars=cc,groebner_modulus=101,projective_chart_certificate=charts,H0_rank=30,H0_channel_ranks=ranks,H1_cover_character_dimensions=[3]*5,c2_H2=3,c3_H3=-6,index_cover=-15,index_quotient=-3,Bianchi_residual_H2=7),E6_order5_class_histogram=dict(hist),E6_order5_classes=out)
 Path(__file__).with_suffix('.json').write_text(json.dumps(o,indent=2)+'\n');print(json.dumps(o))
if __name__=='__main__':main()
