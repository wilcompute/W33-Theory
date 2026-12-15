"""Actual streaming concatenated encoder, and exhaustive same-check double
fault containment via two independent cat verification rounds."""
import numpy as np,itertools as it,json,math
from collections import Counter,defaultdict
from toe_20261215_concat_distance9_recovery import code,sym,rank3,wt
from toe_20261215_double_round_recovery import input_data
from pathlib import Path
P=Path(__file__).parent
def propagate(x,z,g):
 typ,us,p=g;a=us[0]
 if typ=='F':x[...,a],z[...,a]=(-z[...,a])%3,x[...,a].copy()
 elif typ=='SUM':
  b=us[1];x[...,b]=(x[...,b]+p*x[...,a])%3;z[...,a]=(z[...,a]-p*z[...,b])%3
 elif typ=='CZ':
  b=us[1];z[...,a]=(z[...,a]+p*x[...,b])%3;z[...,b]=(z[...,b]+p*x[...,a])%3
def faults(g):
 typ,us,p=g
 if typ=='measureX':return [(0,1),(0,2)]
 if typ=='measureZ':return [(1,0),(2,0)]
 return [f for f in it.product(range(3),repeat=2*len(us)) if any(f)]
def cat(w,rounds):
 n=w;cat=list(range(n,2*n));ver=[list(range(2*n+r*(n-1),2*n+(r+1)*(n-1))) for r in range(rounds)];flat=sum(ver,[]);N=2*n+len(flat)
 ops=[('prep',(j,),0) for j in cat+flat]+[('F',(cat[0],),0)]
 ops += [('SUM',(cat[0],j),1) for j in cat[1:]]
 for vs in ver:
  for j,v in zip(cat[1:],vs):ops += [('SUM',(cat[0],v),1),('SUM',(j,v),2)]
 ops += [('SUM',(j,i),1) for i,j in enumerate(cat)]
 ops += [('measureX',(j,),0) for j in cat]+[('measureZ',(j,),0) for j in flat]
 # compute impulse responses from reverse symplectic columns, final data plus ver flag.
 D=2*n+len(flat);T=np.zeros((2*N,D),dtype=np.int16)
 for j in range(n):T[j,j]=T[N+j,n+j]=1
 for i,j in enumerate(flat):T[j,2*n+i]=1
 by=defaultdict(Counter);samezero=0;single=Counter();allfault=0
 for l in range(len(ops)-1,-1,-1):
  typ,us,p=ops[l];fs=np.array(faults(ops[l]),dtype=np.int16)
  cols=[u+q*N for u in us for q in (0,1)]
  R=fs@T[cols]%3
  for a in R:
   flag=bytes(a[2*n:].astype(np.int8));d=bytes(a[:2*n].astype(np.int8));by[flag][d]+=1
   if not any(flag):
    x=a[:n];z=a[n:2*n];m=min(np.count_nonzero(((x-k)%3)|z) for k in range(3));single[int(m)]+=1
  # same location pairs excluded from counts; zero flags imply sum is a single Pauli.
  C=Counter(bytes(a[2*n:].astype(np.int8)) for a in R)
  samezero+=(sum(v*C[bytes((-np.frombuffer(k,dtype=np.int8)%3).astype(np.int8))] for k,v in C.items())-C[bytes(len(flat))])//2
  allfault+=len(R)
  # T before op: transform elementary input faults across operation then tail.
  if typ=='F':
   a=us[0];T[[a,a+N]]=np.array([T[a+N],-T[a]])%3
  elif typ=='SUM':
   a,b=us;T[a]=(T[a]+p*T[b])%3;T[b+N]=(T[b+N]-p*T[a+N])%3
 zero=bytes(len(flat));Z=by[zero];accepted0=sum(Z.values());assert max(single)<=1
 # Any pair of zero flags has residual<=2 by the independently checked single lemma.
 accept=math.comb(accepted0,2);bad=0;maxw=2;witness=None;nonzero_groups=0
 for k,D1 in by.items():
  if k==zero:continue
  nk=bytes((-np.frombuffer(k,dtype=np.int8)%3).astype(np.int8))
  if nk not in by or k>nk:continue
  assert k!=nk
  D2=by[nk];nonzero_groups+=1;accept+=sum(D1.values())*sum(D2.values())
  A=np.array([list(q) for q in D1],dtype=np.int16);B=np.array([list(q) for q in D2],dtype=np.int16);cnt=np.array(list(D2.values()),dtype=np.int64)
  for a,mul in zip(A,D1.values()):
   q=(a+B)%3;xs=q[:,:n];zs=q[:,n:];m=np.min(np.stack([np.count_nonzero(((xs-t)%3)|zs,axis=1) for t in range(3)]),axis=0)
   maxw=max(maxw,int(m.max()))
   bad+=int(mul*np.sum(cnt[m>2]))
   if np.any(m>2) and witness is None:witness={'flag':list(k),'first_data':a.tolist(),'second_data':B[np.flatnonzero(m>2)[0]].tolist(),'residual_weight':int(m.max())}
 assert accept>=samezero
 if rounds==2:assert bad==0,(w,bad)
 return {'weight':w,'verification_rounds':rounds,'fault_locations':len(ops),'single_faults':allfault,'single_accepted_weights':dict(single),'distinct_location_pairs_accepted':accept-samezero,'accepted_pairs_residual_gt2':bad,'max_accepted_residual_weight_upper':maxw,'nonzero_complementary_flag_groups':nonzero_groups,'witness_bad':witness,'ancillas_parallel':n+len(flat),'ancillas_sequential_reuse':2*n-1}
