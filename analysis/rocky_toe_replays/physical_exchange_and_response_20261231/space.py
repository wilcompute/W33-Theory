"""Coupled local cover growth, finite-element common cone, and tensor filter symmetry."""
import numpy as np
from itertools import combinations
from scipy.optimize import linprog
from itertools import product, permutations
from collections import defaultdict, Counter
from scipy.linalg import eigh, null_space
import json, math
from pathlib import Path
import sympy as sp
E=list(filter(any,product([0,1],repeat=3)))
ev=np.array(E)
g=np.eye(3)-np.ones((3,3))/4
l=np.einsum('ij,jk,ik->i',ev,g,ev)
w0=np.array([(-1)**(sum(e)+1) for e in E],float)
TERMS32=[((0, 0, 0), (0, 0, 1), 10), ((0, 0, 0), (0, 1, 0), 1), ((0, 0, 0), (0, 1, 1), -7), ((0, 0, 0), (1, 0, 0), 1), ((0, 0, 0), (1, 0, 1), -7), ((0, 0, 0), (1, 1, 0), 2), ((0, 0, 0), (1, 1, 1), 4), ((0, 0, 1), (0, 0, 1), -2), ((0, 0, 1), (0, 1, 0), 12), ((0, 0, 1), (0, 1, 1), -7), ((0, 0, 1), (1, 0, 0), 9), ((0, 0, 1), (1, 0, 1), -4), ((0, 0, 1), (1, 1, 0), -28), ((0, 0, 1), (1, 1, 1), 23), ((0, 0, 2), (0, 1, 0), 2), ((0, 0, 2), (1, 0, 0), 2), ((0, 0, 2), (1, 1, 1), -2), ((0, 1, 0), (0, 0, 1), 1), ((0, 1, 0), (0, 1, 1), -1), ((0, 1, 0), (1, 0, 1), -2), ((0, 1, 0), (1, 1, 1), 2), ((0, 1, 1), (0, 0, 1), 8), ((0, 1, 1), (0, 1, 0), 1), ((0, 1, 1), (0, 1, 1), -2), ((0, 1, 1), (1, 0, 0), 18), ((0, 1, 1), (1, 0, 1), -24), ((0, 1, 1), (1, 1, 0), -6), ((0, 1, 1), (1, 1, 1), 12), ((0, 1, 2), (0, 1, 0), 2), ((0, 1, 2), (1, 0, 0), 7), ((0, 1, 2), (1, 1, 0), -8), ((0, 1, 2), (1, 1, 1), 1), ((0, 2, 1), (0, 0, 1), 1), ((0, 2, 1), (1, 0, 0), 2), ((0, 2, 1), (1, 0, 1), -2), ((0, 2, 2), (1, 0, 0), 1), ((0, 2, 2), (1, 0, 1), -1), ((1, 0, 0), (0, 0, 1), -5), ((1, 0, 0), (0, 1, 0), -3), ((1, 0, 0), (0, 1, 1), 4), ((1, 0, 0), (1, 0, 1), 2), ((1, 0, 0), (1, 1, 1), -1), ((1, 0, 1), (0, 0, 1), 5), ((1, 0, 1), (0, 1, 0), 15), ((1, 0, 1), (0, 1, 1), -15), ((1, 0, 1), (1, 0, 0), -2), ((1, 0, 1), (1, 0, 1), 4), ((1, 0, 1), (1, 1, 0), 6), ((1, 0, 1), (1, 1, 1), -6), ((1, 0, 2), (0, 1, 0), -5), ((1, 0, 2), (0, 1, 1), 3), ((1, 0, 2), (1, 0, 0), -4), ((1, 0, 2), (1, 1, 0), 4), ((1, 0, 2), (1, 1, 1), -2), ((1, 1, 0), (0, 0, 1), -1), ((1, 1, 0), (0, 1, 1), -1), ((1, 1, 0), (1, 0, 1), 2), ((1, 1, 1), (0, 0, 1), 17), ((1, 1, 1), (0, 1, 0), 5), ((1, 1, 1), (0, 1, 1), -11), ((1, 1, 1), (1, 0, 0), -7), ((1, 1, 1), (1, 0, 1), -2), ((1, 1, 1), (1, 1, 1), 1), ((1, 1, 2), (0, 0, 1), -1), ((1, 1, 2), (0, 1, 0), 7), ((1, 1, 2), (0, 1, 1), -2), ((1, 1, 2), (1, 0, 0), 4), ((1, 1, 2), (1, 0, 1), 4), ((1, 1, 2), (1, 1, 0), -2), ((1, 1, 3), (0, 1, 0), 1), ((1, 1, 3), (1, 0, 0), -2), ((1, 2, 1), (0, 0, 1), 3), ((1, 2, 1), (1, 0, 1), -2), ((1, 2, 2), (0, 0, 1), 2), ((1, 2, 2), (1, 0, 0), 3), ((2, 0, 1), (0, 0, 1), -2), ((2, 0, 1), (0, 1, 0), -4), ((2, 0, 1), (0, 1, 1), 4), ((2, 0, 2), (0, 1, 0), -2), ((2, 0, 2), (0, 1, 1), 2), ((2, 1, 1), (0, 1, 1), 1), ((2, 1, 2), (0, 0, 1), -4)]
def group():
    v=np.vstack([np.eye(3,dtype=int),-np.ones(3,dtype=int)])
    return [s*v[list(p[:3])].T for p in permutations(range(4)) for s in (-1,1)]
