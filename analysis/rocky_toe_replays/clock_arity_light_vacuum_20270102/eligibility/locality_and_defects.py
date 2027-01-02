"""Nearest-label falsifier and exact single-defect Slater/transport identities."""
from dynamic_triples import geometry,triple_cayley,C
import math,itertools as it,json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh

def overlap_controls():
 N=6;tr,nb=triple_cayley(N);q=len(tr);occ={};paircounts={};maxEnergy=0.
 for i,j in it.product(range(q),repeat=2):
  x=np.r_[tr[i],tr[j]]
  if len(set(x))!=N-1:continue
  values,counts=np.unique(x,return_counts=True);label=values[counts==2][0]
  pair=tuple(np.flatnonzero(x==label));L,_,_,_=geometry(x)
  e,V=np.linalg.eigh(L);e0=float(e[:N].sum());maxEnergy=max(maxEnergy,abs(e0-(2-math.sqrt(2))))
  paircounts[pair]=paircounts.get(pair,0)+1
  if pair not in occ:occ[pair]=V[:,:N]
 assert sum(paircounts.values())==6480
 # Every conditional ground differs only through duplicated flag slots.
 base=geometry(np.arange(N))[0];_,S=np.linalg.eigh(base);V0=S[:,:N]
 theta=math.pi/8;mx=0.;count=0
 for pair,P in occ.items():
  assert abs(abs(np.linalg.det(V0.T@P))-math.cos(theta))<1e-12
  v=np.zeros(N);v[pair[0]]=1/math.sqrt(2);v[pair[1]]=-1/math.sqrt(2)
  for p2,Q in occ.items():
   w=np.zeros(N);w[p2[0]]=1/math.sqrt(2);w[p2[1]]=-1/math.sqrt(2)
   want=math.cos(theta)**2+math.sin(theta)**2*float(v@w)**2
   err=abs(abs(np.linalg.det(P.T@Q))-want);mx=max(err,mx);assert err<1e-11;count+=1
 return dict(N=N,defect_configurations=sum(paircounts.values()),duplicate_slot_pairs=len(occ),
  compared_ground_state_overlaps=count,energy_residual=maxEnergy,overlap_residual=mx,
  exact_gap=2-math.sqrt(2),vacancy_relocation_overlap=1.,
  duplicate_relocation_overlap=1-3*(2-math.sqrt(2))/16,
  nucleation_overlap=math.cos(theta),disjoint_duplicate_overlap=math.cos(theta)**2)

def local_neighbours(tr,N):
 ix={tuple(x):i for i,x in enumerate(tr)};out=[]
 for t in tr:
  z=[]
  for i in range(3):
   for x in ((int(t[i])+1)%N,(int(t[i])-1)%N):
    if x not in t:
     y=t.copy();y[i]=x;z.append(ix[tuple(y)])
  out.append(z)
 return out

def locality():
 N=6;tr,_=triple_cayley(N);q=len(tr);S=q*q;nb=local_neighbours(tr,N)
 row=[];col=[];diag=[];E=[];dd=[]
 for i,j in it.product(range(q),repeat=2):
  k=i*q+j
  ds=[x*q+j for x in nb[i]]+[i*q+x for x in nb[j]]
  row.extend([k]*len(ds));col.extend(ds);diag.append(len(ds))
  L,_,d,_=geometry(np.r_[tr[i],tr[j]])
  E.append(np.linalg.eigvalsh(L)[:N].sum());dd.append(d)
 A=csr_matrix((np.ones(len(row)),(row,col)),shape=(S,S))
 assert (A-A.T).nnz==0
 E=np.array(E);dd=np.array(dd);diag=np.array(diag)
 assert diag.min()==2*N/3
 for k in range(S):
  ns=A.indices[A.indptr[k]:A.indptr[k+1]];d=dd[k];dif=dd[ns]-d
  assert np.count_nonzero(dif<0)<=4*d and np.count_nonzero(dif==0)<=6*d
 # independent 6-label trial cells, one chosen local 2→3 recolor.
 x=np.arange(N);y=x.copy();y[2]=3
 L,_,_,_=geometry(x);M,_,_,_=geometry(y)
 a,V=np.linalg.eigh(L);b,W=np.linalg.eigh(M)
 ov=float(abs(np.linalg.det(V[:,:N].T@W[:,:N])))
 e=float(b[:N].sum())
 assert abs(ov-math.cos(math.pi/8))<1e-12 and abs(e-(2-math.sqrt(2)))<1e-12
 assert len(nb[list(map(tuple,tr)).index(tuple(y[:3]))])-len(nb[list(map(tuple,tr)).index(tuple(x[:3]))])==2
 controls=[]
 for J in (.005,.01,.05,.1,.5,1.,3.):
  # Per-block energy lowering vs minimal zero-defect diagonal.
  delta=e+2*J;lower=(math.sqrt(delta*delta+4*J*J*ov*ov)-delta)/2
  assert lower>0
  # 6 J rho+4sqrt(2) J sqrt(rho) >= lower/6, ignoring positive matter term.
  z=lower/(6*J);r=(math.sqrt(32+24*z)-4*math.sqrt(2))/12
  rho_min=r*r
  rho_max=32*J*J/(C-6*J)**2 if J<C/6 else None
  projected=np.array([[2*J*N/3,-J*ov],[-J*ov,2*J*N/3+delta]])
  vals,V=np.linalg.eigh(projected)
  assert abs(vals[0]-(2*J*N/3-lower))<1e-10
  controls.append(dict(J=J,finite_block_energy_lowering=lower,asymptotic_density_lower_bound=rho_min,
   asymptotic_density_upper_bound=rho_max,N6_two_configuration_variational_upper=float(vals[0]),
   N6_trial_defect_density=float(V[1,0]**2/N)))
 return dict(N=N,states=S,min_degree=int(diag.min()),defect_trial_gap=e,Slater_overlap=ov,controls=controls)

def connected_transport():
 # Selected dimer symmetric modes are filled, antisymmetric empty; transport
 # between antisymmetric modes on a supplied cycle preserves rank vacuum.
 out=[]
 for N in (6,12,30,60):
  A=np.zeros((2*N,2*N));L,_,_,_=geometry(np.arange(N))
  T=np.zeros((2*N,2*N))
  for i in range(N):
   j=(i+1)%N
   v=np.zeros(2*N);v[i]=1/math.sqrt(2);v[N+i]=-1/math.sqrt(2);v[j]=-1/math.sqrt(2);v[N+j]=1/math.sqrt(2)
   T+=np.outer(v,v)
  eig=np.linalg.eigvalsh(L+T)
  expected=np.sort(np.r_[np.zeros(N),2+4*np.sin(np.pi*np.arange(N)/N)**2])
  assert np.max(abs(eig-expected))<1e-10
  out.append(dict(N=N,one_particle_residual=float(np.max(abs(eig-expected))),filled_rank_vacuum_energy=float(eig[:N].sum()),
    first_propagating_particle_energy=float(eig[N+1])))
 return out

def main():
 d=dict(single_defect=overlap_controls(),nearest_label_kinetic=locality(),connected_transport=connected_transport())
 Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
 print('PASS single defect',d['single_defect'],'local control',len(d['nearest_label_kinetic']['controls']))
if __name__=='__main__':main()
