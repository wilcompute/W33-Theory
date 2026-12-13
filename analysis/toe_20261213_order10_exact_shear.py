"""Exact full order-ten orbit-averaged shear via weighted exterior character transforms."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_order10_census.py').read_text().split('counts=0;path_check=0;')[0])
from fractions import Fraction as F
# Integer native stress lift: M numerator before gcd reduction.
n=len(X);r,v=np.where(~fixed);w=perms[r,v];sg=X[v,r]
take=v<w;r,v,w,sg=r[take],v[take],w[take],sg[take]
a=sg[:,None]*R[r];E=len(v);P9=9*np.eye(9,dtype=np.int64)-np.ones((9,9),dtype=np.int64)
S=4*a[:,:,None]*a[:,None,:]-P9
u=np.zeros((n,9,9,9),dtype=np.int64)
for k in range(9):
 np.add.at(u[:,k],v,-a[:,k,None,None]*S)
 np.add.at(u[:,k],w,a[:,k,None,None]*S)
Mnum=49*(378*S-np.einsum('ei,eijk->ejk',a,u[w]-u[v]))
scale=244944;g=math.gcd(scale,int(np.gcd.reduce(Mnum.ravel())));scale//=g;Mnum//=g
norm=int(np.sum(Mnum[0]*Mnum[0]));assert F(norm,scale**2)==F(1715,72)
assert np.all(np.sum(Mnum*Mnum,axis=(1,2))==norm)
edge=np.full((n,120),-1,dtype=np.int32);edge[v,r]=np.arange(E);edge[w,r]=np.arange(E)
def tensor(seq):
 v=0;T=np.zeros((9,9),dtype=np.int64)
 for r in seq:T+=Mnum[edge[v,r]];v=int(perms[r,v])
 return T
# Verify one witness against prior independently evaluated coefficient.
T=tensor([80,48,60,40,51,82,63,108,27,44])
assert F(10,8)+F(int(np.sum(T*T))-10*norm,35*scale**2)==F(883,810)
print('stress denominator',scale,'edge norm',str(F(norm,scale**2)),flush=True)
# Character transform: sum chi(ta^-1 tb) ||Ta+Tb||²
# = 2 sum_p coeff_p [<A_count,A_norm> + sum_ab ||A_tensor_ab||²].
def weighted_char(hist,ts,ns):
 codes=np.array(list(hist),dtype=np.int64);wt=np.array(list(hist.values()),dtype=np.int64)
 pp=(codes[:,None]//pow9%9).astype(np.int8)
 weights=np.column_stack([wt,np.array([ns[c] for c in hist],dtype=np.int64),np.array([ts[c].ravel() for c in hist],dtype=np.int64)])
 ans=0;cnt=0
 for p,S in enumerate(sets):
  D=len(S);cs=0;ss=0
  for s in S:
   v=pp[:,s];mask=np.sum(1<<v.astype(np.int64),axis=1)
   inv=sum((v[:,a]>v[:,b]).astype(np.int64) for a in range(p) for b in range(a+1,p))
   inv=np.broadcast_to(inv,(len(pp),));sign=1-2*(inv%2)
   A=np.zeros((D,83),dtype=np.int64)
   np.add.at(A,bitlookup[p][mask],weights*sign[:,None])
   cs+=sum(int(x)**2 for x in A[:,0])
   ss+=sum(int(x)*int(y) for x,y in zip(A[:,0],A[:,1]))+sum(int(x)**2 for x in A[:,2:].ravel())
  coeff=(-1)**p*(9-2*p);cnt+=coeff*cs;ans+=2*coeff*ss
 return cnt,ans
total=0;count=0;ng=0
for group in groups.values():
 i,ci=group[0];_,v,z,M,_=paths[i]
 stabrows=maps(M,z,M,z,candidates(ci,ci));K=len(stabrows)
 kappas=np.argmax(M.T@M[stabrows,:],axis=1)
 hist=Counter();mapcache={};rrcache={};ocache={};members=[]
 for j,cj in group:
  pp,w,y,N,stq=paths[j];ky=key(N,y)
  if ky not in mapcache:
   ckey=tuple(cj)
   if ckey not in rrcache:rrcache[ckey]=candidates(ci,cj)
   mapcache[ky]=maps(M,z,N,y,rrcache[ckey],True)
  row=mapcache[ky];assert row is not None
  tau=np.argmax(M.T@N[row,:],axis=0)[row];code=int(tau@pow9)
  if code not in ocache:
   image=np.sum(np.take_along_axis(kappas,tau[stabrows],axis=1)*pow9,axis=1)
   orbit,inds=np.unique(image,return_index=True)
   # r maps canonical tau to orbit element. Stabilizer of canonical tau.
   rec=dict(orbit=orbit,rows=stabrows[inds],fix=stabrows[image==code],T=np.zeros((9,9),dtype=np.int64),U=0)
   for c,ix in zip(orbit,inds):ocache[int(c)]=(rec,np.argsort(stabrows[ix]))
  rec,inv=ocache[code];orb=rec['orbit'];assert K%(stq*len(orb))==0
  m=K//(stq*len(orb))
  for c in orb:hist[int(c)]+=m
  members.append((j,row,rec,inv,m))
 val=char_sum(hist)
 if val==0:continue
 # Aggregate in each canonical tau frame, then average across its stabilizer.
 # Since m=|fix|/stq, the rational average becomes integer after summing
 # individual fix actions and dividing by path stabilizer. To avoid per-path
 # averaging, collect m*T and divide once after averaging.
 for j,row,rec,inv,m in members:
  pp=paths[j][0];T=tensor(pp)[row,:][:,row];T=T[inv,:][:,inv]
  rec['T']+=m*T;rec['U']+=m*int(np.sum(T*T))
 ts={};ns={};seen=set()
 for c,(rec,inv) in ocache.items():
  if id(rec) in seen:continue
  seen.add(id(rec));rr=rec['fix'];T=rec['T']
  # Sum over stabilizer action on coordinate-pair indices.
  avg=T[rr[:,:,None],rr[:,None,:]].sum(0)
  assert np.all(avg%len(rr)==0)
  avg//=len(rr)
  for c,row in zip(rec['orbit'],rec['rows']):
   ts[int(c)]=avg[row,:][:,row];ns[int(c)]=rec['U']
 cnt,ans=weighted_char(hist,ts,ns);assert cnt==val and ans>=0
 total+=fac//K*ans;count+=fac//K*val;ng+=1
 print('weighted groups',ng,'count',count,'norm sum',total,flush=True)
expected=json.loads((Path(__file__).resolve().parents[1]/'data'/'toe_20261213_order10_census.json').read_text())
assert count==expected['exterior_trace_order10_per_vertex']
mean=F(total,count*scale**2)
shear=F(10,8)+(mean-10*F(norm,scale**2))/35
out=dict(stress_integer_denominator=scale,weighted_endpoint_orbits=ng,local_trace_order10=count,mean_loop_tensor_norm_squared=str(mean),mean_loop_shear_coefficient=str(shear),mean_loop_shear_decimal=float(shear),total_trace_shear_coefficient=str(count*shear),
 scope='Exact full local order-ten coefficient for homogeneous fixed-volume balanced stress path; W(E8) orbit average is valid after averaging all rooted vertices. Signed exterior virtual determinant starts with negative order-ten coefficient. No nonzero-q curvature or nonlinear Ward proof.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_order10_exact_shear.json').write_text(json.dumps(out,indent=2))
