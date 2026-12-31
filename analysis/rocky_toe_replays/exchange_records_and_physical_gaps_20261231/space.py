"""Shared face/edge lineage coupling through geometrically legal reversible Pachner moves."""
import numpy as np
from itertools import combinations, permutations, product
from collections import defaultdict, Counter
import math, json
from pathlib import Path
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
def det3(rows):
    a,b,c=[[int(i) for i in r] for r in rows]
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def orient4(rows):
    a,b,c,d=np.asarray(rows,dtype=np.int64)
    return det3([b-a,c-a,d-a])
class Refinement(Mesh):
    def __init__(self):
        self.stars=defaultdict(set); self.audit=Counter(); self.min_margin=1.;self.max_vol_error=0.;self.ie=defaultdict(set);self.scale=24*4096
        super().__init__()
        self.check()
    def edit(self,T,s):
        T=canon(T); super().edit(T,s)
        for e in combinations(T,2):
            if s==1:
                self.stars[e].add(T)
                for j in e:self.ie[j].add(e)
            else:
                self.stars[e].remove(T)
                if not self.stars[e]:
                    del self.stars[e]
                    for j in e:self.ie[j].remove(e)
    def signed(self,T):
        return np.linalg.det(self.coords(T,T[0])[1:])
    def integers(self,r):
        q=np.rint(r*self.scale).astype(np.int64)
        assert np.max(abs(q-r*self.scale))<1e-6
        return q
    def exact_signed(self,T):
        return orient4(self.integers(self.coords(T,T[0])))
    def exact_volume(self,Ts):
        return sum(abs(self.exact_signed(t)) for t in Ts)
    def exact_convex(self,f,p,q):
        r=f[0]
        rows=self.integers(self.coords((*f,p),r));target=self.integers(self.W(r,q))
        denom=orient4(rows);assert denom
        ns=[]
        for i in range(4):
            R=rows.copy();R[i]=target;ns.append(orient4(R)*int(np.sign(denom)))
        assert ns[-1]<0 and min(ns[:3])>0
        self.audit["exact_bipyramid_checks"]+=1
    def measure(self,Ts):
        return sum(abs(self.signed(t)) for t in Ts)
    def check_vol(self,pre,prec,Ts):
        assert self.exact_volume(Ts)==prec and all(self.exact_signed(t)!=0 for t in Ts)
        self.audit["exact_volume_checks"]+=1
        post=self.measure(Ts)
        self.max_vol_error=max(self.max_vol_error,abs(post-pre))
        assert abs(post-pre)<1e-9 and all(abs(self.signed(t))>1e-12 for t in Ts)
    def insert(self,T,z):
        pre=self.measure([T]);prec=self.exact_volume([T]);x=self.vertices;self.vertices+=1
        r=T[0]
        for j in T:self.addW(j,x,z-self.W(r,j))
        self.edit(T,-1);Ts=[canon((*f,x)) for f in combinations(T,3)]
        for t in Ts:self.edit(t,1)
        self.check_vol(pre,prec,Ts);self.audit["1-4"]+=1
        return x
    def convex23(self,f):
        """Barycentric strict feasibility for opposite segment crossing the shared triangle."""
        if len(self.faces[f])!=2:return None
        A,B=sorted(self.faces[f]);p=next(iter(set(A)-set(f)));q=next(iter(set(B)-set(f)))
        if canon((p,q)) in self.deg:return None
        r=f[0]
        X=np.vstack([self.coords((*f,p),r).T,np.ones(4)])
        b=np.linalg.solve(X,np.r_[self.W(r,q),1.])
        if b[-1]>=-1e-12 or min(b[:3])<=1e-12:return None
        margin=min(b[:3])/(1-b[-1]);return A,B,p,q,margin
    def move23(self,f):
        legal=self.convex23(f);assert legal is not None
        A,B,p,q,margin=legal;self.exact_convex(f,p,q);pre=self.measure([A,B]);prec=self.exact_volume([A,B]);self.min_margin=min(self.min_margin,margin)
        self.addW(p,q,self.W(f[0],q)-self.W(f[0],p))
        self.edit(A,-1);self.edit(B,-1)
        Ts=[canon((*e,p,q)) for e in combinations(f,2)]
        for t in Ts:self.edit(t,1)
        self.check_vol(pre,prec,Ts);self.audit["2-3"]+=1
    def move32(self,e):
        assert len(self.stars[e])==3
        A=sorted(self.stars[e]);u,v=e
        f=canon(set().union(*A)-set(e));assert len(f)==3 and f not in self.faces
        r=f[0];X=np.vstack([self.coords((*f,u),r).T,np.ones(4)])
        b=np.linalg.solve(X,np.r_[self.W(r,v),1.])
        assert b[-1]<-1e-12 and min(b[:3])>1e-12
        self.min_margin=min(self.min_margin,min(b[:3])/(1-b[-1]))
        self.exact_convex(f,u,v);pre=self.measure(A);prec=self.exact_volume(A)
        for t in A:self.edit(t,-1)
        assert e not in self.deg
        self.w.pop(e)
        Ts=[canon((*f,j)) for j in e]
        for t in Ts:self.edit(t,1)
        self.check_vol(pre,prec,Ts);self.audit["3-2"]+=1
    def relocate(self,x,delta):
        es=list(self.ie[x]);Ts=set().union(*(self.stars[e] for e in es))
        old={t:self.signed(t) for t in Ts};olde={t:self.exact_signed(t) for t in Ts}
        for i,j in es:self.w[i,j]+=delta if j==x else -delta
        new={t:self.signed(t) for t in Ts};newe={t:self.exact_signed(t) for t in Ts}
        assert all(olde[t]*newe[t]>0 for t in Ts) and sum(map(abs,olde.values()))==sum(map(abs,newe.values()))
        self.audit["exact_relocation_checks"]+=1
        assert min(old[t]*new[t] for t in Ts)>0
        assert all(abs(v)>1e-12 for v in new.values())
        assert abs(sum(map(abs,old.values()))-sum(map(abs,new.values())))<1e-9
        self.audit["relocations"]+=1
    def stellar_tet(self,T):
        return self.insert(T,self.coords(T,T[0]).mean(axis=0))
    def stellar_face(self,f,eps):
        T=min(self.faces[f]);q=next(iter(set(T)-set(f)));r=T[0]
        target=self.coords(f,r).mean(axis=0);z=(1-eps)*target+eps*self.W(r,q)
        x=self.insert(T,z);self.move23(f);self.relocate(x,target-z)
        return x
    def stellar_edge(self,e,eps):
        u,v=e;T=min(self.stars[e]);other=sorted(set(T)-set(e));assert len(other)==2
        r=T[0]
        target=self.coords(e,r).mean(axis=0);z=(1-eps)*target+eps*self.coords(other,r).mean(axis=0)
        oldstar=sorted(self.stars[e]);n=len(oldstar)
        x=self.insert(T,z);flips=0
        # Two fronts move around the link ring of uv, growing the incident star of x.
        while len(self.stars[e])>3:
            good=[]
            for w in sorted(set().union(*self.stars[e])-set(e)-{x}):
                f=canon((*e,w));adj=self.faces[f]
                a,b=sorted(adj)
                if (x in a)==(x in b):continue
                legal=self.convex23(f)
                if legal is not None:good.append((legal[-1],f))
            assert good, (e,n,flips)
            # choose the most robust convex next face; no global coordinate use beyond support.
            _,f=max(good);self.move23(f);flips+=1
        assert flips==n-2
        self.move32(e);self.relocate(x,target-z)
        assert set().union(*(t for q in self.ie[x] for t in self.stars[q]))==set().union(*oldstar)|{x}
        return x,n
    def barycentric(self):
        oldV=self.vertices;oldT=sorted(self.cells);oldF=sorted(self.faces);oldE=sorted(self.deg)
        oldvol=self.measure(oldT);oldec=self.exact_volume(oldT)
        labels={frozenset([i]):i for i in range(oldV)}
        for i in oldT:labels[frozenset(i)]=self.stellar_tet(i)
        for i in oldF:labels[frozenset(i)]=self.stellar_face(i,2**-12)
        hist=Counter()
        for i in oldE:
            x,n=self.stellar_edge(i,2**-12);hist[n]+=1;labels[frozenset(i)]=x
        expected=set()
        for T in oldT:
            for p in permutations(T):expected.add(canon(tuple(labels[frozenset(p[:j])] for j in range(1,5))))
        assert expected==self.cells
        # Four-coloring by original simplex rank checked on all born cells.
        color={v:len(k)-1 for k,v in labels.items()}
        assert all(len({color[v] for v in T})==4 for T in self.cells)
        self.check();assert abs(self.measure(self.cells)-oldvol)<1e-8
        assert self.exact_volume(self.cells)==oldec
        return dict(equilateral_deficit_change_pi=2*(len(self.deg)-len(oldE))-6*math.acos(1/3)*(len(self.cells)-len(oldT))/math.pi,old_counts=[oldV,len(oldE),len(oldF),len(oldT)],
                    new_counts=[self.vertices,len(self.deg),len(self.faces),len(self.cells)],
                    edge_link_valence_histogram=dict(sorted(hist.items())),
                    equivalent_stellar_cells=len(expected),four_coloring_cells=len(self.cells),
                    max_degree=max(Counter(i for e in self.deg for i in e).values()),
                    moves=dict(self.audit),min_bipyramid_crossing_barycentric=self.min_margin,
                    max_local_volume_residual=self.max_vol_error,
                    volume=self.measure(self.cells)*math.sqrt(np.linalg.det(metric))/6)
