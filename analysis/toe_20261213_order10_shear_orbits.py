"""Orbit-averaged homogeneous shear of surviving order-ten exterior loops."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_balanced_metric_stress.py').read_text(encoding='utf-8').split('# Homogeneous stress susceptibility')[0])
import json
# Stress lift tensor M_e: w_e(F)=<M_e,F>+tr F/8 (traceless M_e).
S=a[:,:,None]*a[:,None,:]-P/4
u=np.zeros((n,9,9,9))
for k in range(9):
 np.add.at(u[:,k],v,-a[:,k,None,None]*S)
 np.add.at(u[:,k],w,a[:,k,None,None]*S)
M=(49/18)*(S-np.einsum('ei,eijk->ejk',a,u[w]-u[v])/42)
assert np.max(abs(np.trace(M,axis1=1,axis2=2)))<1e-12
assert np.max(abs(np.einsum('eij,ij->e',M,F0)-(49/18)*t))<1e-12
norm=np.sum(M*M,axis=(1,2))
assert np.max(abs(norm-norm[0]))<1e-10
# W(E8) irreducibility on Sym^2_0: under S9 splits 8+27, extra reflection
# mixes them. Verify with diagonal compression of a standard vector.
x=np.arange(9)-4;D=P@np.diag(x)@P
rr=R[next(i for i,r in enumerate(R) if np.count_nonzero(r)==9)]
g0=np.eye(9)-np.outer(rr,rr)/9
Y=g0@D@g0
# diagonal traceless is S9-equivariant map; invert on standard subspace.
Y8=P@np.diag(np.diag(Y)*9/7)@P
assert np.linalg.norm(Y-Y8)>1e-6
edge=np.full((n,120),-1,dtype=int);edge[v,r]=np.arange(E);edge[w,r]=np.arange(E)
def loop(seq):
 state=0;inds=[];z=np.zeros(9,int);G=np.eye(9,dtype=np.int64)
 for rr in seq:
  ee=edge[state,rr];assert ee>=0;inds.append(ee)
  z+=X[state,rr]*R[rr];state=int(perms[rr,state])
  G=(9*np.eye(9,dtype=np.int64)-np.outer(R[rr],R[rr]))@G
 assert state==0 and not z.any()
 assert np.array_equal(G,9**10*np.eye(9,dtype=np.int64)[:,np.argmax(G,axis=0)])
 q=0;cyc=0
 while True:
  q=int(np.argmax(G[:,q]));cyc+=1
  if q==0:break
 if cyc!=9:return None
 Z=M[inds].sum(0);zz=float(np.sum(Z*Z))
 # w(s)=1+s<M,F0>+s²[<M,F0²/2>+1/8].
 # W(E8) average linear in traceless M vanishes, quadratic isotropic.
 c=10/8+(zz-10*norm[0])/35
 return dict(norm_squared_sum=zz,orbit_average_shear_coefficient=float(c),root_indices=list(map(int,seq)))
witness=loop([80,48,60,40,51,82,63,108,27,44]);assert witness
# Paired half paths from identical endpoint and translation (sample, not uniform loop sample).
act=np.array([np.flatnonzero(x) for x in X],dtype=np.int16);rng=np.random.default_rng(222)
rows=[]
for rep in range(5):
 N=300000;vv=np.zeros(N,dtype=int);z=np.zeros((N,9),dtype=np.int16);paths=np.zeros((N,5),dtype=np.uint8)
 for k in range(5):
  rr=act[vv,rng.integers(84,size=N)];paths[:,k]=rr
  z+=X[vv,rr,None]*R[rr];vv=perms[rr,vv]
 key=np.column_stack([vv,z]);order=np.lexsort(key.T[::-1]);ss=key[order]
 inds=np.flatnonzero(np.all(ss[1:]==ss[:-1],axis=1))
 rng.shuffle(inds)
 for j in inds[:3000]:
  b,c=order[j:j+2];seq=np.r_[paths[b],paths[c,::-1]]
  result=loop(seq)
  if result is not None:rows.append(result)
 print('batch',rep,'survivors',len(rows),flush=True)
assert rows
values=np.array([x['orbit_average_shear_coefficient'] for x in rows])
out=dict(edge_tensor_norm_squared=float(norm[0]),witness=witness,sampled_survivors=len(rows),sampled_shear_min=float(min(values)),sampled_shear_max=float(max(values)),sampled_shear_mean=float(values.mean()),positive=int(sum(values>0)),negative=int(sum(values<0)),sample_first_20=rows[:20],scope='Full W(E8)-orbit average for each certified local order-ten path; sampling collision pairs is not uniform and does not determine full action Hessian. Fixed stress-lift prescription. Each orbit coefficient is exact up to floating tensor arithmetic; no curvature Ward identity.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_order10_shear_orbits.json').write_text(json.dumps(out,indent=2))
