"""Exhaustive mixed streaming/encoder and complete verification Pauli faults.
Full-resource state verification, plus ideal distance-nine block decoder.
Single prep/encoder fault + one verifier circuit location, all pairs counted."""
import itertools as it,json,numpy as np,math
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
from toe_20261215_concat_distance9_recovery import code,sym,rank3,wt
from toe_20261215_double_round_recovery import input_data
from toe_20261215_encoded_stream_doublecat import faults,propagate
P=Path(__file__).parent
def prop(x,z,g):
 if g[0]=='NEG':x[...,g[1][0]]= -x[...,g[1][0]]%3;z[...,g[1][0]]= -z[...,g[1][0]]%3
 elif g[0]=='SWAP':
  a,b=g[1];x[...,[a,b]]=x[...,[b,a]];z[...,[a,b]]=z[...,[b,a]]
 else:propagate(x,z,g)
def setup():
 A,C=input_data();S,reps,Q,L,w=code();opt=json.loads((P/'toe_20261215_full_resource_check_optimizer_results.json').read_text())
 Cfull=np.vstack([C[:16],*[r['x'] for r in opt['optimal_basis']]])
 def enc(a):
  n=len(a)//2;R=np.array([reps[int(x),int(z)] for x,z in zip(a[:n],a[n:])]);return np.r_[R[:,:5].ravel(),R[:,5:].ravel()]
 inner=[]
 for b in range(20):
  for s in S:
   t=np.zeros((2,100),int);t[:,5*b:5*b+5]=s.reshape(2,5);inner.append(t.ravel())
 full=np.array(inner+[enc(np.r_[h,h@A%3]) for h in Cfull]);assert rank3(full)==100 and not np.any(sym(full,full))
 # generate actual emitter gates, then encode each emitted register locally
 compile=json.loads((P/'toe_20261215_emitter_compiler_results.json').read_text())['compiler']
 encops=json.loads((P/'toe_20261215_encoded_stream_doublecat_results.json').read_text())['encoder']['encoder_schedule']
 ops=[];mem=[];next0=0;nextenc=20;out=[None]*100
 def add(g):
  typ=g['type'];u=(mem[g['control']],mem[g['target']]) if typ=='SUM' else (mem[g['i']],mem[g['j']]) if typ in ['SWAP','CZ'] else (mem[g['i']],)
  ops.append((typ,u,g.get('power',0),'stream'))
 for s in compile['steps']:
  for g in s['pre']:add(g)
  if s['case']=='Fourier-fresh':
   mem.append(next0);next0+=1;ops.append(('prep',(mem[-1],),0,'stream'))
  add({'type':'F','i':len(mem)-1})
  for g in s['phaseControls']:add({'type':'CZ','i':g['i'],'j':len(mem)-1,'power':g['power']})
  for k in range(s['extraZero']):
   mem.append(next0);next0+=1;ops.append(('prep',(mem[-1],),0,'stream'))
  for g in s['post']:add(g)
  assert len(mem)==s['s']+1
  v=mem.pop();ids=[v]+list(range(nextenc,nextenc+4));nextenc+=4
  out[5*s['vertex']:5*s['vertex']+5]=ids
  ops.extend([('prep',(a,),0,'encoder') for a in ids[1:]])
  ops.extend((t,tuple(ids[a] for a in u),q,'encoder') for t,u,q in encops)
 assert next0==20 and nextenc==100 and not mem and len(set(out))==100
 # propagate all initial Z stabilizers through gates, with prep timing.
 X=np.zeros((100,100),int);Z=X.copy()
 for t,u,q,stage in ops:
  if t=='prep':Z[u[0],u[0]]=1
  else:prop(X,Z,(t,u,q))
 B=np.c_[X[:,out],Z[:,out]];assert rank3(B)==100 and not np.any(sym(full,B))
 return full,ops,out
