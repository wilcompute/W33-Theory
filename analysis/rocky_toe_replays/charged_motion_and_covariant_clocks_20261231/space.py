"""Exact coherent K5 face recoupling and record-compatible geometric updates."""
import sympy as s
import numpy as np
from itertools import combinations, product, permutations
from collections import Counter, defaultdict, deque
from pathlib import Path
import math, json
E5=list(combinations(range(5),2))
words=['XII','IXI','IIX','XXX','IIZ','IZI','XZZ','ZII','ZXZ','ZZX']
one=s.eye(2);X=s.Matrix([[0,1],[1,0]]);Z=s.diag(1,-1);Y=s.Matrix([[0,-s.I],[s.I,0]])
paulis={a:s.kronecker_product(*[dict(I=one,X=X,Y=Y,Z=Z)[v] for v in a]) for a in map(''.join,product('IXYZ',repeat=3))}
P=dict(zip(E5,[paulis[w] for w in words]))
I8=s.eye(8);id5=tuple(range(5))
def mul(p,q):return tuple(p[q[i]] for i in range(5))
def inv(p):return tuple(p.index(i) for i in range(5))
def trp(e):
    p=list(id5);a,b=e;p[a],p[b]=p[b],p[a];return tuple(p)
def cyctype(p):
    seen=set();out=[]
    for i in range(5):
        if i in seen:continue
        j=i;n=0
        while j not in seen:seen.add(j);n+=1;j=p[j]
        out.append(n)
    return tuple(sorted(out))