def label_obstruction():
    # On an old edge a,b, the old tet has other c,d. Tet center fifth color.
    # Two old adjacent face centers have c and d, so no center color available.
    trials=0
    for a,b,c,d,f in permutations(range(5)):
        face1={a,b,c};face2={a,b,d};tet={a,b,c,d}
        assert set(range(5))-tet=={f}
        new_F1=set(range(5))-(face1|{f});new_F2=set(range(5))-(face2|{f})
        assert new_F1=={d} and new_F2=={c}
        assert {a,b,f}|new_F1|new_F2==set(range(5))
        trials+=1
    return {"all_old_coloring_cases":trials,"available_edge_center_colors":0}

from scipy.spatial import cKDTree
from heapq import heappop,heappush
def subdiv(r):
    V=[(0.,0.,0.),(1.,0.,0.),(0.,1.,0.),(0.,0.,1.)];T=[(0,1,2,3)];ps=list(permutations(range(4)))
    for _ in range(r):
        center={};nv=list(V);nt=[]
        for t in T:
            for k in (2,3,4):
                for a in combinations(t,k):
                    a=tuple(sorted(a))
                    if a not in center:center[a]=len(nv);nv.append(tuple(np.array([V[i] for i in a]).mean(axis=0)))
            for p in ps:
                a=[t[j] for j in p];nt.append((a[0],*(center[tuple(sorted(a[:k]))] for k in (2,3,4))))
        V,T=nv,nt
    G=[set() for _ in V]
    for t in T:
        for a,b in combinations(t,2):G[a].add(b);G[b].add(a)
    return np.array(V),T,G