def prep_patterns(full,ops,out):
 N=100;T=np.zeros((2*N,2*N),dtype=np.int16)
 for j,a in enumerate(out):T[a,j]=T[a+N,j+N]=1
 pats=defaultdict(Counter);cnt=Counter();witness={}
 for loc in range(len(ops)-1,-1,-1):
  t,u,q,stage=ops[loc];g=(t,u,q);fs=np.array(faults(g),dtype=np.int16);cols=[a+i*N for a in u for i in (0,1)]
  E=fs@T[cols]%3;SY=sym(full,E).T.astype(np.int8)
  for k,(e,s) in enumerate(zip(E,SY)):
   key=s.tobytes();pats[key][stage]+=1;cnt[stage]+=1
   witness.setdefault(key,(e.astype(np.int8),loc,stage,fs[k].tolist()))
  a=u[0]
  if t=='F':T[[a,a+N]]=np.array([T[a+N],-T[a]])%3
  elif t=='NEG':T[[a,a+N]]= -T[[a,a+N]]%3
  elif t=='SUM':
   b=u[1];T[a]=(T[a]+q*T[b])%3;T[b+N]=(T[b+N]-q*T[a+N])%3
  elif t=='CZ':
   b=u[1];T[a]=(T[a]+q*T[b+N])%3;T[b]=(T[b]+q*T[a+N])%3
  elif t=='SWAP':
   b=u[1];T[[a,b]]=T[[b,a]];T[[a+N,b+N]]=T[[b+N,a+N]]
 return pats,cnt,witness
@lru_cache(None)
def cat_patterns(w):
 n=w;cat=list(range(n,2*n));ver=list(range(2*n,3*n-1));N=3*n-1
 ops=[('prep',(j,),0) for j in cat+ver]+[('F',(cat[0],),0)]
 ops += [('SUM',(cat[0],j),1) for j in cat[1:]]
 for j,v in zip(cat[1:],ver):ops += [('SUM',(cat[0],v),1),('SUM',(j,v),2)]
 ops += [('SUM',(j,i),1) for i,j in enumerate(cat)]
 ops += [('measureX',(j,),0) for j in cat]+[('measureZ',(j,),0) for j in ver]
 T=np.zeros((2*N,2*n+1+len(ver)),dtype=np.int16)
 for j in range(n):T[j,j]=T[j+N,j+n]=1
 for j in cat:T[j+N,2*n]=2 # record m = -sum z(cat)
 for i,j in enumerate(ver):T[j,2*n+1+i]=1
 out=Counter();total=0
 for t,u,q in reversed(ops):
  fs=np.array(faults((t,u,q)),dtype=np.int16);R=fs@T[[a+i*N for a in u for i in (0,1)]]%3;total+=len(R)
  for a in R:
   if np.any(a[2*n+1:]):continue
   x=a[:n];z=a[n:2*n]
   assert min(np.count_nonzero(((x-k)%3)|z) for k in range(3))<=1
   # quotient by uniform measured stabilizer to obtain actual <=1 data representative
   k=min(range(3),key=lambda k:np.count_nonzero(((x-k)%3)|z))
   d=np.r_[(x-k)%3,z];out[bytes(np.r_[d,a[2*n]].astype(np.int8))]+=1
  a=u[0]
  if t=='F':T[[a,a+N]]=np.array([T[a+N],-T[a]])%3
  elif t=='SUM':
   b=u[1];T[a]=(T[a]+q*T[b])%3;T[b+N]=(T[b+N]-q*T[a+N])%3
 return out,total
def check_patterns(full,k):
 h=full[k];x=h[:100];z=h[100:];idx=np.flatnonzero(x|z);w=len(idx);cat,total=cat_patterns(w)
 # map canonical local X into measured P, choose local Z partner preserving symplectic form.
 X=x[idx];Z=z[idx];A=np.array([0 if a else (-pow(int(b),-1,3))%3 for a,b in zip(X,Z)]);B=np.array([pow(int(a),-1,3) if a else 0 for a in X])
 assert np.all((X*B-Z*A)%3==1)
 by=Counter();wit={}
 for d,n in cat.items():
  q=np.frombuffer(d,dtype=np.int8);e=np.zeros(200,dtype=np.int8);e[idx]=(q[:w]*X+q[w:2*w]*A)%3;e[idx+100]=(q[:w]*Z+q[w:2*w]*B)%3
  s=sym(full,e)[:,0].astype(np.int8);rec=s.copy();rec[:k]=0;rec[k]=q[-1]
  # after measurement, all later syndromes see e. Earlier zero.
  by[(rec.tobytes(),s.tobytes())]+=n;wit[s.tobytes()]=e
 return by,total,wit
