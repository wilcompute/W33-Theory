"""Autonomous activation holonomy: exact triangle revivals and odd-girth/square coefficients."""
import numpy as np, itertools as it, math,json
from collections import Counter,defaultdict
from scipy.linalg import expm
from fractions import Fraction
def graphH(n,edges,words,h=1,J=1,D=0):
 tags=[x for x in range(1<<n) if x.bit_count()%2==0];ix={x:i for i,x in enumerate(tags)}
 wi={tuple(x):i for i,x in enumerate(words)};d=len(words)
 H=np.zeros((len(tags)*d,len(tags)*d),dtype=np.result_type(h,J,D))
 for i,mask in enumerate(tags):
  for k,w in enumerate(words):
   H[i*d+k,i*d+k]=mask.bit_count()*D
   for a,b in edges:
    active=(mask>>a&1)!=(mask>>b&1);v=list(w)
    if active:v[a],v[b]=v[b],v[a]
    j=ix[mask^(1<<a)^(1<<b)]
    H[j*d+wi[tuple(v)],i*d+k]+=J if active else h
 assert np.array_equal(H,H.T)
 return H
def pmatrix(words,p):
 wi={w:i for i,w in enumerate(words)}
 return np.eye(len(words),dtype=int)[:,[wi[tuple(w[p[i]] for i in range(len(p))) ] for w in words]]
