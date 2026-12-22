"""Local physical CAR realization of prefix-switch labels and complementary weighted receipts."""
import json
from pathlib import Path
ns={'__file__':__file__}
exec(Path(__file__).with_name('local_prefix_geometry.py').read_text().split('U=9.;')[0],ns)
moves,bits,W=ns['moves'],ns['bits'],ns['W']
def annihilate(x,i):
    if not (x>>i)&1:return None
    return x^(1<<i),(-1)**((x&((1<<i)-1)).bit_count())
def create(x,i):
    if (x>>i)&1:return None
    return x^(1<<i),(-1)**((x&((1<<i)-1)).bit_count())
def encode(mask,L,H):
    # adjacent pair, receipt occupied if geometry bit absent. Each weighted pair charge fixed.
    out=0
    for r in range(3*L):
        g=(mask>>r)&1 if r<2*L else (H>>(r-2*L))&1
        out|=1<<(2*r+g)
    return out
checks=0;charges=0;commute=0
for L in [1,2,3,4,5]:
  weights=[3*i+2 for i in range(L)]+[3*i+1 for i in range(L)]+[3*i+3 for i in range(L)]
  for mask in range(1<<(2*L)):
    for hh in (0,(1<<L)-1): # other physical occupied pairs provide nontrivial fermionic parity strings
      x=encode(mask,L,hh)
      for t in moves(mask,L):
        delta=[r for r in range(2*L) if ((mask^t)>>r)&1];assert 1<=len(delta)<=3
        def apply(order):
            y=x;sgn=1
            for r in order:
                b=(mask>>r)&1
                z,s=annihilate(y,2*r+b);y,s2=create(z,2*r+1-b);sgn*=s*s2
            return y,sgn
        y,s=apply(delta);z,s2=apply(delta[::-1]);assert y==z==encode(t,L,hh) and s==s2==1
        assert y.bit_count()==x.bit_count()==3*L
        c=lambda z:sum(a*((z>>(2*r))&1)+a*((z>>(2*r+1))&1) for r,a in enumerate(weights))
        assert c(x)==c(y)==sum(weights)
        checks+=1;commute+=1;charges+=1
print(json.dumps({'CAR_moves_verified':checks,'ordered_product_commutation_checks':commute,'weighted_total_charge_checks':charges},indent=2))
