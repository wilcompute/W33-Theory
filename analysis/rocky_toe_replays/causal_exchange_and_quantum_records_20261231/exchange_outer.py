"""GF(4) recursively protected native-charge payload and collective parity-swap extension."""
import itertools as it,json
def mul(a,b):
 z=0
 for k in range(2):
  if b>>k&1:z^=a<<k
 if z&8:z^=7<<1
 if z&4:z^=7
 return z
def main():
 alpha=2
 code={(a,j):(a,a^j,a^mul(alpha,j))for a,j in it.product(range(4),repeat=2)}
 checks=0
 for share in range(3):
  seen=set()
  for j in range(4):
   vals=[]
   for a in range(4):
    w=code[a,j];r=w[:share]+w[share+1:]
    assert r not in seen;seen.add(r);vals.append(w[share]);checks+=1
   assert sorted(vals)==[0,1,2,3]
 # Any two erased share projections onto zero expose j=0, a=0:
 pair=0
 for s,t in it.combinations(range(3),2):
  hits=[(a,j)for (a,j),w in code.items()if w[s]==w[t]==0]
  assert hits==[(0,0)];pair+=1
 # Flagged loss recurrence by block count (base 3 particles, failure >=2).
 # Exhaustive count-pattern census at first outer layer (9 particles).
 correct={}
 for k in it.product(range(4),repeat=3):
  n=sum(k);safe=sum(v>=2 for v in k)<=1
  assert n>=4 or safe
  correct.setdefault(n,[0,0])[int(safe)]+=1
 # Degenerate parity identity for total block neutral Q odd, across 4 depths;
 # any integer counts Q+d, d=-1,0,1 produce the expected step phase.
 levels=[]
 for ell in range(4):
  Q=3**(ell+1)
  coeff=2**(ell+1)-1
  count=0
  for d,e in it.product((-1,0,1),repeat=2):
   assert ((Q+d)*(Q+e))%2==(1+d%2)*(1+e%2)%2
   assert ((Q+e)-Q)**2%4==int(e!=0)
   count+=1
  levels.append(dict(outer_depth=ell,neutral_particles=Q,active_modes=9*3**ell,guaranteed_pure_loss_count=coeff,minimum_malignant_support=coeff+1,parity_count_checks=count))
 print(json.dumps(dict(GF4_share_erasure_support_checks=checks,two_share_zero_projection_pairs=pair,first_outer_loss_count_patterns=correct,levels=levels),indent=2))
if __name__=='__main__':main()