def witness(V,G,m):
    # place a cube deep within the parent tetra; nearest vertices from KDtree.
    grid=np.array(list(product(np.linspace(.04,.28,m),repeat=3)))
    nodes=cKDTree(V).query(grid)[1]
    if len(set(nodes))<len(nodes):return None
    a=range(m)
    E=[]
    for v in product(a,repeat=3):
        for e in np.eye(3,dtype=int):
            w=tuple(v+e)
            if max(w)<m:E.append((np.ravel_multi_index(v,(m,m,m)),np.ravel_multi_index(w,(m,m,m))))
    # shortest node-disjoint path around each desired segment; all grid vertices reserved.
    reserved=set(nodes);used=set();paths=[]
    for i,j in E:
        u=int(nodes[i]);v=int(nodes[j]);a=grid[i];b=grid[j];d=b-a
        # penalty for departure from the geometric segment
        t=np.clip((V-a)@d/(d@d),0,1);dist=np.linalg.norm(V-a-t[:,None]*d,axis=1)
        todo=[(0.,u)];D={u:0.};prev={}
        forbidden=(reserved|used)-{u,v}
        while todo:
            cost,x=heappop(todo)
            if cost>D[x]:continue
            if x==v:break
            for y in sorted(G[x]):
                if y in forbidden:continue
                w=cost+np.linalg.norm(V[y]-V[x])*(1+50*dist[y]/np.linalg.norm(d))
                if w<D.get(y,1e10):D[y]=w;prev[y]=x;heappush(todo,(w,y))
        if v not in D:return None
        p=[v]
        while p[-1]!=u:p.append(prev[p[-1]])
        p.reverse();assert not used.intersection(p[1:-1]);used.update(p[1:-1]);paths.append(p)
    return {'m':m,'nodes':nodes.tolist(),'paths':paths,'internal_vertices':len(used),'max_route_edges':max(len(p)-1 for p in paths)}

def grid_minor_certificates():
    out=[]
    for r in (2,3,4):
        V,T,G=subdiv(r);w=witness(V,G,r);assert w is not None
        nodes=set(w['nodes']);used=set();E=set()
        for path in w['paths']:
            u,v=path[0],path[-1];assert u in nodes and v in nodes and u!=v
            assert len(set(path))==len(path) and not nodes.intersection(path[1:-1])
            assert not used.intersection(path[1:-1]);used.update(path[1:-1])
            assert all(b in G[a] for a,b in zip(path,path[1:]))
            E.add(tuple(sorted((u,v))))
        intended=set()
        for x in product(range(r),repeat=3):
            for d in np.eye(3,dtype=int):
                y=tuple(np.array(x)+d)
                if max(y)<r:
                    i=np.ravel_multi_index(x,(r,r,r));j=np.ravel_multi_index(y,(r,r,r))
                    intended.add(tuple(sorted((w['nodes'][i],w['nodes'][j]))))
        assert E==intended and len(E)==3*r*r*(r-1)
        w.update(rounds=r,subdivided_tetrahedra=len(T),subdivided_vertices=len(V),grid_edges=len(E))
        out.append(w)
    return out

if __name__=='__main__':
    M=Refinement();out={"refinement":M.barycentric(),"label_obstruction":label_obstruction(),"grid_minors":grid_minor_certificates()}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
