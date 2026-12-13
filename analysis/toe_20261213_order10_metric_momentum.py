"""Uniform exact-loop sampler and finite-momentum balanced stress response at order ten."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_order10_census.py').read_text().split('counts=0;path_check=0;')[0])
from scipy.sparse.linalg import cg
import json
rng=np.random.default_rng(5122026);records=[];counts=[]
for group in groups.values():
 i,ci=group[0];_,v0,z,M,_=paths[i]
 stabrows=maps(M,z,M,z,candidates(ci,ci));K=len(stabrows)
 kappas=np.argmax(M.T@M[stabrows,:],axis=1)
 hist=Counter();mapcache={};rrcache={};ocache={};rows=[];taus=[];weights=[];seqs=[]
 for j,cj in group:
  pp,w,y,N,stq=paths[j];ky=key(N,y)
  if ky not in mapcache:
   ckey=tuple(cj)
   if ckey not in rrcache:rrcache[ckey]=candidates(ci,cj)
   mapcache[ky]=maps(M,z,N,y,rrcache[ckey],True)
  row=mapcache[ky];assert row is not None
  tau=np.argmax(M.T@N[row,:],axis=0)[row];code=int(tau@pow9)
  if code not in ocache:
   orb=np.unique(np.sum(np.take_along_axis(kappas,tau[stabrows],axis=1)*pow9,axis=1))
   for c in orb:ocache[int(c)]=orb
  orb=ocache[code];m=K//(stq*len(orb));assert m*stq*len(orb)==K
  for c in orb:hist[int(c)]+=m
  rows.append(row);taus.append(tau);weights.append(K//stq);seqs.append(pp)
 val=char_sum(hist);assert val>=0 and val%9==0
 if val:
  n=sum(weights);assert n==sum(hist.values())
  records.append((stabrows,kappas,np.array(rows),np.array(taus),np.array(weights),np.array(seqs),val/(9*n*n)))
  counts.append(fac//K*(val//9))
assert sum(counts)==22691064211200
print('sampler groups',len(counts),flush=True)
# Uniform draw from rooted closed ten-step paths: choose endpoint orbit by
# exact loop count, sample independent uniform paths at representative
# endpoint, reject relative permutations not 9-cycles. Random S9 moves
# endpoint uniformly within orbit. Root Weyl orbit is sampled independently.
Nsample=120000;num=rng.multinomial(Nsample,np.array(counts,dtype=float)/sum(counts))
# signed root lookup via base7 encoding
pow7=7**np.arange(9,dtype=np.int64);lut=np.zeros(7**9,dtype=np.uint8)
for j,a in enumerate(R):lut[(a+3)@pow7]=j;lut[(-a+3)@pow7]=j
# root permutation transport from base to each vertex
rootmap=np.full((len(X),120),-1,dtype=np.int16);rootmap[0]=np.arange(120)
for v0,x in enumerate(X):
 assert rootmap[v0,0]>=0
 for p,s in G:
  w=seen[(x[p]*s).tobytes()]
  if rootmap[w,0]<0:rootmap[w]=p[rootmap[v0]]
assert np.all(rootmap>=0)
seqout=[];tries=0
for target,rec in zip(num,records):
 if target==0:continue
 sr,kap,rows,taus,weights,seqs,prob=rec
 p=weights/weights.sum();left=target
 while left:
  batch=min(200000,max(1000,int(1.25*left/prob)))
  i,j=rng.choice(len(p),size=(2,batch),p=p);k,l=rng.integers(len(sr),size=(2,batch))
  ti=np.take_along_axis(kap[k],np.take_along_axis(taus[i],sr[k],axis=1),axis=1)
  tj=np.take_along_axis(kap[l],np.take_along_axis(taus[j],sr[l],axis=1),axis=1)
  h=np.take_along_axis(np.argsort(tj,axis=1),ti,axis=1)
  pos=h[:,0];ok=pos!=0
  for _ in range(7):pos=h[np.arange(batch),pos];ok&=pos!=0
  ix=np.flatnonzero(ok)[:left];tries+=batch
  if not len(ix):continue
  i,j,k,l=i[ix],j[ix],k[ix],l[ix]
  sigma=rng.random((len(ix),9)).argsort(axis=1)
  a=np.take_along_axis(np.take_along_axis(rows[i],sr[k],axis=1),sigma,axis=1)
  b=np.take_along_axis(np.take_along_axis(rows[j],sr[l],axis=1),sigma,axis=1)
  pp=lut[np.sum((np.take_along_axis(R[seqs[i]],a[:,None,:],axis=2)+3)*pow7,axis=2)]
  qq=lut[np.sum((np.take_along_axis(R[seqs[j]],b[:,None,:],axis=2)+3)*pow7,axis=2)]
  seqout.append(np.column_stack([pp,qq[:,::-1]]));left-=len(ix)
seq=np.concatenate(seqout);assert len(seq)==Nsample
# Map root to uniformly sampled native vertex.
starts=rng.integers(len(X),size=Nsample);seq=np.take_along_axis(rootmap[starts],seq,axis=1)
print('accepted loops',Nsample,'proposals',tries,flush=True)
# native stress lift, midpoint convention
exec(Path(__file__).with_name('toe_20261213_balanced_metric_stress.py').read_text().split('# Homogeneous stress susceptibility')[0])
edge=np.full((n,120),-1,dtype=np.int32);edge[v,r]=np.arange(E);edge[w,r]=np.arange(E)
state=starts.copy();z=np.zeros((Nsample,9));edges=np.zeros((Nsample,10),int);anchor=np.zeros((Nsample,10))
for j in range(10):
 rr=seq[:,j];ee=edge[state,rr];assert np.all(ee>=0)
 edges[:,j]=ee;anchor[:,j]=z@h-(state!=v[ee])*(a[ee]@h)
 z+=X[state,rr,None]*R[rr]/3;state=perms[rr,state]
assert np.array_equal(state,starts) and np.max(abs(z))<1e-12
# exact holonomy audit of first 100 paths after transport; trace rank full.
for j in range(100):
 Gm=np.eye(9,dtype=np.int64)
 for rr in seq[j]:Gm=(9*np.eye(9,dtype=np.int64)-np.outer(R[rr],R[rr]))@Gm
 # at general vertex not coordinate permutation; characteristic fixed-space dimension 1 in R9
 assert np.linalg.matrix_rank(Gm.astype(float)/9**10-np.eye(9),tol=1e-7)==8
def lift(F):
 tr=np.trace(F);z=src(F-tr/8*P);u=A@z
 return (49/18)*(z-(R0@u).real/42)+tr/8
w1=lift(F0);w2=lift(F0@F0/2)
def coeff(t):
 return np.sum(w2[edges],axis=1)+.5*(abs(np.sum(t,axis=1))**2-np.sum(abs(t)**2,axis=1))
base=coeff(w1[edges]);exact=3690302579/5064969690
se=float(base.std(ddof=1)/np.sqrt(Nsample))
assert abs(base.mean()-exact)<5*se
rows=[]
for q in [.04,.08,.16,.32]:
 B=rig(q*h);Bt=B.conj().T;s=src(F0)*np.exp(.5j*q*(a@h))
 u,info=cg(Bt@B,Bt@s,rtol=2e-11,atol=1e-12,maxiter=400);assert info==0
 tq=s-B@u;tq*=21*n/np.vdot(s,tq).real
 assert np.linalg.norm(Bt@tq)<1e-6
 t=tq[edges]*np.exp(1j*q*anchor)
 delta=coeff(t)-base;der=delta/q**2
 row=dict(q=q,flat_subtracted_trace_coefficient_per_loop=float(delta.mean()),divided_by_q_squared=float(der.mean()),standard_error_over_q_squared=float(der.std(ddof=1)/np.sqrt(Nsample)),force_balance_residual=float(np.linalg.norm(Bt@tq)))
 rows.append(row);print(row,flush=True)
out=dict(sample_count=Nsample,proposal_count=tries,exact_uniform_sampling_from_compressed_path_orbits=True,
 homogeneous_sample_mean=float(base.mean()),homogeneous_standard_error=se,homogeneous_exact=exact,finite_q_rows=rows,
 scope='Uniform Monte Carlo from exact order-ten loop population (endpoint-orbit weighted rejection, uniform root and stabilizer). q response uses force-balanced linear stress and supplied homogeneous second-order term for real sinusoidal perturbation, normalized by cos² average; no exact complete finite-q census or nonlinear metric completion. Standard errors Monte Carlo only, not systematic physical uncertainties.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_order10_metric_momentum.json').write_text(json.dumps(out,indent=2))
