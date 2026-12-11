"""All character-resolved quintic cubic maps, and explicit E6 Wilson
line preserving SU3c x SU2L x U1Y. Nonzero holomorphic mass ranks only."""
import itertools as it,numpy as np
from collections import Counter
from toe_20261211_quintic_c5_mirror_free_cubic_monad import Basis,p,coef,var,b,c,mon,weight,red,add,unit,space
from toe_20261211_native_27_anomaly_cubic_spin_minimality import V,W,charges,triples,Y
Q=[]
for k in range(5):
 Ck=[(a,j) for j in range(3) for a in mon(2) if (weight(a)+c[j])%5==k];ix={s:i for i,s in enumerate(Ck)};A=Basis()
 for i,bi in enumerate(b):
  v=np.zeros(len(Ck),int)
  for j in range(3):v[ix[(add(unit(5,(k-bi)%5),unit(5,var[j,i])),j)]]+=coef[j,i]
  assert A.add(v)
 q=[]
 for i,s in enumerate(Ck):
  if A.add(unit(len(Ck),i)):q.append(s)
 assert len(q)==3;Q.append(q)
T=space(3,6);ix={s:i for i,s in enumerate(T)};A=Basis()
for t in it.combinations_with_replacement(range(3),2):
 for i,bi in enumerate(b):
  for a in mon(5):
   if (weight(a)+bi+sum(c[j] for j in t))%5:continue
   v=np.zeros(len(T),int)
   for j in range(3):
    for m,s in red(add(a,unit(5,var[j,i]))):v[ix[(m,tuple(sorted(t+(j,))))]]+=s*coef[j,i]
   A.add(v)
assert len(A.d)==409
free=next(i for i in range(len(T)) if i not in A.d)
def cubic(k,l,m):
 assert (k+l+m)%5==0
 H=np.zeros((3,3,3),int)
 for i,j,h in it.product(range(3),repeat=3):
  a,ai=Q[k][i];b,bj=Q[l][j];c,ch=Q[m][h];v=np.zeros(len(T),int)
  for n,s in red(add(add(a,b),c)):v[ix[(n,tuple(sorted([ai,bj,ch])))]]+=s
  H[i,j,h]=A.rem(v)[free]
 return H
def det(a):return int(round(np.linalg.det(a)))%p
# SU5 Wilson line diag(zeta²,zeta²,zeta²,zeta²,zeta²) is central;
# use diag(zeta^a,zeta^a,zeta^a,zeta^b,zeta^b), determinant1
# forces a=b mod5. Thus order5 alone cannot break SU5 directly to SM!
assert [(a,b) for a,b in it.product(range(5),repeat=2) if (3*a+2*b)%5==0]==[(a,a) for a in range(5)]
print('order5 Wilson line cannot break standard SU5 via two distinct blocks with determinant1')
# E6 cocharacter may use Spin10/extra U1; hypercharge direction
# 6Y is integral and commutes SM, but modulo5 acts equally on
# SU5 multiplets. It cannot split their components either.
# More general E6 cocharacters preserving color and weak roots:
# use doubled D5 coordinates w on last5; torus H integer vector
# with even sum (D5 coroot lattice). Choose first3 equal, last2 equal
# (mod5), and use a D5 direction that splits lepton/quark weights.
# A=(1,1,1,0,1) sum even but breaks weak; instead H=(2,2,2,0,0).
# phase charge w.H/2 integer, same within color/weak multiplets.
h=np.array([2,2,2,0,0]);q=W[:,3:]@h//2
assert np.all(W[:,3:]@h%2==0)
sing=int(np.flatnonzero(charges==4)[0]);assert q[sing]==0
pairs=[tuple(i for i in t if i!=sing) for t in triples if sing in t]
assert len(pairs)==5
# Each physical component with Wilson character q uses H1 sector -q.
# Singlet direction e_j: all vector pairs need a nonsingular 3x3 mass.
M=[]
for i,j in pairs:
 assert (q[i]+q[j])%5==0
 M.append(cubic(int(-q[i]%5),int(-q[j]%5),0))
witness=None
for s in it.product(range(5),repeat=3):
 if not any(s):continue
 ds=[det(np.einsum('ijh,h->ij',H,np.array(s))%p) for H in M]
 if all(ds):witness=(s,ds);break
assert witness
print('vector-sector pair Wilson charges',[(int(q[i]%5),int(q[j]%5)) for i,j in pairs])
print('common singlet VEV direction mod101, five mass determinants',witness)
# Under exact E6 cubic invariant all five selected weight contractions
# are nonzero; quotient character cup products determine family matrix.
# Nonzero mod101 determinants -> nonzero char0; generic complex singlet
# direction lifts all vectorlike 10-sector weights at holomorphic level.
# This is not an F/D-flat vacuum; singlet VEV breaks extra gauge factors.
# Check all45 allowed weight triples for nonzero character tensors.
Cs=Counter()
for t in triples:
 k,l,m=map(int,(-q[list(t)])%5);assert (k+l+m)%5==0
 H=cubic(k,l,m);Cs[tuple(sorted((k,l,m)))]+=1
 assert np.any(H)
print('all45 exceptional cubic weight supports have nonzero family tensor; character types',Cs)
print('PASS common holomorphic rank30 vector-exotic mass certificate; no physical VEV selection, SM breaking or normalized Yukawas')