def choices(e):
    F=set(id5)-set(e);A=[P[x] for x in combinations(sorted(F),2)]
    Q=[(I8-a)/2 for a in A];u=I8
    assert all(a*b==b*a for a,b in combinations(A,2))
    for a,b in combinations(Q,2):u=u*(I8-2*a*b)
    out=[]
    for v in product(range(2),repeat=3):
        g=u
        for i in range(3):
            if v[i]:g=g*A[i]
        assert g*g==I8 and g.T==g
        for B in A:assert g*B*g==B
        for f,B in P.items():
            target=P[tuple(sorted(trp(e)[i] for i in f))]
            assert g*B*g in (target,-target)
        out.append(g)
    return out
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
class RecordMesh(Refinement):
    def __init__(self):
        super().__init__();self.link={f:self.canon_link(f) for f in self.faces};self.rec=Counter();self.edge_stats={};self.record_masks=[]
    def chart(self,T,c):
        q=tuple(c[i] for i in T);return q+tuple(set(id5)-set(q))
    def canon_link(self,f):
        T,U=sorted(self.faces[f]);p=[None]*5
        for i in f:p[T.index(i)]=U.index(i)
        p[next(i for i,v in enumerate(p[:4]) if v is None)]=next(i for i in range(4) if U[i] not in f)
        p[4]=4;return tuple(p)
    def ordered(self,f,T,U):
        assert self.faces[f]=={T,U}
        return self.link[f] if T<U else inv(self.link[f])
    def valid(self,f):
        T,U=sorted(self.faces[f]);p=self.link[f]
        return tuple(sorted(p))==id5 and all(p[T.index(v)]==U.index(v) for v in f)
    def start(self,old,support):
        old=set(old);assert len(support)==5
        c={v:i for i,v in enumerate(sorted(support))}
        chart={T:self.chart(T,c) for T in old}
        boundary={};internal=[]
        for f in sorted({f for T in old for f in combinations(T,3)}):
            T,U=sorted(self.faces[f]);assert T in old or U in old
            if T in old and U in old:
                target=mul(inv(chart[U]),chart[T]);actual=self.link[f]
                correction=mul(target,inv(actual))
                if correction!=id5:
                    facecolors={U.index(v) for v in f}
                    e=tuple(sorted(set(id5)-facecolors))
                    assert correction==trp(e)
                    self.rec["face_bit_changes"]+=1
                    # Retain original bit in history; no erasure is inferred.
                internal.append((f,actual,target))
            else:
                T,U=(T,U) if T in old else (U,T)
                boundary[f]=(T,U,self.ordered(f,T,U))
        mask=sum((actual!=target)<<i for i,(f,actual,target) in enumerate(internal))
        self.record_masks.append(mask)
        for i,(f,actual,target) in enumerate(internal):
            T,U=sorted(self.faces[f]);e=tuple(sorted(set(id5)-{U.index(v) for v in f}))
            assert actual==mul(trp(e) if mask>>i&1 else id5,target)
            self.rec["old_internal_reconstruction_checks"]+=1
        self.rec["old_internal_links"]+=len(internal)
        self.rec["old_boundary_links"]+=len(boundary)
        return c,chart,boundary,internal
    def finish(self,patch,new):
        c,chart,boundary,internal=patch;new=set(new);bornfaces={f for T in new for f in combinations(T,3)}
        for f,_,_ in internal:del self.link[f]
        for f in bornfaces:
            T,U=sorted(self.faces[f]);assert T in new or U in new
            if T in new and U in new:
                p=mul(inv(self.chart(U,c)),self.chart(T,c));self.link[f]=p
                self.rec["new_internal_links"]+=1
            else:
                old,out,q=boundary[f];inn=T if T in new else U
                assert out==(U if T in new else T)
                # Chart of common five-color patch replaces old chart; external transport preserved.
                C=mul(inv(chart[old]),self.chart(inn,c))
                p=mul(q,C);self.link[f]=p if inn<out else inv(p)
                assert mul(self.ordered(f,inn,out),inv(C))==q
                self.rec["boundary_transport_checks"]+=1
            assert self.valid(f)
        assert len(self.link)==len(self.faces)
    def insert(self,T,z):
        x=self.vertices;patch=self.start([T],set(T)|{x})
        r=super().insert(T,z)
        self.finish(patch,[canon((*f,x)) for f in combinations(T,3)])
        return r
    def move23(self,f):
        A,B,p,q,_=self.convex23(f)
        patch=self.start([A,B],set(A)|set(B));super().move23(f)
        self.finish(patch,[canon((*e,p,q)) for e in combinations(f,2)])
    def move32(self,e):
        A=sorted(self.stars[e]);f=canon(set().union(*A)-set(e))
        patch=self.start(A,set().union(*A));super().move32(e)
        self.finish(patch,[canon((*f,j)) for j in e])
    def group(self):
        T0=min(self.cells);charts={T0:id5};todo=deque([T0]);generators=set()
        while todo:
            T=todo.popleft()
            for f in combinations(T,3):
                U=next(iter(self.faces[f]-{T}));p=mul(self.ordered(f,T,U),charts[T])
                if U not in charts:charts[U]=p;todo.append(U)
                else:generators.add(mul(inv(charts[U]),p))
        assert len(charts)==len(self.cells)
        group={id5};todo=deque([id5])
        while todo:
            p=todo.popleft()
            for q in generators:
                r=mul(p,q)
                if r not in group:group.add(r);todo.append(r)
        return group
    def loop(self,e):
        Ts=self.stars[e]
        start=min(Ts);T=start;p=id5;previous=None;vis=set()
        while T not in vis:
            vis.add(T)
            moves=[f for f in combinations(T,3) if set(e)<=set(f) and f!=previous]
            f=min(moves);U=next(iter(self.faces[f]-{T}));p=mul(self.ordered(f,T,U),p);previous=f;T=U
        assert T==start and vis==Ts
        assert all(p[start.index(i)]==start.index(i) for i in e)
        return p
    def local(self):
        cnt=Counter(str(cyctype(self.loop(e))) for e in self.stars)
        return dict(cnt)
    def flipbit(self,f):
        T,U=sorted(self.faces[f])
        e=tuple(sorted(set(id5)-{U.index(v) for v in f}))
        self.link[f]=mul(trp(e),self.link[f])
        assert self.valid(f)
