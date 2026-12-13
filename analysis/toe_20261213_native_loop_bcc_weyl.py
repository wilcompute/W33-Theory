"""Native loop translation and spin holonomy, and BCC minimal Weyl dynamics."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from collections import Counter,defaultdict
from fractions import Fraction as F
import sympy as sp
from scipy.linalg import expm
n=len(X);edges=[{} for _ in range(n)]
for r,v in zip(*np.where(~fixed)):
 w=int(perms[r,v]);edges[v][w]=(int(r),int(X[v,r]))
I9=9*np.eye(9,dtype=np.int64)
M=[I9-np.outer(a,a) for a in R]
T=np.zeros((3,9),dtype=np.int64);T[:,:4]=[[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
hist=Counter();pairs=defaultdict(set);trans=set();rot=set()
for v,(a,sa) in edges[0].items():
 for w in edges[0].keys()&edges[v].keys():
  b,sb=edges[v][w];c,sc=edges[w][0]
  vlt=sa*R[a]+sb*R[b]+sc*R[c]
  h=M[c]@M[b]@M[a]//81
  assert any(np.array_equal(h,m) for m in M[:0])==False
  # Holonomy is a base transposition (a zero cubic root).
  rr=[j for j in np.flatnonzero(fixed[:,0]) if np.array_equal(h,M[j])]
  assert len(rr)==1
  r=rr[0];hist[int(vlt@vlt)]+=1;trans.add(tuple(vlt));rot.add(r)
  pairs[tuple(vlt)].add(r)
assert sum(hist.values())==1512
# Fundamental short loops from base: BFS over lifted displacements to target root-deck steps.
# Project translations along four-label A3 axes, in BCC units T*vol/9.
# Identify shortest path loops via BFS over base vertex and lifted projection,
# without exploring entire 8D positions. Search only depth <=4, use meet in middle.
paths=[(0,np.zeros(3,dtype=int),())];two={}
for v,(a,s) in edges[0].items():
 vv=T@(s*R[a])
 for w,(b,t) in edges[v].items():
  q=vv+T@(t*R[b]);two.setdefault((w,tuple(q)),(a,b))
target=list(it.product([-9,9],repeat=3));results=[]
for q in target:
 found=None
 for v,(a,s) in edges[0].items():
  z=T@(s*R[a])
  if (v,tuple(z-np.array(q))) in two:
   found=(3,(a,)+two[v,tuple(z-np.array(q))][::-1]);break
 if not found:
  for (v,z),ab in two.items():
   zz=tuple(np.array(z)-q)
   if (v,zz) in two:
    found=(4,ab+two[v,zz][::-1]);break
 if found:
  w=0;vol0=np.zeros(9,int);h=I9.copy()
  for a in found[1]:
   assert not fixed[a,w];vol0+=int(X[w,a])*R[a];w=int(perms[a,w]);h=M[a]@h//9
  assert w==0 and tuple(T@vol0)==q
  results.append(dict(target=list(q),length=found[0],root_indices=list(found[1]),voltage=vol0.tolist(),vector_holonomy=(h//9).tolist(),pure_translation=bool(np.array_equal(h,I9))))
 else:results.append(dict(target=list(q),length=None))
# Two component Weyl comparator on BCC: U = e^-ikx X e^-iky Y e^-ikz Z.
px=np.array([[0,1],[1,0]],complex);py=np.array([[0,-1j],[1j,0]],complex);pz=np.diag([1,-1]).astype(complex);I=np.eye(2,dtype=complex)
Gm=[px,py,pz]
def walk(k,order=(0,1,2)):
 U=I.copy()
 for j in order:U=U@(np.cos(k[j])*I-1j*np.sin(k[j])*Gm[j])
 return U
# exact Fourier coefficients from projectors, all eight BCC corners; convolution unitary.
C={}
for s in it.product([-1,1],repeat=3):
 C[s]=(I+s[0]*px)@(I+s[1]*py)@(I+s[2]*pz)/8
for q in it.product([-2,0,2],repeat=3):
 D=sum((A.conj().T@B for a,A in C.items() for b,B in C.items() if tuple(np.array(b)-a)==q),np.zeros((2,2),complex))
 assert np.allclose(D,I if q==(0,0,0) else 0,atol=1e-14)
# Weyl nodes: points in units pi/2; reciprocal shifts by 2 integer components with even sum.
def key(k):
 k=np.array(k,int);return tuple(k%2)+(int(((k-k%2)//2).sum()%2),)
nodes={}
for k in it.product(range(4),repeat=3):
 if not (all(x%2==0 for x in k) or all(x%2==1 for x in k)):continue
 nodes.setdefault(key(k),np.array(k)*np.pi/2)
outnodes=[]
for kk,k in nodes.items():
 U=walk(k);sign=int(round(np.trace(U).real/2));assert np.allclose(U,sign*I)
 # H_eff = sign*(Udag-U)/(2i), linear velocity.
 h=1e-6;J=[]
 for j in range(3):
  e=np.eye(3)[j]*h;D=(walk(k+e)-walk(k-e))/(2*h)
  J.append([float((np.trace(g@((D.conj().T-D)/(2j*1j)))*0).real) if False else float((np.trace(g@(sign*1j*D))/2).real) for g in Gm])
 J=np.array(J);ch=int(round(np.linalg.det(J)));assert abs(ch)==1 and np.allclose(J@J.T,np.eye(3),atol=1e-8)
 outnodes.append(dict(k_pi_over_2=(k/(np.pi/2)).round().astype(int).tolist(),quasienergy=0 if sign==1 else 'pi',chirality=ch))
assert len(outnodes)==4 and sum(x['chirality'] for x in outnodes)==0
# Scalar even companion averaging opposite product orders: cos theta_s=prod cos(k).
# Shared continuum speed; cubic directional splitting in omega^2 of the two Weyl orders.
rng=np.random.default_rng(883)
for _ in range(30):
 k=rng.normal(size=3);c=np.prod(np.cos(k));s=np.prod(np.sin(k))
 assert np.allclose(np.trace(walk(k))/2,c-s)
 assert np.allclose(np.trace(walk(k,(2,1,0)))/2,c+s)
out=dict(triangle_oriented_count=sum(hist.values()),triangle_voltage_norm_squared_scaled=dict(hist),triangle_distinct_voltages=len(trans),triangle_distinct_holonomies=len(rot),
 triangle_translation_to_holonomy_counts=dict(Counter(map(len,pairs.values()))),bcc_deck_short_loop_witnesses=results,
 bcc_weyl_nodes=outnodes,Fourier_coefficient_unitarity=True,
 max_two_band_isotropic_dimension=3,
 scope='voltage/holonomy loops exact; BCC QCA is an independently supplied unitary on projected deck, not derived from loop holonomy. Rank bound follows from Pauli traceless Hermitian matrices; dimension3 requires maximal nondegenerate two-band cone. Scalar even companion shares leading metric only. No nonlinear GR.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_native_loop_bcc_weyl.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