def parity(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2
words=list(it.product(range(3),repeat=3));d=27;E=list(it.combinations(range(3),2))
ps=list(it.permutations(range(3)));Ps6=sum(pmatrix(words,p) for p in ps)
Pa6=sum((-1)**parity(p)*pmatrix(words,p) for p in ps)
Pstd6=6*np.eye(d,dtype=int)-Ps6-Pa6
assert np.array_equal(Ps6@Ps6,6*Ps6) and np.array_equal(Pa6@Pa6,6*Pa6) and np.array_equal(Pstd6@Pstd6,6*Pstd6)
assert np.array_equal(Ps6@Pa6,np.zeros((d,d),int))
assert [np.trace(x)//6 for x in [Ps6,Pa6,Pstd6]]==[10,1,16]
# Exact integer Krylov recurrences for independently chosen h,J,Delta.
checks=0
for h,J,D in [(1,1,0),(1,2,3),(2,-3,5),(3,2,1),(5,3,-2),(0,1,4),(2,0,1)]:
 H=graphH(3,E,words,h,J,D)
 V=lambda P:np.vstack((P,np.zeros((81,27),int)))
 for P,sgn in [(Ps6,1),(Pa6,-1)]:
  v=V(P);hv=H@v
  assert np.array_equal(H@hv,(2*D+sgn*2*J)*hv+3*h*h*v);checks+=1
 v=V(Pstd6);hv=H@v;h2v=H@hv
 assert np.array_equal(H@h2v,4*D*h2v+(-4*D*D+J*J+3*h*h)*hv-6*D*h*h*v);checks+=1
# Exact propagator predicted on all 27 possible qutrit states; 108-dimensional evolution.
cases=[]
for h,J in [(1.,1.),(math.sqrt(5),1.),(1.,.23),(.1,1.),(2.,-3.),(3.,0.)]:
 H=graphH(3,E,words,h,J,0);R=math.sqrt(J*J+3*h*h);T=2*math.pi/R
 U=expm(-1j*T*H);G=(np.exp(-1j*J*T)*Ps6+np.exp(1j*J*T)*Pa6+Pstd6)/6
 residual=max(np.max(np.abs(U[:d,:d]-G)),np.max(abs(U[d:,:d])))
 assert residual<1e-12
 cases.append(dict(h=h,J=J,T=T,phase=J*T,residual=float(residual)))
# Revival timing offset: scalar second-order contraction, cubic logical phase.
H=graphH(3,E,words,1,1,0);classsum=sum(pmatrix(words,p) for p in ps if parity(p))
assert np.array_equal(H[:d,:d],np.zeros((d,d),int))
assert np.array_equal((H@H)[:d,:d],3*np.eye(d,dtype=int))
assert np.array_equal((H@H@H)[:d,:d],2*classsum)
timing=[]
for e in [.02,.01,.005]:
 U=expm(-1j*e*H);A=U[:d,:d]
 expected=np.eye(d)*(1-1.5*e*e)+1j*e**3*classsum/3
 r=np.max(abs(A-expected))
 assert r<2*e**4
 timing.append(dict(offset=e,residual=float(r),residual_over_fourth=float(r/e**4)))
p=words.index((0,0,1));G=(Pstd6-Ps6-Pa6)/6
assert np.allclose(G[:,p][[words.index(w) for w in [(0,0,1),(0,1,0),(1,0,0)]]],[1/3,-2/3,-2/3])
v=G[:,p].reshape(3,9);sing=np.linalg.svd(v,compute_uv=False)
entropy=-sum(x*x*math.log2(x*x) for x in sing if x>1e-14)
# Loop coefficient census by ordered elementary edge histories. A sequence of graph edges toggles
# phases; retain only returns to vacuum, record the data permutation and number of hops.
def histories(n,edges,m,distinct=False):
 c=Counter()
 for seq in (it.permutations(edges,m) if distinct else it.product(edges,repeat=m)):
  mask=0;p=list(range(n));nh=0;den=1
  for k,(a,b) in enumerate(seq):
   if (mask>>a&1)!=(mask>>b&1):p[a],p[b]=p[b],p[a];nh+=1
   mask^=(1<<a)|(1<<b)
   if k<m-1:den*=mask.bit_count()
  if mask==0:c[(nh,tuple(p),den)]+=1
 return c
cyc=[]
for n in range(3,10):
 edges=[(i,(i+1)%n) for i in range(n)]
 c=histories(n,edges,n,True)
 assert sum(c.values())==math.factorial(n)
 assert all(parity(p)==n%2 and nh%2==n%2 for nh,p,den in c)
 assert all(den>0 for nh,p,den in c)
 count=Counter();weighted=defaultdict(Fraction)
 for (nh,p,den),num in c.items():count[nh]+=num;weighted[nh]+=Fraction(num,den)
 # Closed Motzkin/Lagrange coefficient recurrence agrees term-by-term.
 closed={}
 for k in range((n-2)//2+1):
  l=n-2-2*k
  closed[l]=Fraction(n*math.factorial(n-2),math.factorial(k+1)*math.factorial(k)*math.factorial(l)*2**(2*k+1))
 assert dict(weighted)==closed
 assert sum(weighted.values())==Fraction(math.comb(2*n-2,n-1),2**(n-1))
 cyc.append(dict(n=n,hops_count=dict(sorted(count.items())),weighted_by_energy_denominator={k:str(v) for k,v in sorted(weighted.items())},distinct_permutations=len(set(p for _,p,_ in c))))
# Reduced one-marker exact moments on graphs with triangle, pentagon, heptagon and bipartite controls.
mom=[]
for n,edges,g in [(3,E,3),(4,[(0,1),(1,2),(2,3),(3,0)],None),(5,[(i,(i+1)%5) for i in range(5)],5),(7,[(i,(i+1)%7) for i in range(7)],7),(6,[(i,(i+1)%6) for i in range(6)],None),(6,[(i,(i+1)%5) for i in range(5)]+[(0,5)],5)]:
 ws=[tuple(int(i==j) for i in range(n)) for j in range(n)]
 H=graphH(n,edges,ws,2,3,0)
 x=np.eye(H.shape[0],dtype=np.int64)[:,:n]
 for m in range(1,8):
  x=H@x
  if m%2 and (g is None or m<g):assert np.array_equal(x[:n],np.zeros((n,n),int))
  if m==g:
   assert np.max(x[:n]-np.diag(np.diag(x[:n])))>0
   c=histories(n,edges,g,True)
   A=sum(num*(2**(g-nh))*(3**nh)*pmatrix(ws,p) for (nh,p,den),num in c.items())
   assert np.array_equal(A,x[:n])
   mom.append(dict(n=n,odd_girth=g,first_moment_total=int(x[:n].sum()),first_offdiag=int(np.max(x[:n]-np.diag(np.diag(x[:n]))))))
# Fourth-order permutation census for square-only distinct-edge cycles, compare analytic counts.
c=histories(4,[(0,1),(1,2),(2,3),(3,0)],4,True)
nh2={p:v for (nh,p,den),v in c.items() if nh==2}
assert len(nh2)==10 and sorted(nh2.values())==[1]*8+[4]*2
# Wedge-only cycle one-marker generator and dispersion.
disp=[]
for n in [5,6,9,32]:
 ws=[tuple(int(i==j) for i in range(n)) for j in range(n)];G=np.zeros((n,n))
 for i in range(n):
  a,b,c=i,(i+1)%n,(i+2)%n
  for u,v in it.permutations([a,b,c],2):G[u,v]-=1;G[u,u]+=1
 ev=np.sort(np.linalg.eigvalsh(G));k=np.arange(n)*2*np.pi/n
 expected=np.sort(6-4*np.cos(k)-2*np.cos(2*k))
 assert np.max(abs(ev-expected))<1e-12
 disp.append(dict(n=n,gap=float(ev[1]),ratio_gap_k2=float(ev[1]/k[1]**2)))
print(json.dumps(dict(triangle_exact_krylov_checks=checks,triangle_data_irrep_dimensions=[10,1,16],revivals=cases,
 triangle_h_equal_J_one_vs_rest_entropy_bits=entropy,motzkin_cycle_formula_verified=True,timing_controls=timing,odd_cycle_counts=cyc,odd_moment_checks=mom,four_cycle_hop_coefficient_histogram=dict(Counter(nh2.values())),wedge_dispersion=disp),indent=2))