def charge_selection():
    es=[(0,1),(1,2),(2,3),(3,4)]
    B=[choices(e) for e in es];pairs=list(combinations(range(4),2))
    C={};eig={};strict={};half={}
    for i,j in pairs:
        m=3 if j==i+1 else 2;L=2*m
        for a,b in product(range(8),repeat=2):
            z=(B[i][a]*B[j][b])**m
            key=i,j,a,b
            C[key]=8-(z-I8).rank()
            strict[key]=z==I8
            half[key]=z==(I8 if m==3 else -I8)
            ev=np.linalg.eigvals(np.array(z,dtype=float));phi=np.angle(ev)
            eig[key]=np.sort(-2*np.cos((2*np.pi*np.arange(L)[None,:]+phi[:,None])/L).ravel())
    V=list(product(range(8),repeat=4));caps=[];all_e=[];stricts=[];halfs=[]
    for v in V:
        keys=[(i,j,v[i],v[j]) for i,j in pairs]
        c=sum(C[q] for q in keys);caps.append(c)
        stricts.append(all(strict[q] for q in keys));halfs.append(all(half[q] for q in keys))
        ee=np.sort(np.concatenate([eig[q] for q in keys]));all_e.append(np.r_[0,np.cumsum(ee)])
    assert sum(stricts)==9 and sum(halfs)>0
    max_bad=max(c for c,b in zip(caps,stricts) if not b)
    capcnt=Counter(caps)
    E=np.array(all_e);minima=E.min(axis=0);stricts=np.array(stricts);halfs=np.array(halfs)
    cand=[]
    for n in range(241):
        selected=np.abs(E[:,n]-minima[n])<1e-9
        cand.append(dict(N=n,minimum=float(minima[n]),number=int(sum(selected)),
            ordinary=int(sum(selected&stricts)),half_preferred=int(sum(selected&halfs))))
    assert all(cand[n]['number']==9 for n in range(max_bad+1,49))
    assert cand[120]['number']==sum(halfs) and cand[120]['half_preferred']==sum(halfs)
    # Half-filled exact sign competitors: all disjoint minus, all adjacent plus.
    selected_half=[v for v,h in zip(V,halfs) if h]
    # Weighted local ring check: arbitrary positive hopping weights, 8 fermions fill the bottom-band multiplet.
    # Formal Perron/diamagnetic proof controls all choices; numerics check 24 Hamiltonians.
    rng=np.random.default_rng(713)
    residual=[]
    for L in [4,6]:
        for trial in range(4):
            h=rng.uniform(.15,2,L);H=np.zeros((L,L),complex)
            for i in range(L):j=(i+1)%L;H[i,j]=H[j,i]=-h[i]
            l0=np.linalg.eigvalsh(H)[0]
            for phi in [.2,1.,np.pi]:
                phases=[0.]*7+[phi];ev=[]
                for phase in phases:
                    A=H.copy();A[0,-1]*=np.exp(1j*phase);A[-1,0]=A[0,-1].conj();ev.extend(np.linalg.eigvalsh(A))
                diff=sum(sorted(ev)[:8])-8*l0;assert diff>1e-9
                residual.append(dict(L=L,trial=trial,nontrivial_phase=phi,filled_gap=round(float(diff),12)))
    # Fixed charge N per weighted ring, allowing arbitrary unknown phase channels;
    # use 8 to fill the maximal (-2h) degeneracy without assuming separately conserved eigenspace populations.
    return dict(assignments=4096,max_rejected_ground_capacity=max_bad,min_global_charge_selects_only_ordinary=max_bad+1,
        capacity_histogram=dict(sorted(capcnt.items())),ordinary_assignments=sum(stricts),half_selected_assignments=selected_half,
        whole_charge_scan=cand,weighted_ring_checks=residual)