def encoder():
 A,C=input_data();G=A[:5,:5];S,reps,Q,L,weights=code()
 ops=[('F',(j,),0) for j in range(1,5)]+[('SUM',(j,0),2) for j in range(1,5)]
 ops += [('CZ',(i,j),int(G[i,j])) for i,j in it.combinations(range(5),2) if G[i,j]]
 # ancillas Z generators, input X/Z, propagate actual encoder.
 X=np.eye(10,dtype=int)[:5];Z=np.eye(10,dtype=int)[5:]
 B=np.vstack([Z[1:],X[0],Z[0]])
 for op in ops:propagate(B[:,:5],B[:,5:],op)
 assert rank3(B[:4])==4 and rank3(np.vstack([B[:4],S]))==4
 assert not np.any(sym(B[:4],B[4:])) and sym(B[4:],B[4:])[0,1]==1
 assert rank3(np.vstack([S,B[4]-np.r_[np.eye(5,dtype=int)[0],G[:,0]]]))==4
 assert rank3(np.vstack([S,B[5]-np.r_[np.zeros(5,int),np.ones(5,int)]]))==4
 # 100 carrier resource stabilizer (80 inner and 20 encoded graph generators)
 def enc(a):
  n=len(a)//2;R=np.array([reps[int(x),int(z)] for x,z in zip(a[:n],a[n:])]);return np.r_[R[:,:5].ravel(),R[:,5:].ravel()]
 inner=[]
 for b in range(20):
  for s in S:
   t=np.zeros((2,100),int);t[:,5*b:5*b+5]=s.reshape(2,5);inner.append(t.ravel())
 full=np.array(inner+[enc(np.r_[np.eye(20,dtype=int)[j],A[j]]) for j in range(20)])
 assert rank3(full)==100 and not np.any(sym(full,full))
 # ideal inner encoder Pauli fault audit, flag-free logical errors are explicitly counted.
 locs=[('prep',(j,),0) for j in range(1,5)]+ops;hist=Counter()
 for j,g in enumerate(locs):
  for f in faults(g):
   v=np.zeros(10,dtype=int)
   for i,a in enumerate(g[1]):v[a],v[a+5]=f[2*i:2*i+2]
   for op in locs[j+1:]:propagate(v[:5],v[5:],op)
   if np.any(sym(S,v)):hist['nonzero_inner_syndrome']+=1
   elif np.any(sym(B[4:],v)):hist['zero_inner_syndrome_logical']+=1
   else:hist['stabilizer']+=1
 prior=json.loads((P/'toe_20261215_emitter_compiler_results.json').read_text())['compiler']
 counts=Counter(g[0] for g in ops)
 return {'input_resource_20_carriers':True,'output_resource_100_carriers':True,'encoder_ops_per_carrier':dict(counts),'encoder_schedule':ops,'added_gates':{k:20*v for k,v in counts.items()},'added_ancilla_preparations':80,'full_stabilizer_rank':100,'full_graph_resource_weight_distribution':dict(Counter(wt(a) for a in full)),'full_stabilizer_generators':full.tolist(),'encoder_fault_counts':dict(hist),'base_stream_rank_peak':max(max(t['r'],t['s']) for t in prior['steps']),'added_live_ancillas_max':4,'scope':'Clifford circuit compilation; new local encoder after each emitted carrier, 4 fresh ancillas, no hardware timing or multi-fault emitter certification'}
def main():
 results={'encoder':encoder(),'cat_audits':[]}
 for w in [4,12,27]:
  for r in [1,2]:
   a=cat(w,r);results['cat_audits'].append(a);print('cat',w,r,a['accepted_pairs_residual_gt2'],a['distinct_location_pairs_accepted'],flush=True)
 return results
if __name__=='__main__':(P/'toe_20261215_encoded_stream_doublecat_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