def decoder(full):
 tables=[];keys=[];local=[]
 for b in range(4):
  ids=list(range(20*b,20*b+20))+list(range(80+4*b,80+4*b+4))
  # full local check rows for 25 carriers contiguous
  cols=list(range(25*b,25*b+25))+list(range(100+25*b,100+25*b+25));Q=full[np.ix_(ids,cols)]
  assert rank3(Q)==24
  P0=[];sites=[]
  for j in range(25):
   for x,z in it.product(range(3),repeat=2):
    if x or z:
     a=np.zeros(50,dtype=np.int8);a[j]=x;a[25+j]=z;P0.append(a);sites.append(j)
  E=np.array(P0);sy=sym(Q,E).T.astype(np.int8);d={bytes(24):np.zeros(50,dtype=np.int8)}
  for e,s in zip(E,sy):d[s.tobytes()]=e
  for i,j in it.combinations(range(len(E)),2):
   if sites[i]==sites[j]:continue
   s=((sy[i]+sy[j])%3).tobytes();d.setdefault(s,(E[i]+E[j])%3)
  tables.append(d);keys.append(np.array([list(k) for k in d],dtype=np.int8));local.append(ids)
 @lru_cache(None)
 def dec(b,s):
  d=tables[b];k=keys[b];z=d.get(s)
  if z is not None:return z
  val=np.frombuffer(s,dtype=np.int8)
  for a in k:
   v=d.get(((val-a)%3).tobytes())
   if v is not None:return (d[a.tobytes()]+v)%3
  return None
 def classify(s):
  s=np.frombuffer(s,dtype=np.int8)
  if not np.any(s):return 'accepted_exact'
  e=np.zeros(200,dtype=np.int8)
  for b in range(4):
   q=dec(b,s[local[b]].tobytes())
   if q is None:return 'accepted_decoder_reject'
   e[25*b:25*b+25]=q[:25];e[100+25*b:100+25*b+25]=q[25:]
  return 'accepted_correctable' if np.array_equal(sym(full,e)[:,0],s) else 'accepted_logical_bad'
 return classify
def main():
 full,ops,out=setup();pat,cnt,wit=prep_patterns(full,ops,out);classify=decoder(full)
 counts=Counter();stages=defaultdict(Counter);accepted_unique=set();bad=[];badmap=Counter();singleprep=Counter()
 for s,v in pat.items():singleprep['accepted_exact' if not any(s) else 'rejected']+=sum(v.values())
 # all two preparation faults with ideal verification: reject or stabilizer. Count equality via syndrome.
 # exact pair count excluding same location unavailable from aggregated syndrome; compute mixed only, two-prep structural.
 singlecheck=Counter();verall=0;veracc=0
 for k in range(100):
  rec,total,witc=check_patterns(full,k);verall+=total;veracc+=sum(rec.values())
  for (r,s),v in rec.items():
   # ideal prep: record must all-zero
   if not any(r):singlecheck[classify(s)]+=v
   want=(-np.frombuffer(r,dtype=np.int8)%3).tobytes();pre=pat.get(want)
   if pre is None:continue
   residual=((np.frombuffer(want,dtype=np.int8)+np.frombuffer(s,dtype=np.int8))%3).tobytes()
   tag=classify(residual);accepted_unique.add(residual)
   for stage,n in pre.items():stages[stage][tag]+=n*v;counts[tag]+=n*v
   if 'bad' in tag or 'reject' in tag:
    badmap[residual]+=sum(pre.values())*v
    if len(bad)<10:bad.append({'check':k,'status':tag,'prep_syndrome':list(want),'check_data_syndrome':list(s),'prep_fault':wit[want][1:],'prep_error':wit[want][0].tolist(),'check_error':witc[s].tolist(),'multiplicity':sum(pre.values())*v})
  if k%20==0:print('check',k,'mixed',dict(counts),flush=True)
 N=sum(cnt.values());total=N*verall;counts['cat_reject']=N*(verall-veracc);counts['verification_reject']=total-counts['cat_reject']-sum(v for k,v in counts.items() if k.startswith('accepted_'))
 return {'prep_locations':len(ops),'prep_fault_count_by_stage':dict(cnt),'prep_unique_resource_syndromes':len(pat),'prep_single_faults':dict(singleprep),'verifier_locations_checks':100,'verifier_single_faults':verall,'verifier_single_accepted_cat':veracc,'verifier_single_full_postselection':dict(singlecheck),'mixed_total':total,'mixed_counts':dict(counts),'mixed_accepted_by_preparation_stage':{k:dict(v) for k,v in stages.items()},'unique_accepted_residual_syndromes':len(accepted_unique),'bad_witnesses':bad,'malignant_residual_supports':[{'support':[[i,v] for i,v in enumerate(q) if v],'multiplicity':n} for q,n in sorted(badmap.items())],'two_prep_scope':'any pair with ideal full rank resource verification either rejected or resource stabilizer; no numeric same-location count','scope':'all preparation stream/encoder one fault plus one complete resource verification Pauli location; ideal 25-carrier block decoder; no recovery faults after verification combined with nonideal resource, idles/loss/leakage, or hardware'}
if __name__=='__main__':(P/'toe_20261215_mixed_encoded_faults_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