def transform(terms,R):
    d=Counter()
    for x,e,a in terms:
        y=R@x;f=R@e
        if min(f)<0:y=y+f;f=-f
        d[tuple(y),tuple(f)]+=a
    return [(x,e,a) for (x,e),a in sorted(d.items()) if a]
def row(terms,k,den=32):
    a=np.zeros(7,complex)
    for x,e,c in terms:a[E.index(e)]+=c/den*np.exp(1j*np.dot(k,x))
    return a
def disp(k):
    z=np.exp(1j*ev@k)
    return np.c_[(z-1)[:,None]*ev,l*(1+z)]
def values(k,terms,averaged,Rrows):
    D=disp(k)
    W=row(terms,k)
    A=row(averaged,k,32*48)
    U=null_space(D.conj().T)
    Q=np.stack([row(rr,k) for rr in Rrows])
    assert np.max(abs(Q@D))<1e-10
    M=Q.conj().T@Q/48
    acoustic=float(sum(abs(np.exp(1j*np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,1]])@k)-1)**2))
    def eig(A):return np.linalg.eigvalsh(U.conj().T@A@U)
    return {"base":acoustic,"original_penalty":eig(np.outer(W.conj(),W)).tolist(),
            "average_row_penalty":eig(np.outer(A.conj(),A)).tolist(),
            "average_energy_penalty":eig(M).tolist()}
def tensor():
    R=group()
    assert len({tuple(r.flatten()) for r in R})==48
    assert all(np.max(abs(r.T@g@r-g))<1e-13 for r in R)
    rrows=[transform(TERMS32,r) for r in R]
    d=Counter()
    for terms in rrows:
        for x,e,a in terms:d[x,e]+=a
    A=[(x,e,a) for (x,e),a in sorted(d.items()) if a]
    assert np.max(abs(row(A,np.zeros(3),32*48)-w0))<1e-13
    # Exact midpoint first moments are rank one for every symmetry copy.
    centers=[]
    for rr in rrows:
        C=sp.zeros(3,7)
        for x,e,a in rr:
            for j in range(3): C[j,E.index(e)] += sp.Rational(int(a)*(2*int(x[j])+e[j]),64)
        w=sp.Matrix([int(v) for v in w0])
        c=C*w/7
        assert C==c*w.T
        centers.append([str(t) for t in c])
    B=[]
    for rr in rrows:
        out=[sum(a*(-1)**int(sum(x)) for x,f,a in rr if f==e) for e in E]
        B.append(out)
    exact=sp.Matrix(B)
    M=exact.T*exact/(48*32**2)
    p=sp.Matrix([(-1)**sum(e) for e in E])
    D=sp.Matrix([[(-1)**sum(e)*ei-ei for ei in e]+[(1+(-1)**sum(e))*sum(e)*(4-sum(e))] for e in E])
    assert exact*D==sp.zeros(48,4)
    assert all(sum(exact[:,i])==0 for i in range(7))
    U=sp.Matrix.hstack(*D.T.nullspace())
    char=(U.T*U).inv()*(U.T*M*U)
    assert sp.expand(char.charpoly().as_expr()-(sp.Symbol("lambda")-1)*(4*sp.Symbol("lambda")-3)**2/16)==0
    # S3 invariant line test and exact affine-center constraints for all denominators <=12.
    center=[]
    for q in range(1,13):
        for c in product(range(q),repeat=3):
            if all(np.all((r@c-np.array(c))%q==0) for r in R):
                center.append((q,c))
    assert all(c==(0,0,0) for q,c in center)
    directions=[np.array(v,float) for v in [(1,0,0),(1,1,1),(1,2,-3)]]
    low={}
    for i,v in enumerate(directions):
        v/=np.linalg.norm(v)
        low[str(i)]=[dict(step=h,**values(v*h,TERMS32,A,rrows)) for h in [.1,.01,.001]]
    corner=values(np.pi*np.ones(3),TERMS32,A,rrows)
    # Avoid storing numerically unstable eigensolvers' very small eigenvalues beyond 10 digits.
    return {"group":48,"row_terms":len(TERMS32),"symmetrized_row_terms":len(A),
        "corner_D_rank":D.rank(),"corner_exact_penalty_charpoly":str(char.charpoly().as_expr().factor()),
        "corner":corner,"low_k":low,"midpoint_first_moment_centers":centers,"tested_centers_denominators_1_to_12":len(center)}
