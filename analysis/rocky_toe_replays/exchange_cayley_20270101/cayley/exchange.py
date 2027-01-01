"""Native flag-subgroup exchange parent for the opposite-Cayley spinor doublet."""
from pathlib import Path
from itertools import combinations,product,permutations
from collections import Counter
from functools import reduce
import numpy as np,json
from fractions import Fraction as F
from cayley_winding import forms,f,parity
from scipy.sparse import lil_matrix,csr_matrix
from scipy.sparse.linalg import eigsh

I=np.eye(16,dtype=complex);I2=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1])
gam=[reduce(np.kron,[Z]*i+[p]+[I2]*(3-i))for i in range(4)for p in [X,Y]]
op=lambda S:reduce(np.matmul,[gam[i]for i in S],I)
A,B,G,K,_=forms()
HA=sum(v*op(S) for S,v in A.items());HB=sum(v*op(S) for S,v in B.items());H=HA+HB
Q=2*I-H;P=Q/16;N=sum(gam);zeta=N/np.sqrt(8)
assert np.array_equal(Q@Q,16*Q) and np.trace(Q)==32

def casimir():
 pairs=list(combinations(range(8),2))
 P1=8*np.eye(8,dtype=np.int64)-np.ones((8,8),dtype=np.int64)
 P2=np.array([[P1[i,k]*P1[j,l]-P1[i,l]*P1[j,k] for k,l in pairs] for i,j in pairs])
 K4=np.array([[f(A,a+b)+f(B,a+b) for b in pairs] for a in pairs])
 # 192 P_g2 = 2*64 P2_actual - 32 Ksum
 R=2*P2-32*K4
 assert np.array_equal(R@R,192*R) and np.trace(R)==192*14
 J=[1j*op(p) for p in pairs]
 C=sum(R[i,j]*J[i]@J[j] for i,j in product(range(28),repeat=2))
 assert np.array_equal(C,192*(14*I+H))
 # Orthonormal G2 generators from columns of the rational projector each kill Q.
 for c in R.T:
  v=sum(x*T for x,T in zip(c,J));assert not np.any(v@Q)
 for F,HF in [(A,HA),(B,HB)]:
  K=np.array([[f(F,a+b) for b in pairs]for a in pairs]);R4=3*np.eye(28,dtype=int)-K
  assert np.array_equal(R4@R4,4*R4) and np.trace(R4)==84
  c=sum(R4[i,j]*J[i]@J[j]for i,j in product(range(28),repeat=2))
  assert np.array_equal(c,84*I+6*HF)
 # Every quadratic expectation in both spinor states is zero. If a purely
 # quadratic H had either as a ground state, its minimum equals its mean,
 # hence H is scalar (also in either irreducible parity block).
 assert all(np.trace(Q@T)==0 and np.trace((I-op(tuple(range(8)))-HA)@T)==0 and np.trace((I+op(tuple(range(8)))-HB)@T)==0 for T in J)
 return dict(quadratic_ground_obstruction=True,projector_scaled_denominator=192,common_rank=14,spin7_rank=21,cayley_casimir_identity='C_G2=14I+HA+HB; C_Spin7=21I+3HA/2 (or HB)',spectrum={'0':2,'16':14},annihilating_quadratic_generators=28)

# Native rotation chart action on flags, no hand-assigned Sylow group.
def native():
 masks=[127,6714,7384,5910,3357,4563,2955,1742]
 lines=[{i,(i+1)%7,(i+3)%7}for i in range(7)]
 edges=[(p,7+a)for a,s in enumerate(lines)for p in sorted(s)]
 nbr=[[] for i in range(14)]
 for u,v in edges:nbr[u].append(v);nbr[v].append(u)
 line_id={frozenset(x):i for i,x in enumerate(lines)}
 lookup={m:i for i,m in enumerate(masks)}
 lookup.update({((1<<14)-1)^m:i for i,m in enumerate(masks)})
 sub=[set()for e in edges];actions=set()
 for p in permutations(range(7)):
  ls=[line_id.get(frozenset(p[x]for x in s))for s in lines]
  if None in ls:continue
  perm=p+tuple(7+i for i in ls)
  signs=[int(parity([nbr[perm[v]].index(perm[w]) for w in nbr[v]])<0)for v in range(14)]
  g=tuple(lookup[sum((((mask>>v)&1)^signs[v])<<perm[v]for v in range(14))]for mask in masks)
  actions.add(g)
  for i,(u,v)in enumerate(edges):
   if perm[u]==u and perm[v]==v:sub[i].add(g)
 assert actions==G
 assert all(len(s)==8 and len({g[0]for g in s})==8 for s in sub)
 assert len(set(map(frozenset,sub)))==21
 return edges,sub

# elementary data pair quarter-turns, every angle ±pi/4 in Spin.
def quarter(i,j,sgn=1):return (I+sgn*gam[i]@gam[j])/np.sqrt(2)
def compose(seq):
 U=I
 for i,j,s in seq:U=quarter(i,j,s)@U
 return U

