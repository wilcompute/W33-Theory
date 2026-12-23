"""Exact finite-locking weak-plaquette amplification bounds on actual gauge fiber."""
from pathlib import Path
from fractions import Fraction as F
import collections,json,math
ns={'__file__':__file__};exec(Path(__file__).with_name('augmented_hodge.py').read_text().split('# Sparse numerical')[0],ns)
N=ns['nv'];E=ns['edges'];assert N==27360 and len(E)==85050
ad=[[] for _ in range(N)]
for a,b in E:ad[a].append(b);ad[b].append(a)
def bfs(root):
 d=[-1]*N;d[root]=0;todo=collections.deque([root])
 while todo:
  a=todo.popleft()
  for b in ad[a]:
   if d[b]<0:d[b]=d[a]+1;todo.append(b)
 assert min(d)==0;return collections.Counter(d)
def bessel_lower(k,M=100):
 k=F(k);x=k/2;s0=F(1);s1=x;t0=s0;t1=s1
 for n in range(1,M+1):
  t0*=x*x/(n*n);t1*=x*x/(n*(n+1));s0+=t0;s1+=t1
 # tail t_(M+1) ≤ t_M * ratio, later terms decrease
 r=x*x/((M+1)**2);assert r<1
 return s1/(s0+t0*r/(1-r))
root_types={'frame':ns['frame'],'cell':ns['cell'],'point':ns['point'],'flag':ns['flag'],'triangle':ns['tri']}
D={}
for t,i in root_types.items():D[t]=bfs(i)
diam_bound=2*min(max(d) for d in D.values())
rows=[]
for k in [0,1,2,3,5,10,20,50]:
 if k:t=bessel_lower(k)
 else:t=F(0)
 per={}
 for label,d in D.items():
  amp=sum(n*t**(4*l) for l,n in d.items());assert 1<=amp<=N
  per[label]={'derivative_lower':float(amp/2),'effective_replica_lower':float(amp),'effective_fraction_lower':float(amp/N),'leading_rectangular_surface_per_plaquette_amplification_lower':float(amp)}
 area_scale=F(N)*t**(2*diam_bound)
 rows.append({'mixed_kappa':k,'certified_path_correlation_lower':float(t),'single_plaquette_bounds':per,'large_rectangle_leading_coefficient_amplification_per_area_lower':float(area_scale)})
# Simple compact single-sheet monopole construction in 4D Euclidean cube:
# set four perimeter external links to ±pi/2, all others zero; principal 2-form of
# chosen plaquette is 0 although lift curls to 2π. Each neighboring plaquette ±π/2.
# A single principal integer defect creates oriented 3-cube boundary current.
# Cost bound from 4*6 incident XX faces and 4*degree(terminal) mixed faces.
u=root_types['flag'];assert len(ad[u])==4
print(json.dumps({'fiber_vertices':N,'fiber_edges':len(E),'distance_histograms':{k:dict(v) for k,v in D.items()},'diameter_upper':diam_bound,'finite_lock_bounds':rows,'one_sheet_local_slip_cost_upper':{'beta_external':24,'kappa_mixed':4*len(ad[u])},'scope':'linear plaquette susceptibility and leading minimal-surface coefficient; not a finite-kappa Coulomb proof'},indent=2))
