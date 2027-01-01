"""Number-conserving lift of the native Cayley chart symmetry.
The full charged Fock representation differs from the real Majorana spinor.
"""
from pathlib import Path
from itertools import combinations
import numpy as np,json
from exchange import G,A,B,native,compile_perm
from cayley_winding import parity,f

def exterior(g,k):
 basis=list(combinations(range(8),k));idx={a:i for i,a in enumerate(basis)}
 R=np.zeros((len(basis),len(basis)),dtype=np.int64)
 for j,p in enumerate(basis):
  q=tuple(g[i]for i in p);R[idx[tuple(sorted(q))],j]=parity(q)
 return R

def invariant_orbits(group,k):
 seen=set();forms=[];sizes=[]
 for p in combinations(range(8),k):
  if p in seen:continue
  signs={}
  for g in group:
   q=tuple(g[i]for i in p);signs.setdefault(tuple(sorted(q)),set()).add(parity(q))
  seen|=set(signs)
  if all(len(x)==1 for x in signs.values()):
   forms.append({q:next(iter(z))for q,z in signs.items()});sizes.append(len(signs))
 return forms,sizes

def wedge_n(d,k):
 return {p:sum((-1)**i*d.get(p[:i]+p[i+1:],0)for i in range(k))for p in combinations(range(8),k)}

def prove():
 edges,sub=native();dims=[];subdims=[];out=[]
 for k in range(9):
  inv,sizes=invariant_orbits(G,k);d=len(inv);dims.append(d)
  # Independent exact matrix group average test.
  n=len(list(combinations(range(8),k)));M=sum(exterior(g,k)for g in G)
  assert np.array_equal(M@M,len(G)*M) and np.trace(M)==d*len(G)
  for S in sub:
   K=sum(exterior(g,k)for g in S);assert np.array_equal(K@K,8*K)
  dk=len(invariant_orbits(sub[0],k)[0]);subdims.append(dk)
  assert all(len(invariant_orbits(S,k)[0])==dk for S in sub)
  out.append(dict(charge=k,dimension=n,full_group_invariants=d,subgroup_invariants=dk,orientable_orbit_sizes=sizes))
 assert dims==[1,1,0,1,2,1,0,1,1]
 phi={p:sum(f(A,(i,)+p)for i in range(8))for p in combinations(range(8),3)}
 psi={p:A.get(p,0)+B.get(p,0)for p in combinations(range(8),4)}
 nphi=wedge_n(phi,4)
 # These span exactly the two invariant 4-forms, and uniform contraction picks phi.
 assert all(nphi[p]==4*(A.get(p,0)-B.get(p,0)) for p in nphi)
 assert all(sum(f(psi,(i,)+p)for i in range(8))==0 for p in combinations(range(8),3))
 t=[];prev=0
 for d in dims:t.append(d-prev);prev=t[-1]
 assert t==[1,0,0,1,1,0,0,1,0]
 # charge-conserving 2-loop clock. Identity links after gauge transform,
 # nontrivial final holonomies are the actual orbital permutations.
 coord=[7,0,1,4,5,6,2,3];inv={x:i for i,x in enumerate(coord)}
 T=tuple(inv[(x+1)%7 if x!=7 else 7]for x in coord)
 S=tuple(inv[0 if x==7 else 7 if x==0 else (-pow(x,-1,7))%7]for x in coord)
 lens=[len(compile_perm(g)[0])for g in [S,T]]
 v=1+sum(L-1 for L in lens);results=[]
 for k in range(9):
  d=len(list(combinations(range(8),k)));I=np.eye(d);H=np.zeros((d*v,d*v));nxt=1
  def put(a,b,M):H[a*d:(a+1)*d,b*d:(b+1)*d]+=M
  for perm,L in zip([S,T],lens):
   a=0
   for j in range(L):
    b=0 if j==L-1 else nxt
    if b:nxt+=1
    U=exterior(perm,k)if not b else I
    put(a,a,I);put(b,b,I);put(b,a,-U);put(a,b,-U.T);a=b
  z=np.linalg.eigvalsh(H);assert np.count_nonzero(abs(z)<1e-9)==dims[k]
  results.append(dict(charge=k,gap=float(z[dims[k]]),nullity=dims[k]))
 return dict(sectors=out,full_group_invariant_dimensions=dims,regular_flag_subgroup_invariant_dimensions=subdims,
    transverse_invariants=t,charge_doublets=[[0,1],[3,4],[4,5],[7,8]],
    exact_phi_psi_span=True,clock_vertices=v,loop_lengths=lens,clock_charge_spectra=results)
if __name__=='__main__':
 d=prove();Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8');print(d)