def compile_perm(g):
 # Minimal transposition decomposition; choose turn signs to minimize the
 # number of sign corrections (at most 2^7 sign words).
 perm=list(range(8));swaps=[]
 for i in range(8):
  if perm[i]!=g[i]:
   a,b=perm[i],g[i];swaps.append((a,b))
   perm=[b if x==a else a if x==b else x for x in perm]
 assert perm==list(g)
 best=None
 for signs in product([1,-1],repeat=len(swaps)):
  cur=list(range(8));sg=[1]*8;seq=[]
  def apply(a,b,s=1):
   seq.append((a,b,s))
   for i,x in enumerate(cur):
    if x==a:cur[i]=b;sg[i]*=-s
    elif x==b:cur[i]=a;sg[i]*=s
  for (a,b),s in zip(swaps,signs):apply(a,b,s)
  neg=[g[i]for i in range(8)if sg[i]<0]
  assert not len(neg)%2
  for a,b in zip(neg[::2],neg[1::2]):apply(a,b);apply(a,b)
  assert cur==list(g) and sg==[1]*8
  if best is None or len(seq)<len(best):best=seq.copy()
 seq=best;U=compose(seq)
 assert np.linalg.norm(U@zeta-zeta@U)<1e-8
 for i in range(8):assert np.linalg.norm(U@gam[i]@U.conj().T-gam[g[i]])<1e-8
 den=2**(len(seq)//2);E=I.copy()
 assert not len(seq)%2
 for a,b,s in seq:E=(I+s*gam[a]@gam[b])@E
 assert np.array_equal(E@E.conj().T,den*den*I)
 for i in range(8):assert np.array_equal(E@gam[i],gam[g[i]]@E)
 return seq,E,den

def group():
 edges,sub=native();raw={g:compile_perm(g)for g in sorted(G)}
 ident=tuple(range(8));coord=[7,0,1,4,5,6,2,3];inv={x:i for i,x in enumerate(coord)}
 t=tuple(inv[(x+1)%7 if x!=7 else 7]for x in coord)
 s=tuple(inv[0 if x==7 else 7 if x==0 else (-pow(x,-1,7))%7]for x in coord)
 def pm(a,b):return tuple(a[b[i]]for i in range(8))
 assert s in G and t in G and pm(s,s)==ident
 uraw={g:E/d for g,(_,E,d)in raw.items()};T=uraw[t];S=uraw[s]
 # Fix signs using only the odd-order PSL relations T^7=(ST)^3=1.
 # No spinor or Cayley projector used in this construction.
 assert np.array_equal(np.linalg.matrix_power(T,7),I) or np.array_equal(np.linalg.matrix_power(T,7),-I)
 if np.array_equal(np.linalg.matrix_power(T,7),-I):T=-T
 assert np.array_equal(np.linalg.matrix_power(S@T,3),I) or np.array_equal(np.linalg.matrix_power(S@T,3),-I)
 if np.array_equal(np.linalg.matrix_power(S@T,3),-I):S=-S
 assert np.array_equal(S@S,I)
 known={ident:I};todo=[ident]
 for g in todo:
  for h,U in [(s,S),(t,T)]:
   k=pm(h,g);v=U@known[g]
   assert np.array_equal(v,uraw[k]) or np.array_equal(v,-uraw[k])
   if k not in known:known[k]=v;todo.append(k)
   else:assert np.array_equal(v,known[k])
 assert set(known)==G
 lifts={}
 for g,(seq,E,d) in raw.items():
  if np.array_equal(known[g],-E/d):
   if len(seq)>=2 and seq[-1]==seq[-2]:
    a,b,s=seq[-1];seq=seq[:-2]+[(a,b,-s)]*2;E=-E
   else:seq=seq+[(0,1,1)]*4;E=-4*E;d*=4
  assert np.array_equal(E/d,known[g])
  # Only now compare against the target spinors.
  assert np.array_equal(E@Q,d*Q)
  lifts[g]=(seq,E,d)

 # common dyadic scale and exact group multiplication
 den=max(v[2]for v in lifts.values());W={g:E*(den//d)for g,(seq,E,d)in lifts.items()}
 assert all(np.array_equal(W[a]@W[b],den*W[tuple(a[b[i]]for i in range(8))]) for a,b in product(G,repeat=2))
 for S in sub:assert np.array_equal(sum(W[g]for g in S),8*den*P)
 assert np.array_equal(sum(W.values()),168*den*P)
 lengths=[max(len(lifts[g][0])for g in S)for S in sub]
 hist=Counter(lengths)
 chosen=min(range(len(edges)),key=lambda i:(lengths[i],edges[i]))
 # Each nontrivial regular subgroup element treated as holonomy of equal-length loop.
 chosen_sub=sub[chosen];maxL=lengths[chosen];ident=tuple(range(8));seqs=[]
 for g in sorted(chosen_sub-{ident}):
  seq=lifts[g][0].copy()
  while len(seq)<maxL:seq.extend([(0,1,1),(0,1,-1)])
  assert len(seq)==maxL
  seqs.append((g,seq))
 return dict(actual_flag_subgroups=21,subgroup_order=8,each_action_regular=True,spin_lift_group_products=168**2,
    common_integer_scale=den,exact_projection_average_all_groups=True,spin_lift_sign_fixed_by_group_relations_not_spinor=True,length_histogram=dict(sorted(hist.items())),
    selected_flag=list(edges[chosen]),loop_length=maxL,loop_count=7),seqs

def clock(seqs):
 v=1+sum(len(seq)-1 for _,seq in seqs);h=lil_matrix((16*v,16*v),dtype=complex)
 def put(i,j,M):h[16*i:16*(i+1),16*j:16*(j+1)]+=M
 pref={0:I};edge_list=[];sch=np.zeros((16,16),complex);nxt=1
 for g,seq in seqs:
  u=0;prefix=I
  for k,(a,b,s)in enumerate(seq):
   w=0 if k==len(seq)-1 else nxt
   if w:nxt+=1
   U=quarter(a,b,s);pref[w]=U@prefix if w else I
   edge_list.append((u,w,U));put(u,u,I);put(w,w,I);put(w,u,-U);put(u,w,-U.conj().T)
   prefix=U@prefix;u=w
  sch+=(I-prefix).conj().T@(I-prefix)/len(seq)
 assert nxt==v
 # Exact low eigenvalue equation below the first Dirichlet pole.
 # Interior chain determinants D_j obey D_j=(2-E)D_{j-1}-D_{j-2};
 # inverse corner entries are D_{L-2}/D_{L-1},1/D_{L-1}.
 # Group sum over the seven nonidentity lifts is 8P-I.
 L=len(seqs[0][1]);k=len(seqs)
 def dets(x):
  a,b=F(1),2-x
  for _ in range(2,L):a,b=b,(2-x)*b-a
  return a,b
 def polynomial(x,s):
  a,b=dets(x);return (2*k-x)*b-2*k*a-2*s
 low=F(0);high=F(4,L*L)
 assert polynomial(low,-1)>0 and polynomial(high,-1)<0
 for _ in range(42):
  mid=(low+high)/2
  if polynomial(mid,-1)>0:low=mid
  else:high=mid
 # 4/L^2 is strictly below the first Dirichlet pole 4 sin²(pi/(2L)).
 # Schur eigenvalue strictly decreases below first Dirichlet pole.
 # Hence one nonzero root here, 14-fold degenerate; other branch is zero.
 assert polynomial(F(0),k)==0 and polynomial(F(0),-1)>0
 assert np.max(np.abs(sch-(14*I+H)/len(seqs[0][1])))<1e-10
 # All edges commute with relationally transported uniform Majorana.
 zz={i:p@zeta@p.conj().T for i,p in pref.items()}
 defect=max(np.max(abs(zz[w]@U-U@zz[u])) for u,w,U in edge_list);assert defect<1e-10
 # All common invariants give normalized history vectors.
 V=np.vstack([pref[i]for i in range(v)])/np.sqrt(v);Hmat=h.tocsr()
 assert np.linalg.norm(Hmat@V@Q)<1e-9
 # Hermitian sparse Lanczos, shift-invert avoids near-zero iteration trouble.
 val=np.sort(eigsh(Hmat,k=8,sigma=-.01,which='LM',return_eigenvectors=False))
 assert np.max(np.abs(val[:2]))<1e-9 and float(low)-1e-12<val[2]<float(high)+1e-12
 # Independent parity-resolved full eigenspectrum for this finite comparison.
 paritydiag=np.diag(op(tuple(range(8)))).real;idx=np.where(paritydiag>0)[0]
 inds=np.concatenate([16*i+idx for i in range(v)])
 ev=np.linalg.eigvalsh(Hmat[inds,:][:,inds].toarray());assert abs(ev[0])<1e-9 and ev[1]>1e-6
 # Independent bare chart readout suppression and matched inter-cell amplitude.
 coeff=[sum(np.trace(P@zeta@pref[x].conj().T@g@pref[x]@P).real/2 for x in range(v))/v for g in gam]
 atten=sum(a*a for a in coeff)
 bare=sum(np.trace(P@zeta@pref[i].conj().T@zeta@pref[i]@P).real/2 for i in range(v))/v
 return dict(clock_vertices=v,clock_edges=len(edge_list),total_dimension=16*v,conditional_pair_quarter_turns_only=True,
   exact_zero_modes=2,full_gap=float(val[2]),even_parity_gap=float(ev[1]),lowest8=val.tolist(),
   schur_identity='(14I+HA+HB)/loop_length',gap_rational_certificate=[str(low),str(high)],first_positive_multiplicity=14,unconditioned_matched_hopping_compression=atten,chart_readout_coefficients=coeff,dressed_strong_zero_edge_residual=float(defect),bare_uniform_readout_projection=float(bare),anchor_probability=1/v)

def main():
 a=casimir();g,seqs=group();c=clock(seqs)
 data=dict(casimir=a,group=g,clock=c);Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8');print(data)
if __name__=='__main__':main()