def stress():
    # Regular triangular bipyramid; the 4 adjacent color exchanges are edges 01,12,23,34 of the 5-vertex patch.
    r=[s.Matrix([0,0,0]),s.Matrix([1,0,0]),s.Matrix([s.Rational(1,2),s.sqrt(3)/2,0]),
       s.Matrix([s.Rational(1,2),s.sqrt(3)/6,s.sqrt(s.Rational(2,3))]),
       s.Matrix([s.Rational(1,2),s.sqrt(3)/6,-s.sqrt(s.Rational(2,3))])]
    es=[(0,1),(1,2),(2,3),(3,4)];n=[]
    for i,j in es:
        d=r[j]-r[i];n.append(s.simplify(d/s.sqrt(d.dot(d))))
    D=[a*a.T for a in n];K=s.zeros(3,3)
    for a in D:K+=24*a
    K=s.simplify(K)
    # Projective-minus-ordinary excess: 8 sum_{disjoint pairs} (a+b−sqrt(a²+b²)).
    pair=[(i,j) for i,j in combinations(range(4),2) if j>i+1]
    defect=s.zeros(3,3)
    for i,j in pair:defect-=8*(1-1/s.sqrt(2))*(D[i]+D[j])
    defect=s.simplify(defect)
    # Hessian in independent fractional squared-length strains u_i, h_i=e^-u_i; h0=1.
    stiff=s.zeros(4);d=8-6*s.sqrt(2);o=2*s.sqrt(2)
    for i,j in pair:stiff[i,i]+=d;stiff[j,j]+=d;stiff[i,j]+=o;stiff[j,i]+=o
    u=s.symbols('u0:4')
    exact=8*sum(s.exp(-u[i])+s.exp(-u[j])-s.sqrt(s.exp(-2*u[i])+s.exp(-2*u[j])) for i,j in pair)
    actual=s.simplify(s.hessian(exact,u).subs(dict.fromkeys(u,0)));assert actual==stiff
    # Check metric derivatives under noncommuting traceless affine shears using actual weighted square spectrum.
    shear=[np.diag([1,-1,0]),np.diag([0,1,-1]),np.array([[0,1,0],[1,0,0],[0,0,0]]),
           np.array([[0,0,1],[0,0,0],[1,0,0]])]
    Dh=np.array([np.array(a,dtype=float).reshape(3,3) for a in D]);exactstress=np.array(defect,dtype=float)
    def energy(e,t):
        h=np.exp(-e*np.einsum('ijk,jk->i',Dh,t));f=0.
        for i,j in pair:
            a,b=h[i],h[j]
            H=np.zeros((4,4))
            for k in range(4):
                l=(k+1)%4;val=-(a if k%2==0 else b);H[k,l]=H[l,k]=val
            e0=np.linalg.eigvalsh(H)[0]
            H[0,3]*=-1;H[3,0]*=-1
            ep=np.linalg.eigvalsh(H)[0]
            f+=8*(ep-e0)
        return f
    checks=[]
    for T in shear:
        num=(energy(1e-5,T)-energy(-1e-5,T))/2e-5;theory=float(np.sum(T*exactstress))
        assert abs(num-theory)<1e-8
        checks.append([num,theory])
    # At half filling in the massive staggered comparison projective flux is favored for all a,b>0:
    # strict concavity sqrt yields 2 sqrt(d²+a²+b²) > sqrt(d²+(a+b)²)+sqrt(d²+(a−b)²).
    f=[]
    for a,b,d0 in product([.1,.5,1.,2.],[.2,.7,1.,3.],[0.,.5,4.]):
        delta=2*np.sqrt(d0*d0+a*a+b*b)-np.sqrt(d0*d0+(a+b)**2)-np.sqrt(d0*d0+(a-b)**2)
        assert delta>0;f.append(float(delta))
    def fmt(A):return [[str(s.simplify(v)) for v in row] for row in A.tolist()]
    return dict(bipyramid_ordinary_ground_metric_derivative=fmt(K),projective_defect_metric_derivative=fmt(defect),
        bond_fractional_strain_hessian=fmt(stiff),
        one_pair_bulk_stiffness=str(s.simplify(d+o)),one_pair_differential_stiffness=str(s.simplify(d-o)),
        finite_difference_checks=checks,half_filled_weighted_fermion_sign_cases=len(f),
        half_filled_minimum_projective_advantage=min(f))

