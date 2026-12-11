"""Full adjoint-square channels: exact mixed leading connected
vacuum energy of 1-4 consecutive E8 square plaquettes.
Coefficient of product g_i², not all terms of total degree 6 or8."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from collections import defaultdict
D=248;dims=(1,248,3875,27000,30380);cs=(0,60,96,124,120)
p=tuple(F(d,D*D) for d in dims);assert sum(p)==1
assert sum(a*b for a,b in zip(p,cs))==120
def coeff(n,edges):
 edges=tuple(edges)
 V=(0,(-1,)*len(edges))
 @lru_cache(None)
 def energy(s):
  m,rs=s;return F(4*m.bit_count())+sum(F(cs[r],60)-2 for r in rs if r>=0)
 @lru_cache(None)
 def flip(s,i):
  m,rs=s;new=m^(1<<i);a=[(list(rs),F(1))]
  for k,(j,l) in enumerate(edges):
   old=(m>>j&1 and m>>l&1);now=(new>>j&1 and new>>l&1)
   if old and not now:
    for z,f in a:z[k]=-1
    a=[(z,f*p[rs[k]]) for z,f in a]
   elif now and not old:
    a=[(z[:k]+[r]+z[k+1:],f) for z,f in a for r in range(5)]
  return [((new,tuple(z)),f) for z,f in a]
 # Each plaquette appears exactly twice. Unique outer edges force
 # its representation adjoint between insertions, vacuum before/after.
 # On shared edges two active plaquettes yield R in adj². At every
 # vertex of a straight strip at most two plaquettes meet, and
 # the corresponding trivalent intertwiner is multiplicity-free.
 # Basis: product of active characters, projected on shared reps.
 # Their norm² = product p_R: integrate leaf-plaquette unique path
 # by Schur, tracing its shared adjoint factor. CG gives p_R scalar
 # on remaining adjoint; recurse along strip. Adding a plaquette
 # commutes with other shared projectors, coefficient1 for all new
 # channels. Annihilation is adjoint, coefficient product p_R of
 # removed channels. Other intermediate channels cannot contribute
 # to the target multidegree (each unique edge has only two hits).
 # Nonempty configuration electric energies exactly as above.
 # Intermediate normalization: T psi = sum(g_i W_i)psi+E psi.
 alphas=sorted(product(range(3),repeat=n),key=lambda a:(sum(a),a))
 o=(0,)*n;psi={o:{V:F(1)}};E={o:F(0)}
 for a in alphas[1:]:
  v=defaultdict(F)
  for i,j in enumerate(a):
   if not j:continue
   b=list(a);b[i]-=1
   for s,f in psi[tuple(b)].items():
    for z,g in flip(s,i):v[z]+=f*g
  E[a]=-v.pop(V,F(0))
  for b,e in E.items():
   if not e or b==a or any(x>y for x,y in zip(b,a)):continue
   for s,f in psi[tuple(y-x for x,y in zip(b,a))].items():
    if s!=V:v[s]+=e*f
  psi[a]={s:f/energy(s) for s,f in v.items() if f}
 return E[(2,)*n],sum(len(v) for v in psi.values())
expected=[F(-1,4),F(-6451,766284288),F(-7169007145691793553,7301575752580170020888248320),F(-597431581632363225963154210557912388653571420456687,4813110193029678596986992797286930748104829187975887342220083200)]
for n in range(1,5):
 a,m=coeff(n,[(i,i+1) for i in range(n-1)])
 assert a==expected[n-1]
 print('strip length',n,'order',2*n,'mixed coefficient',a,float(a),'wavefunction terms',m)
 if n>1:
  for cut in range(n-1):
   assert coeff(n,[(i,i+1) for i in range(n-1) if i!=cut])[0]==0
print('PASS exact mixed connected strip coefficients and every disconnected cut cancellation; no convergence radius, gap or continuum inference')
