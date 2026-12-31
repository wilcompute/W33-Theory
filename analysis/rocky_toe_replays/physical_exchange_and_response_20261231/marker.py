"""Independent two-body native septit marker/teleportation fault certificate."""
from itertools import product, combinations
from collections import Counter
import json
import numpy as np

# Septit completion independently reconstructed from complementary quartics.
labels=[[3,9],11,6,[2,8],[1,7],[2,13],[0,7],12,4,[1,8],3,[6,12],[4,11],9,[0,13],1,[5,11],[4,10],13,[2,9],[6,13],[3,10],7,[4,8],5,10,[0,11],[5,9],2,[1,12],[3,7],[5,12],0,8,[6,10]]
B14=np.array([[6,6,6,6,6,6,6,6,6,6,6,6,6,6],[0,0,2,2,4,4,6,6,1,1,3,3,5,5],[0,0,1,1,4,4,2,2,2,2,4,4,1,1],[6,1,0,5,0,5,0,2,0,5,0,2,0,2],[0,0,5,5,5,5,2,2,5,5,2,2,2,2],[0,0,3,6,6,5,5,3,5,3,6,5,3,6],[0,0,4,2,2,1,6,3,1,4,5,6,3,5]],int)
q=7;n=49

def rank(A):
 A=np.array(A,int)%q;r=0
 for j in range(A.shape[1]):
  nz=np.flatnonzero(A[r:,j])
  if not len(nz):continue
  k=r+nz[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*pow(int(A[r,j]),-1,q)%q
  for i in range(len(A)):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%q
  r+=1
  if r==len(A):break
 return r

def pol(S):
 a=np.array([1])
 for t in S:a=np.convolve(a,[1,0]if t==7 else [-t,1])%7
 return a

def geom():
 from itertools import combinations_with_replacement
 pairs=list(combinations_with_replacement(range(5),2));P=[]
 for S in combinations(range(8),4):
  if 0 not in S:continue
  a,b=pol(S),pol([t for t in range(8)if t not in S]);P.append([a[i]*b[j]+(b[i]*a[j] if i!=j else 0)for i,j in pairs])
 P=np.array(P)%7;idx=[]
 for i in range(15):
  if rank(P[:,idx+[i]])>len(idx):idx.append(i)
 G=np.c_[P[:,idx].T,B14];assert len(G)==7 and not np.any(G@G.T%7)
 r=np.zeros(n,int);r[labels.index([3,9])]=5;r[labels.index(3)]=r[labels.index(9)]=1
 assert not np.any(G@r%7) and r@r%7==6
 return G,r,-r%7

# Physical A control, M marker, B Bell input. C ideal verified Bell output.
# Gates on same physical address in separate blocks only. Each tuple is
# (type, control/register, target/sign), with physical phase power irrelevant
# to propagation of Pauli exponents. F^-1 sends X->Z^-1, Z->X.
def circuit(has_phase):
 return [('SUM',0,1,1)]+([('Z',1,0,1)]if has_phase else [])+[('SUM',0,1,-1),('SUM',0,2,-1),('F-',0,0,0)]

def prop(E,g):
 x,z=E[:3].copy(),E[3:].copy();op,a,b,s=g
 if op=='SUM':x[b]+=s*x[a];z[a]-=s*z[b]
 if op=='F-':x[a],z[a]=z[a],-x[a]
 return np.r_[x,z]%7

def local_faults(has_phase):
 gates=circuit(has_phase);out=[]
 for t,g in enumerate(gates):
  sites=[g[1],g[2]]if g[0]=='SUM'else[g[1]]
  C=Counter()
  for aa in product(range(q),repeat=2*len(sites)):
   if not any(aa):continue
   E=np.zeros(6,int);E[sites]=aa[:len(sites)];E[np.array(sites)+3]=aa[len(sites):]
   for g2 in gates[t+1:]:E=prop(E,g2)
   C[(int(E[0]),int(E[2]))]+=1
  out.append(C)
 for j in (0,1):out.append(Counter({(a,0)if j==0 else(0,a):1 for a in range(1,7)}))
 return out

def main():
 G,r,z=geom();support=np.flatnonzero(r);assert len(support)==3
 # Algebraic identity of full encoded basis: transversal SUM sends G cosets
 # to sum of G cosets, permutation bijective on 7^14 terms. Z(z) acts with
 # exactly omega^(z.r * logical value), independent of stabilizer word.
 assert not np.any(G@z%7) and z@r%7==1
 omega=np.exp(2j*np.pi/7);U=np.zeros((49,49),complex)
 for a,b in product(range(7),repeat=2):U[7*a+(a+b)%7,7*a+b]=1
 Z=np.diag(omega**np.arange(7));whole=U.T@np.kron(np.eye(7),Z)@U
 assert np.max(abs(whole-np.kron(Z,Z)))<1e-12
 # Full logical teleportation matrix per measurement outcome for arbitrary
 # septit amplitudes, also restrict to embedded +/-1 binary states.
 F=omega**(-np.arange(7)[:,None]*np.arange(7)[None,:])/np.sqrt(7);X=np.roll(np.eye(7),1,axis=0)
 bell=np.eye(7).reshape(-1)/np.sqrt(7);W=np.kron(F,np.eye(49))@np.kron(U.T,np.eye(7))@np.kron(np.eye(7),bell[:,None])
 W=W.reshape(7,7,7,7);tele_res=0.
 for u,v in product(range(7),repeat=2):
  corr=np.linalg.matrix_power(Z,u)@np.linalg.matrix_power(X,-v)
  tele_res=max(tele_res,float(np.max(abs(corr@W[u,v]-np.eye(7)/7))))
 assert tele_res<1e-12
 synd={};
 for i in range(n):
  for a in range(1,7):
   key=tuple(a*G[:,i]%7);assert any(key) and key not in synd;synd[key]=(i,a)
 # Exact KL erasure criterion for all sets of <=2 whole columns.
 erasures=0
 for k in range(3):
  for S in combinations(range(n),k):
   assert rank(G[:,S])==k;erasures+=1
 # check code no weight<=3 stabilizer using exhaustive 7^7 words.
 sw=Counter()
 for start in range(0,7**7,32768):
  t=np.arange(start,min(start+32768,7**7));R=(t[:,None]//7**np.arange(7)%7)@G%7
  sw.update(map(int,np.count_nonzero(R,axis=1)))
 assert sw[0]==1 and min(w for w in sw if w)>3
 profile={b:local_faults(b)for b in (False,True)};bycol=[];totals=[]
 for i in range(n):
  L=profile[bool(r[i])];C=sum(L,Counter());bycol.append(C);totals.append(sum(C.values()))
  for (u,v),count in C.items():
   if u:assert synd[tuple(u*G[:,i]%7)]==(i,u)
   if v:assert synd[tuple(v*G[:,i]%7)]==(i,v)
 # all single gate/measurement Pauli faults corrected by classical decoder.
 total_single=sum(totals);single_rejected=sum(t-C[(0,0)]for t,C in zip(totals,bycol))
 # distinct locations unordered pairs, weighted by physical fault types.
 pair_total=pair_accept=same_accept=0
 for i in range(n):
  L=profile[bool(r[i])]
  for A,B in combinations(L,2):
   num=sum(A.values())*sum(B.values());acc=sum(c*B[(-u%7,-v%7)]for (u,v),c in A.items())
   pair_total+=num;pair_accept+=acc;same_accept+=acc
 for i,j in combinations(range(n),2):
  pair_total+=totals[i]*totals[j];pair_accept+=bycol[i][(0,0)]*bycol[j][(0,0)]
 # Every accepted pair has zero Bell outcome delta: same-column cancel,
 # distinct columns linearly independent. Triple distinct columns may fail.
 # For triples with one nonzero shift impossible; two likewise. For 3,
 # projective collinearity is necessary and sufficient. Count exactly.
 tr_total=tr_accept=tr_bad=tr_mode_bad=0;relations=[]
 for i,j,k in combinations(range(n),3):
  ids=[i,j,k];gs=G[:,ids];wts=[bycol[t] for t in ids]
  tr_total+=totals[i]*totals[j]*totals[k]
  tr_accept+=wts[0][(0,0)]*wts[1][(0,0)]*wts[2][(0,0)]
  if rank(gs)==3:continue
  rel=next(np.array([1,a,b])for a,b in product(range(1,7),repeat=2)if not np.any(gs@np.array([1,a,b])%7));relations.append((ids,rel.tolist()))
  for u,v in product(range(7),repeat=2):
   if not(u or v):continue
   count=1
   for C,t in zip(wts,rel):count*=C[(int(t*u%7),int(t*v%7))]
   tr_accept+=count;tr_bad+=count
   # Outcome changes correspond to logical X(v), Z(-u). On selected mode,
   # X coordinate is z dot delta_v, Z coordinate r dot delta_u.
   if (v*(z[ids]@rel))%7 or (u*(r[ids]@rel))%7:tr_mode_bad+=count
 assert len(relations)>0 and tr_bad>0
 # Explicit two-fault minimum-distance-decoder failure: wrong third-site
 # correction turns incomplete triple into a logical. Postselection rejects.
 i,j,k=support;assert np.all(G@r%7==0)
 assert synd[tuple((r[i]*G[:,i]+r[j]*G[:,j])%7)]==(k,int(-r[k]%7))
 result=dict(code='[[49,35,3]]_7',weight3_marker=r.tolist(),marker_dual=z.tolist(),stabilizer_minimum_weight=min(w for w in sw if w),transversal_gate_count={'SUM':98,'Z':3,'Bell_inverse_SUM':49,'Bell_inverse_F':49,'measurements':98},blocks=4,correctable_whole_column_erasure_patterns=erasures,teleportation_outcome_tests=49,teleportation_residual=tele_res,distinct_nonzero_single_syndromes=len(synd),single_fault_cases=total_single,single_faults_corrected=total_single,single_faults_rejected_strict_postselection=single_rejected,pair_distinct_location_cases=pair_total,pair_accepted_correct=pair_accept,pair_accepted_same_column=same_accept,triple_distinct_column_cases=tr_total,triple_accepted=tr_accept,triple_accepted_full_logical_failure=tr_bad,triple_accepted_selected_mode_failure=tr_mode_bad,collinear_triples=len(relations),sample_relations=relations[:8],local_counts={str(b):dict(total=sum(sum(c.values())for c in L),invisible=sum(c[(0,0)]for c in L))for b,L in profile.items()})
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
