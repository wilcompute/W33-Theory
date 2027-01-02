"""Character-level scan of diagonal geometric R-symmetry candidates on bicubic.
Necessary selection/spectrum constraints, not actual existence of maps."""
import itertools,json,sys,collections
import numpy as np
from functools import lru_cache
W=(0,1,2,0,1,2); pairs=((0,3),(1,4),(2,5))
@lru_cache(None)
def mons(d,n=6):
 if d<0:return []
 if n==1:return [(d,)]
 return [(i,)+m for i in range(d+1)for m in mons(d-i,n-1)]
def conv(A,w,e,n):
 return np.roll(np.roll(A,w,axis=0),e,axis=1)
def polychar(d,E,n):
 A=np.zeros((3,n),dtype=np.int64)
 for m in mons(d):A[sum(a*b for a,b in zip(m,W))%3,sum(a*b for a,b in zip(m,E))%n]+=1
 return A
def rankmatch(a,b,s,n):
 return sum(min(a.count(i),b.count((s-i)%n))for i in range(n))
def expand(row):return [i for i,c in enumerate(row)for _ in range(int(c))]
def possible_pw(E,n):
 # Each pair has binary cubic weights 3ei,2ei+ej,ei+2ej,3ej.
 # Nonzero resultant possible only if both forms present and pure endpoints covered.
 opts=[]
 for p,q in itertools.combinations_with_replacement(range(n),2):
  if any((3*x)%n not in (p,q)for x in E):continue
  ok=True
  for i,j in pairs:
   w={(k*E[i]+(3-k)*E[j])%n for k in range(4)}
   if p not in w or q not in w:ok=False;break
  if ok and (sum(E)-p-q)%n:opts.append((p,q,(sum(E)-p-q)%n))
 return opts
def chi(d,deck,r,E,n,pp,omega,chars):
 if d==0:
  A=np.zeros((3,n),dtype=np.int64);A[0,0]=1;A[0,-omega%n]-=1
 elif d>0:
  A=chars[d].copy()
  for p in pp:
   if d>=3:A-=conv(chars[d-3],0,p,n)
 else:
  B=chi(-d,0,0,E,n,pp,omega,chars)
  A=np.zeros_like(B)
  for i,j in itertools.product(range(3),range(n)):A[-i%3,(-omega-j)%n]=-B[i,j]
 return conv(A,deck,r,n)
def scan(n,uniform_only=False):
 count=collections.Counter();winner=[];near=[];tw=[]
 inv5=pow(5,-1,n)
 for suffix in itertools.product(range(n),repeat=5):
  E=(0,)+suffix
  if not any(suffix):continue
  pp=possible_pw(E,n)
  if not pp:continue
  count['volume_nontrivial_weight_patterns']+=1
  t=(sum(E)*inv5)%n
  # Deck shifts: A0, B_i=-W_i, B_high=-1, C=-1. R shifts from monad.
  chars={d:polychar(d,E,n)for d in (1,2)}
  for phi in range(n):
   c=(t-phi)%n;B=[(0,-W[i],(t-E[i])%n)for i in range(6)]+[(1,-1,(t-phi)%n)]
   C=(2,-1,c);A=(-1,0,t)
   tens=conv(chars[2],-1,c,n)-conv(chars[1],-1,c,n)
   for d,w,e in B[:6]:tens[ w%3,e%n]-=1
   if tens.min()<0 or list(tens.sum(axis=1))!=[3,3,3]:continue
   count['ten_character_nonnegative']+=1
   if uniform_only and any(np.count_nonzero(x)!=1 for x in tens):continue
   Q,u,e=map(expand,(tens[2],tens[1],tens[0]));count['ten_filter']+=1
   if len(set(Q+u+e))==1:count['universal_ten']+=1
   # q quartic (slice z0=0), deck2, R weights from actual support possibilites.
   fws={sum(a*b for a,b in zip(m,E))%n for m in mons(4)if not m[0]and sum(a*b for a,b in zip(m,W))%3==2}
   fws=[fw for fw in fws if rankmatch(Q,u,(fw+2*c)%n,n)>=2]
   if not fws:continue
   count['up_rank2_permitted']+=1
   # Expand chars only after inexpensive filters.
   for d in (0,3,4):
    if d not in chars:chars[d]=polychar(d,E,n)
   for p,q,omega in pp:
    if (9*omega)%n:raise AssertionError('resultant restriction violated')
    # wedge² monad terms (-2..2), each tuple line degree, deck,R.
    pairsB=[tuple(x+y for x,y in zip(B[i],B[j]))for i,j in itertools.combinations(range(7),2)]
    AB=[tuple(x+y for x,y in zip(A,b))for b in B]
    BC=[tuple(x+y for x,y in zip(C,b))for b in B]
    AC=tuple(x+y for x,y in zip(A,C))
    A2=tuple(2*x for x in A);C2=tuple(2*x for x in C)
    index=np.zeros((3,n),dtype=np.int64)
    for sign,T in [(1,[A2]),(-1,AB),(1,pairsB+[AC]),(-1,BC),(1,[C2])]:
     for d,w,r in T:index+=sign*chi(d,w,r,E,n,(p,q),omega,chars)
    # extra row3 H2 class AB_high O0 deck2; Serre volume charge -omega.
    extra=(A[2]+B[-1][2]-omega)%n
    for fw in fws:
     h2c=(fw+2*c)%n;H2=np.zeros((3,n),dtype=np.int64);H2[0,h2c]=1;H2[2,extra]=1
     B1=H2-index
     if B1.min()<0 or list(B1.sum(axis=1))!=[4,3,4]:continue
     count['bar_character_nonnegative']+=1
     d=expand(B1[1]);H=expand(B1[0]);Wcharge=-omega%n;hu=(-omega-h2c)%n
     for hi,hd in enumerate(H):
      L=H[:hi]+H[hi+1:]
      if rankmatch(Q,d,(Wcharge-hd)%n,n)<2 or rankmatch(e,L,(Wcharge-hd)%n,n)<3:continue
      count['all_yukawa_rank_bounds']+=1
      bad_ud=any((x+y+z-Wcharge)%n==0 for x in u for y,z in itertools.combinations(d,2))
      bad_qdl=any((x+y+z-Wcharge)%n==0 for x,y,z in itertools.product(Q,d,L))
      bad_ell=any((x+y+z-Wcharge)%n==0 for x in e for y,z in itertools.combinations(L,2))
      bad_rr=any((x+y+z+w-Wcharge)%n==0 for x,y in itertools.combinations(u,2)for z,w in itertools.product(d,e))
      bad_ll=any((q1+q2+q3+l-Wcharge)%n==0 for ids in itertools.combinations_with_replacement(range(3),3)if len(set(ids))>1 for q1,q2,q3 in [tuple(Q[i]for i in ids)]for l in L)
      key=(bad_ud,bad_qdl,bad_ell,bad_rr,bad_ll);count['bad_'+''.join(str(int(x))for x in key)]+=1
      if not any(key):
       winner.append(dict(E=E,phi=phi,p=[p,q],omega=omega,Q=Q,u=u,e=e,d=d,L=L,Hu=hu,Hd=hd,fw=fw))
      if sum(key)<=1 and len(near)<20:near.append(dict(E=E,phi=phi,p=[p,q],omega=omega,Q=Q,u=u,e=e,d=d,L=L,Hu=hu,Hd=hd,fw=fw,bad=key))
 return dict(order=n,uniform_only=uniform_only,counts=dict(count),winners=winner,near=near)
if __name__=='__main__':
 n=int(sys.argv[1]);print(json.dumps(scan(n,'--uniform' in sys.argv),indent=2))