def neutral_tunneling():
    M=RecordMesh();M.barycentric();H={e:M.loop(e) for e in M.stars};orig=dict(M.link)
    defect=lambda v:v!=id5
    fa=defaultdict(list)
    for f in sorted(M.faces):
        for e in combinations(f,2):fa[e].append(f)
    def delta(f):
        es=list(combinations(f,2));M.flipbit(f)
        d=sum(defect(M.loop(e))-defect(H[e]) for e in es);M.flipbit(f);return d
    ds={f:delta(f) for f in sorted(M.faces)}
    assert Counter(ds.values())=={1:1512,2:1512,3:3024}
    pairs=[]
    for e in sorted(fa):
        for f,g in combinations(fa[e],2):
            if ds[f]!=1 or ds[g]!=1 or H[e]!=id5:continue
            M.flipbit(f);M.flipbit(g)
            if M.loop(e)==id5:pairs.append((f,g))
            M.flipbit(g);M.flipbit(f)
    assert len(pairs)==756
    # First-order links out of the neutral states: only faces incident to changed edges can change gaps.
    counts=Counter();perstate=Counter();cases=[]
    for f,g in pairs:
        M.flipbit(f);M.flipbit(g)
        E=set(combinations(f,2))|set(combinations(g,2));old={e:H[e] for e in E}
        for e in E:H[e]=M.loop(e)
        assert sum(map(defect,old.values()))==sum(defect(H[e]) for e in E)
        near=sorted({h for e in E for h in fa[e]})
        dd=Counter(delta(h) for h in near)
        assert min(dd)>=0
        perstate[dd[0]]+=1;counts.update(dd)
        if dd[0] and len(cases)<5:cases.append(dict(pair=[f,g],neutral_single_count=dd[0]))
        H.update(old);M.flipbit(g);M.flipbit(f)
    assert M.link==orig
    # Use perturbation at E0 on actual two-face neutral subspaces. For each neutral pair,
    # two equal-denominator intermediate paths through one-face states (E0+J).
    # Exact 4-state corridor verifies resolvent off-diagonal and diagonal as g→0.
    f,g=pairs[0];states=[0,1,2,3]
    H0=np.diag([0.,1.,1.,0.])
    V=np.array([[0,-1,-1,0],[-1,0,0,-1],[-1,0,0,-1],[0,-1,-1,0]],float)
    H2=np.array([[0,0],[0,0]],float)
    P=[0,3];Q=[1,2]
    H2=V[np.ix_(P,Q)]@np.linalg.inv(-H0[np.ix_(Q,Q)])@V[np.ix_(Q,P)]
    assert np.allclose(H2,-2*np.ones((2,2)))
    tests=[]
    for h in [.001,.01,.05,.1]:
        Hh=H0+h*V;E=np.linalg.eigvalsh(Hh)
        assert abs(E[0]-(1-np.sqrt(1+16*h*h))/2)<1e-13 and abs(E[1])<1e-13
        tests.append(dict(h_over_J=h,splitting=float(E[1]-E[0]),scaled_splitting=float((E[1]-E[0])/(4*h*h))))
    return dict(single_gap_histogram=dict(sorted(Counter(ds.values()).items())),neutral_pairs=len(pairs),
        exactly_calculated_initial_second_order_diagonal=-sum(1/d for d in ds.values()),
        each_neutral_pair_effective_amplitude=-2,initial_offdiagonal_squared_norm=4*len(pairs),
        initial_offdiagonal_norm=2*np.sqrt(len(pairs)),neutral_pairs_with_neutral_single=dict(sorted(perstate.items())),
        changed_neighborhood_gap_histogram=dict(sorted(counts.items())),potential_first_order_examples=cases,
        representative_pair=[f,g],corridor_splitting_tests=tests)