D={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
metric=np.array([[1.,-.5,0.],[-.5,1.,0.],[0.,0.,1.]])
def canon(t): return tuple(sorted(t))
class Mesh:
 def __init__(self):
  faces={canon((i,(i+1)%7,(i+j)%7)) for i in range(7) for j in (3,5)}
  self.cells=set();self.vertices=21;self.faces=defaultdict(set);self.deg=Counter();self.w={}
  for l in range(3):
   for f in sorted(faces):
    lo=[7*l+i for i in f];hi=[7*((l+1)%3)+i for i in f]
    for j in range(3): self.edit(canon(lo[:j+1]+hi[j:]),1)
  for i,j in self.deg:
   self.w[i,j]=np.array([*D[(j-i)%7],(j//7-i//7+1)%3-1],float)
  self.check()
 def edit(self,T,s):
  T=canon(T); assert len(T)==4 and len(set(T))==4
  if s==1: assert T not in self.cells;self.cells.add(T)
  else:self.cells.remove(T)
  for e in combinations(T,2):
   self.deg[e]+=s
   if self.deg[e]==0: del self.deg[e]
  for f in combinations(T,3):
   if s==1:self.faces[f].add(T)
   else:
    self.faces[f].remove(T)
    if not self.faces[f]: del self.faces[f]
 def W(self,i,j):
  if i==j:return np.zeros(3)
  return self.w[i,j] if i<j else -self.w[j,i]
 def addW(self,i,j,w):
  e=canon((i,j));ww=np.array(w) if i<j else -np.array(w)
  if e in self.w: assert np.max(abs(self.w[e]-ww))<1e-9
  else:self.w[e]=ww
 def check(self):
  assert len(self.deg)==self.vertices+len(self.cells)
  for i,j,k in self.faces:
   assert len(self.faces[i,j,k])==2
   assert np.max(abs(self.W(i,j)+self.W(j,k)-self.W(i,k)))<1e-9
 def neigh(self,T):return {f:next(iter(self.faces[f]-{T})) for f in combinations(T,3)}
 def marked(self,T):return len({next(iter(set(U)-set(T))) for U in self.neigh(T).values()})==4
 def coords(self,T,root):return np.array([self.W(root,i) for i in T])
 def beta(self,T,f,U):
  y=next(iter(set(U)-set(f)));ref=f[0]; o=T[0]
  yz=self.W(o,ref)+self.W(ref,y)
  A=np.vstack([self.coords(T,o).T,np.ones(4)])
  b=np.linalg.solve(A,np.r_[yz,1])
  return y,yz,b
 def birth(self,T,a):
  n=self.neigh(T);z=self.coords(T,T[0]).T@a;x=self.vertices;self.vertices+=1
  for i in T:self.addW(i,x,z-self.W(T[0],i))
  self.edit(T,-1)
  for f in n:self.edit((*f,x),1)
  return x,z,n
 def flip(self,T,oldface,U,x,z):
  y,yz,b=self.beta(T,oldface,U)
  self.addW(y,x,z-yz)
  self.edit((*oldface,x),-1);self.edit(U,-1)
  for e in combinations(oldface,2):self.edit((*e,x,y),1)
 def volumes(self):
  return [abs(np.linalg.det(self.coords(T,T[0])[1:]))*math.sqrt(np.linalg.det(metric))/6 for T in self.cells]
def solve(M,T,faces):
 # a is barycentric location; maximize common positivity margin epsilon
 A=[np.eye(4)[i] for i in range(4)];B=[]
 for f in faces:
  U=M.neigh(T)[f];y,yz,b=M.beta(T,f,U);o=next(i for i,t in enumerate(T) if t not in f)
  assert b[o]<-1e-10
  for j in range(4):
   if j==o:continue
   row=b[j]*np.eye(4)[o]-b[o]*np.eye(4)[j]
   A.append(row)
  B.append(b.tolist())
 A=np.array(A)
 # all constraints homogeneous; strict iff maximized minimum >0
 r=linprog([0,0,0,0,-1], A_ub=np.c_[-A,np.ones(len(A))], b_ub=np.zeros(len(A)),A_eq=[[1,1,1,1,0]],b_eq=[1],bounds=[(None,None)]*5,method='highs')
 assert r.success
 return r.x,A,np.array(B)
# Scalar consistent-mass FEM on actual intrinsic toroidal cells. Bloch phase uses local developed displacement.
def fem(M,k):
    n=M.vertices
    K=np.zeros((n,n),complex);Mass=K.copy()
    gi=np.linalg.inv(metric);tot=0
    for T in sorted(M.cells):
        r=M.coords(T,T[0]);X=np.c_[np.ones(4),r];det=np.linalg.det(X)
        V=abs(det)*math.sqrt(np.linalg.det(metric))/6;tot+=V
        grad=np.linalg.inv(X)[1:,:].T
        kk=V*grad@gi@grad.T
        mm=V/20*(np.ones((4,4))+np.eye(4))
        z=np.exp(1j*r@k);f=z.conj()[:,None]*z[None,:]
        K[np.ix_(T,T)]+=kk*f;Mass[np.ix_(T,T)]+=mm*f
    return K,Mass,tot
P=np.array([[7,-2,0],[0,1,0],[0,0,3]],int)
def cover(M,m,coords):
    # Integer deck shifts measured in the seed period basis.
    # Old site representative (i,0,layer), one fresh site representative is the local birth lift.
    rep=np.array(coords);adj={}
    def node(i,c):return (i,tuple(int(x%m) for x in c))
    for i,j in sorted(M.deg):
        d=np.linalg.solve(P,M.W(i,j)+rep[i]-rep[j])
        assert max(abs(d-np.rint(d)))<1e-7
        d=np.rint(d).astype(int)
        for c in product(range(m),repeat=3):
            a=node(i,c);b=node(j,np.array(c)+d)
            adj.setdefault(a,set()).add(b);adj.setdefault(b,set()).add(a)
    assert len(adj)==M.vertices*m**3
    assert sum(map(len,adj.values()))==2*len(M.deg)*m**3
    def grid_node(r):
        x,y,z=r;i=(x+2*y)%7+7*(z%3)
        d=np.linalg.solve(P,np.array(r)-rep[i]);assert max(abs(d-np.rint(d)))<1e-8
        return node(i,np.rint(d).astype(int))
    nodes={r:grid_node(r) for r in product(range(m),repeat=3)}
    assert len(set(nodes.values()))==m**3
    links=0
    for r,v in nodes.items():
        for e in np.eye(3,dtype=int):
            rr=tuple(np.array(r)+e)
            if rr in nodes:assert nodes[rr] in adj[v];links+=1
    assert links==3*m*m*(m-1)
    start=next(iter(adj));seen={start};active={start};rad=0
    while active:
        new=set().union(*(adj[a] for a in active))-seen
        if not new:break
        seen|=new;active=new;rad+=1
    assert len(seen)==len(adj)
    return {"m":m,"sites":len(adj),"edges":len(M.deg)*m**3,"degree_max":max(map(len,adj.values())),
            "cubic_subgraph_sites":len(nodes),"cubic_subgraph_links":links,"eccentricity":rad,
            "volume":m**3*sum(M.volumes())}
def geometry():
    M=Mesh();rep=[(i%7,0,i//7) for i in range(21)]
    T=next(t for t in sorted(M.cells) if M.marked(t))
    K0,M0,V0=fem(M,np.zeros(3))
    # Flat barycentric stellar insertion. New site representative is in marked root lift.
    fs=list(M.neigh(T));a,_,_=solve(M,T,[])
    assert min(a[:4])>0
    a=np.ones(4)/4
    x,z,N=M.birth(T,a)
    M.check();rep.append(tuple(z+rep[T[0]]))
    K1,M1,V1=fem(M,np.zeros(3))
    # Kron/Schur exact static coarse response; nodal mass condensation is Galerkin, not dynamic Schur.
    P1=np.vstack([np.eye(21),np.zeros(21)]);P1[21,list(T)]=a
    err=float(np.max(abs(K0-(K1[:21,:21]-K1[:21,21:]@np.linalg.solve(K1[21:,21:],K1[21:,:21])))))
    masserr=float(np.max(abs(M0-P1.T@M1@P1)))
    assert max(err,masserr)<1e-12
    # Further actual exchange block allowing 2-3 flips: choose max margin, not prescribed dynamics.
    M2=Mesh();T2=next(t for t in sorted(M2.cells) if M2.marked(t));omit=T2[0]
    fs2=[f for f in M2.neigh(T2) if omit in f]
    r,A,B=solve(M2,T2,fs2);assert r[-1]>0
    assert np.max(abs(r-.25))<1e-12 and np.max(abs(B-np.rint(B)))<1e-12
    A4=sp.Matrix(np.rint(A).astype(int).tolist())*sp.ones(4,1)
    assert min(A4)>=1  # exact strict positivity at a=(1/4)^4
    x,z,N=M2.birth(T2,r[:4]);rep2=[(i%7,0,i//7) for i in range(21)]+[tuple(z+rep[T2[0]])]
    # 8 distinct vertex identifiers => periodic copies have disjoint support.
    patch=set(T2)|{next(iter(set(u)-set(T2))) for u in N.values()}
    assert len(patch)==8
    for f in fs2:M2.flip(T2,f,N[f],x,z)
    M2.check()
    K2,Mm2,V2=fem(M2,np.zeros(3));assert abs(V2-V0)<1e-12
    covers=[cover(M2,m,rep2) for m in (2,3,4,5,8)]
    assert len(M2.deg)==154
    # Wave propagation on actual periodic geometry before and after a local exchange per cover cell.
    waves={}
    for name,mesh in [('seed',Mesh()),('inserted',M),('insertion_plus_three_flips',M2)]:
        wave=[]
        for m in [8,16,32,64,128]:
            for r in [(1,0,0),(0,1,0),(0,0,1),(1,2,3)]:
                k=2*np.pi/m*np.linalg.solve(P.T,r)
                K,Mass,V=fem(mesh,k)
                eigen=eigh(K,Mass,eigvals_only=True)
                ideal=k@np.linalg.solve(metric,k)
                wave.append({"m":m,"reciprocal":r,"omega2":float(eigen[0]),"continuum":float(ideal),
                             "ratio":float(eigen[0]/ideal),"optical2":float(eigen[1])})
        waves[name]=wave
    return {"seed":[21,147,126],"grown":[M2.vertices,len(M2.deg),len(M2.cells)],"volume":V0,
            "disjoint_parallel_patch_vertices":len(patch),"marked_tet":T2,"flipped_faces":fs2,"exact_margin":str(min(A4)/4),"opposite_barycentric_integer":np.rint(B).astype(int).tolist(),"static_schur_residual":err,"galerkin_mass_residual":masserr,
            "covers":covers,"waves":waves}
if __name__=='__main__':
    data={"tensor":tensor(),"geometry":geometry()}
    def clean(x):
        if isinstance(x,float):return float(f"{x:.12g}")
        if isinstance(x,list):return [clean(y) for y in x]
        if isinstance(x,dict):return {k:clean(y) for k,y in x.items()}
        return x
    p=Path(__file__).with_suffix('.json')
    p.write_text(json.dumps(clean(data),indent=2)+'\n')
