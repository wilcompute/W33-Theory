"""Exact cubic Pascal / temporal spin bridge, standard Python + sympy + numpy."""
import itertools as it, json, pathlib, math
import sympy as s
P=pathlib.Path(__file__).parent
x,y=s.symbols('x y')
b=[x**3,x*x*y,x*y*y,y**3]
def rep(g):
 a,b0,c,d=g
 return s.Matrix([[s.Poly(e.subs({x:a*x+c*y,y:b0*x+d*y},simultaneous=True),x,y).coeff_monomial(m) for e in b] for m in b])
G=[rep([1,1,0,1]),rep([1,0,1,1])]
z=s.symbols('a:f')
pairs=list(it.combinations(range(4),2))
def alt(v):
 A=s.zeros(4)
 for (i,j),u in zip(pairs,v): A[i,j]=u;A[j,i]=-u
 return A
A=alt(z)
print("Invariant alternating forms",s.linsolve([v for g in G for v in g.T*A*g-A],z))
J=alt([0,0,-3,1,0,0])
assert all(g.T*J*g==J for g in G)
# Real basis: harmonic cubic rotation weight 3 and trace cubic weight 1.
B=s.Matrix([[1,0,1,0],[0,3,0,1],[-3,0,1,0],[0,-1,0,1]])
assert B.det()!=0
print("harmonic J",B.T*J*B)
t=s.symbols('t')
K=rep([1,-t,t,1]).diff(t).subs(t,0)
print("harmonic generator",B.inv()*K*B)
H=B.inv()*K*B
assert H==s.diag(s.Matrix([[0,-3],[3,0]]),s.Matrix([[0,-1],[1,0]]))
def wedge(g):
 return s.Matrix([[g[i,k]*g[j,l]-g[i,l]*g[j,k] for k,l in pairs] for i,j in pairs])
Q=s.zeros(6);Q[0,5]=Q[5,0]=1;Q[1,4]=Q[4,1]=-1;Q[2,3]=Q[3,2]=1
assert all(wedge(g).T*Q*wedge(g)==Q for g in G)
W=wedge(s.eye(4)+t*H).diff(t).subs(t,0)
assert W.charpoly().as_expr().factor()==s.Symbol('lambda')**2*(s.Symbol('lambda')**2+4)*(s.Symbol('lambda')**2+16)
# In harmonic basis, relative plane signs under Q: two stationary scalars, one
# weight 2 pair, one weight 4 pair. Positive and negative inertia by eigenspaces.
for k in (0,2,4):
 V=s.Matrix.hstack(*(W*W+k*k*s.eye(6)).nullspace())
 print("weight",k,"dimension",V.cols,"restricted bilinear",V.T*Q*V)
# over F3 enumerate every subspace of F3^4 using projective points; dimensions 1,2,3.
def canon(v,p=3):
 v=tuple(int(x)%p for x in v)
 if not any(v):return None
 inv=pow(next(x for x in v if x),-1,p)
 return tuple(x*inv%p for x in v)
pts=sorted(set(filter(None,(canon(v) for v in it.product(range(3),repeat=4)))))
planes=set()
for a,b0 in it.combinations(pts,2):
 planes.add(frozenset(filter(None,(canon([i*x+j*y for x,y in zip(a,b0)]) for i,j in it.product(range(3),repeat=2)))))
spaces=[{frozenset([v]) for v in pts},planes,{frozenset(v for v in pts if sum(a*b for a,b in zip(v,u))%3==0) for u in pts}]
assert list(map(len,spaces))==[40,130,40]
def check_lattice(D):
 gs=[D.inv()*g*D for g in G]
 assert all(all(v.is_Integer for v in m) for m in gs)
 maps=[{v:canon(g*s.Matrix(v)) for v in pts} for g in gs]
 invariant=[[sorted(S) for S in ss if all(frozenset(p[v] for v in S)==S for p in maps)] for ss in spaces]
 forms=[]
 for v in it.product(range(3),repeat=6):
  a=alt(v)
  if all(all(int(e)%3==0 for e in g.T*a*g-a) for g in gs):forms.append({"entries":v,"det_mod3":int(a.det())%3})
 assert list(map(len,invariant))==[0,1,0]
 assert len(forms)==3 and all(f["det_mod3"]==0 for f in forms)
 return {"unique_invariant_plane":invariant[1][0],"forms":forms}
D=s.diag(1,3,3,1)
out={"standard":check_lattice(s.eye(4)),"neighbor":check_lattice(D)}
assert out["standard"]["unique_invariant_plane"]==[(0,0,0,1),(1,0,0,0),(1,0,0,1),(1,0,0,2)]
assert out["neighbor"]["unique_invariant_plane"]==[(0,0,1,0),(0,1,0,0),(0,1,1,0),(0,1,2,0)]
# Odd p !=3 nondegenerate; enumerate projective lines for p5/7 and count Lagrangians.
for p in [3,5,7,11,13,17,19,23,29,31]:
 assert int(J.det())%p == (9%p)
# For p3 primitive form rank2 gives extra isotropic lines: count directly.
cnt=sum(all((s.Matrix(u).T*J*s.Matrix(v))[0]%3==0 for u,v in it.combinations(S,2)) for S in planes)
print("degenerate isotropic lines",cnt)
# 3 spinor symmetric (optical 3-boson) realization: weights (3,1,-1,-3)/2;
# antisymmetric pairs give (2,1,0,0,-1,-2). In unitary SU2 realification dimension8.
weights=[1.5,.5,-.5,-1.5]
out.update(real={"harmonic_J":str(B.T*J*B),"generator":str(H),"exterior_weights":sorted(weights[i]+weights[j] for i,j in pairs),"isotropic_lines_char3":cnt})
(P/'cubic.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
# Direct sum of two defining modules repairs the form but not the extension.
# A unipotent generator acquires a size-3 Jordan block in the cubic module,
# as opposed to two size-2 blocks in its semisimplification.
for name,D0 in [('standard',s.eye(4)),('neighbor',D)]:
 n=(D0.inv()*G[0]*D0-s.eye(4)).applyfunc(lambda a:int(a)%3)
 nsq=(n*n).applyfunc(lambda a:int(a)%3);ncube=(nsq*n).applyfunc(lambda a:int(a)%3)
 assert nsq!=s.zeros(4) and ncube==s.zeros(4)
 out[name]['unipotent_square_mod3']=str(nsq)
(P/'cubic.json').write_text(json.dumps(out,indent=2)+'\n')
