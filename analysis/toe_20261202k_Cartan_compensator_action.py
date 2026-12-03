import numpy as np,json,itertools
from scipy.linalg import expm
rng=np.random.default_rng(20261202)
N=5;verts=range(6);simp=[(0,1,2,3,4),(1,0,2,3,5)]
edges=sorted(set(tuple(sorted((a,b))) for S in simp for a,b in itertools.combinations(S,2)))
gens=[]
for a,b in itertools.combinations(range(5),2):
 g=np.zeros((5,5));g[a,b]=1;g[b,a]=-1;gens.append(g)
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
eps=np.zeros((5,)*5)
for p in itertools.permutations(range(5)):eps[p]=sign(p)
def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
v=unit(rng.normal(size=(6,5)))
U={e:expm(.2*sum(c*g for c,g in zip(rng.normal(size=10),gens))) for e in edges}
def tr(U,a,b):return U[a,b] if a<b else U[b,a].T
def loop(U,a,b,c):return tr(U,c,a)@tr(U,b,c)@tr(U,a,b)
def F(U,a,b,c):
 h=loop(U,a,b,c);return (h-h.T)/2
def action(U,v):
 S=0.
 for cell in simp:
  for r,a in enumerate(cell):
   b=list(cell[:r]+cell[r+1:]);sg=(-1)**r
   for i,j,k,l in [(0,1,2,3),(0,2,3,1),(0,3,1,2)]:
    S+=sg*np.einsum('ijklm,i,jk,lm',eps,v[a],F(U,a,b[i],b[j]),F(U,a,b[k],b[l]))/5
 return S
def lengths(U,v):return np.array([v[b]@U[a,b]@v[a] for a,b in edges])
g=[expm(.4*sum(c*t for c,t in zip(rng.normal(size=10),gens))) for a in verts]
Ug={e:g[e[1]]@U[e]@g[e[0]].T for e in edges};vg=np.array([g[a]@v[a] for a in verts])
s=action(U,v);gauge=abs(action(Ug,vg)-s);fixed=abs(action(Ug,v)-s);lr=np.max(abs(lengths(Ug,vg)-lengths(U,v)))
# Exact spurious stationary branch: commuting SO5 involutions, every loop skew projection zero.
Q=np.diag([-1.,-1.,1.,1.,1.]);W={e:(Q.copy() if e==(0,1) else np.eye(5)) for e in edges}
loops=[loop(W,*t) for t in sorted(set(tuple(sorted(x)) for cell in simp for x in itertools.combinations(cell,3)))]
nontriv=sum(np.linalg.norm(h-np.eye(5))>1 for h in loops)
grad=[];quad=[];h=1e-4
for e in edges:
 for A in gens:
  Wp=W.copy();Wm=W.copy();Wp[e]=expm(h*A)@W[e];Wm[e]=expm(-h*A)@W[e]
  grad.append((action(Wp,v)-action(Wm,v))/(2*h));quad.append((action(Wp,v)+action(Wm,v))/(h*h))
assert nontriv>0 and gauge<1e-12 and lr<1e-12 and abs(action(W,v))<1e-12
print('RESULT '+json.dumps(dict(links=len(edges),action=s,gauge_residual=gauge,link_length_invariant_residual=float(lr),fixed_compensator_variation=fixed,spurious_nonidentity_loops=int(nontriv),spurious_action=action(W,v),max_spurious_gradient=float(max(abs(x) for x in grad)),max_axis_second_derivative=float(max(abs(x) for x in quad)),scope='Supplied two-four-simplex Euclidean SO5 compensator action using skew holonomy; exact local internal gauge invariance, preserves edge coset lengths, not vertex displacement symmetry. Nontrivial involution loops invisible, exact spurious stationary branch because all projected F vanish. No continuum or physical graviton proof.')),flush=True)