def shared_face_barrier():
    from functools import lru_cache
    from random import Random
    F6=[('v',0),('e',2),('v',1),('e',0),('v',2),('e',1)]
    def word(m):
     p=id5
     for i in range(6):
      if not(m>>i&1):p=mul(trp((1 if i%2==0 else 0,4)),p)
     return p!=id5
    W=[int(word(m)) for m in range(64)]
    L={}
    for r in range(8):
     ps=[]
     for typ,i in F6:
      ps.append((3-(r.bit_count()-(r>>i&1)))%2 if typ=='v' else r>>i&1)
     L[r]=np.array([sum((1-2*ps[i]) for i in range(6) if m>>i&1)+W[m] for m in range(64)],int)
    bc=np.array([m.bit_count() for m in range(64)])
    @lru_cache(None)
    def path(a,b):
     energy=np.array([int(L[a][m&63]+L[b][m>>6]+bc[(m&63)^(m>>6)]) for m in range(4096)])
     dp=np.zeros(4096,int);prev=np.zeros(4096,int)
     for m in range(1,4096):
      q=m;best=1000;k=0
      while q:
       z=q&-q;q-=z
       if dp[m^z]<best:best=dp[m^z];k=z
      dp[m]=max(best,energy[m]);prev[m]=k
     m=4095;order=[]
     while m:
      z=int(prev[m]);order.append(z.bit_length()-1);m^=z
     order.reverse();return int(dp[-1]),int(energy[-1]),order
    old=Mesh();T=sorted(old.cells);F=sorted(old.faces);I={f:i for i,f in enumerate(F)}
    neigh=[tuple(sorted(old.faces[f])) for f in F]
    ctx=[]
    for f,ts in zip(F,neigh):
     ss=[]
     for t in ts:
      # other old faces omit respective shared vertex
      ss.append(tuple(I[tuple(i for i in t if i!=v)] for v in f))
     ctx.append(ss)
    costs=[4,4,6,6,0];table=[]
    for a,b in product(range(8),repeat=2):
        pk,de,_=path(a,b)
        assert de==costs[a.bit_count()+1]-costs[a.bit_count()]+costs[b.bit_count()+1]-costs[b.bit_count()]
        table.append([a,b,pk,de])
    best=1000;bs=None
    for seed in range(2):
        rng=Random(seed);S=set();E=0;peak=0;order=[]
        while len(S)<252:
            opts=[]
            for i in range(252):
                if i in S:continue
                a,b=[sum(1<<j for j,v in enumerate(side) if v in S) for side in ctx[i]]
                pk,de,_=path(a,b)
                opts.append((max(peak,E+pk),E+de,pk,de,i))
            key=min(tuple(x[:2]) for x in opts)
            t=rng.choice([x for x in opts if tuple(x[:2])==key])
            peak=t[0];E=t[1];i=t[-1];S.add(i);order.append(i)
        assert E==-504
        if peak<best:best=peak;bs=order
    assert best==3
    # Execute all face moves in actual frame connection.
    ti={t:21+i for i,t in enumerate(T)};ei={e:399+i for i,e in enumerate(sorted(old.deg))}
    M=RecordMesh();M.barycentric();H={e:M.loop(e)!=id5 for e in M.stars};en=sum(H.values());init=en
    assert init==504;S=set();trace=[0];macro=[0]
    for i in bs:
        f=F[i];ts=neigh[i]
        a,b=[sum(1<<j for j,v in enumerate(side) if v in S) for side in ctx[i]]
        pk,de,order=path(a,b)
        links=[]
        for t in ts:
            tc=ti[t];fc=147+i
            for typ,j in F6:
                q=f[j] if typ=='v' else ei[tuple(v for v in f if v!=f[j])]
                links.append(tuple(sorted((tc,fc,q))))
        base=en;peak=0
        for j in order:
            z=links[j];M.flipbit(z)
            for e in combinations(z,2):
                new=M.loop(e)!=id5;en+=int(new)-int(H[e]);H[e]=new
            trace.append(en-init);peak=max(peak,en-base)
        assert en-base==de and peak==pk
        S.add(i);macro.append(en-init)
    assert en==0 and max(trace)==3 and len(trace)==3025 and sum(M.loop(e)!=id5 for e in M.stars)==0
    c={v:(0 if v<21 else 3 if v<147 else 2 if v<399 else 1) for v in range(M.vertices)}
    for f in M.faces:
        t,u=sorted(M.faces[f]);assert M.link[f]==mul(inv(M.chart(u,c)),M.chart(t,c))
    return dict(context_DP_cases=64,context_DP_subsets_each=4096,tet_cost_by_selected_faces=costs,
      initial_shared_face_barrier=path(0,0)[0],context_table=table,
      complete_shared_face_barrier_lower=3,complete_shared_face_barrier_upper=best,
      global_old_face_order=bs,global_macro_trace=macro,global_elementary_trace=trace,
      total_physical_face_corrections=len(trace)-1,canonical_links_reconstructed=len(M.faces),final_energy=en)

if __name__=='__main__':
    out=dict(charge_selection=charge_selection(),metric_response=stress(),neutral_tunneling=neutral_tunneling(),shared_face_barrier=shared_face_barrier())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2,default=lambda x:x.item())+'\n')
