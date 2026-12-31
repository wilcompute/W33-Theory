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
def lift_selection():
    es=[(0,1),(1,2),(2,3),(3,4)]
    B=[choices(e) for e in es]
    C={}; eig={};pairs=list(combinations(range(4),2))
    for i,j in pairs:
        m=3 if j==i+1 else 2
        for a,b in product(range(8),repeat=2):
            z=(B[i][a]*B[j][b])**m
            C[i,j,a,b]=z==I8
            ev=np.linalg.eigvals(np.array(z).astype(float))
            assert max(abs(abs(ev)-1))<1e-10
            eig[i,j,a,b]=np.angle(ev)
    exact=[];chars=Counter(); selected=[]
    for v in product(range(8),repeat=4):
        if all(C[i,j,v[i],v[j]] for i,j in pairs):exact.append(v)
    assert len(exact)==9
    for v in exact:
        G=[B[i][v[i]] for i in range(4)];U={id5:I8};q=deque([id5])
        while q:
            p=q.popleft()
            for e,g in zip(es,G):
                r=mul(p,trp(e));M=U[p]*g
                if r in U:assert U[r]==M
                else:U[r]=M;q.append(r)
        assert len(U)==120
        sig=tuple(int(s.trace(U[p])) for p in sorted(U))
        chars[sig]+=1
        comm=int(sum(s.trace(g)**2 for g in U.values())/120)
        assert comm==4
        selected.append(dict(generator_options=v,commutant_rank=comm,standard_twice=all(s.trace(a)==2*(sum(i==p[i] for i in range(5))-1) for p,a in U.items())))
    results=[]
    for beta in [.05,.25,1.,2.,4.]:
        costs={}
        for (i,j,a,b),phi in eig.items():
            L=6 if j==i+1 else 4
            phi0=np.zeros(8);k=np.arange(L)
            def heat(p):
                return np.exp(2*beta*np.cos((2*np.pi*k[None,:]+p[:,None])/L)).sum()
            costs[i,j,a,b]=math.log(heat(phi0)/heat(phi))/beta
        cc=[(sum(costs[i,j,v[i],v[j]] for i,j in pairs),v) for v in product(range(8),repeat=4)]
        # Identity exact independent of tiny numerical free energy cancellation.
        nearest=min((f,v) for f,v in cc if v not in exact)
        assert nearest[0]>0
        assert all(abs(f)<1e-10 for f,v in cc if v in exact)
        results.append(dict(beta_h=beta,minimum_positive_free_energy_over_h=nearest[0],nearest_generator_options=nearest[1]))
    # Direct four-site hopping matrix with a single phased Wilson link.
    for phi in [0,np.pi]:
        H=np.zeros((4,4),complex)
        for i in range(4):
            j=(i+1)%4;v=-np.exp(1j*phi*(i==3));H[j,i]=v;H[i,j]=v.conjugate()
        assert np.max(abs(np.sort(np.linalg.eigvalsh(H))-np.sort(-2*np.cos((2*np.pi*np.arange(4)+phi)/4))))<1e-12
    direct=0
    for v in [exact[0],(0,0,0,5),(0,0,4,2),(7,7,7,7)]:
        for i,j in pairs:
            L=6 if j==i+1 else 4
            H=np.zeros((8*L,8*L),complex)
            for a in range(L):
                b=(a+1)%L;U=np.array(B[i][v[i]] if a%2==0 else B[j][v[j]],dtype=float)
                H[8*b:8*b+8,8*a:8*a+8]=-U
                H[8*a:8*a+8,8*b:8*b+8]=-U.T
            phi=eig[i,j,v[i],v[j]]
            expect=-2*np.cos((2*np.pi*np.arange(L)[None,:]+phi[:,None])/L).ravel()
            assert np.max(abs(np.linalg.eigvalsh(H)-np.sort(expect)))<1e-10
            direct+=1
    fermion=[]
    for d in [0.,.25,1.,4.]:
        e0=-math.sqrt(d*d+4)-d;epi=-2*math.sqrt(d*d+2)
        assert epi<e0
        fermion.append(dict(mass_over_h=d,ordinary_filled_energy=e0,projective_filled_energy=epi,projective_advantage=e0-epi))
    return dict(assignments=4096,precomputed_relator_spectra=len(eig),ordinary_selected=len(exact),selected=selected,
        distinct_selected_characters=len(chars),direct_clock_matrix_spectra=direct,thermal_selection=results,filled_fermion_square=fermion)

def rank(v):return 0 if v<21 else 3 if v<147 else 2 if v<399 else 1
def macro_mesh():
    old=Mesh();T=sorted(old.cells);tid={t:21+i for i,t in enumerate(T)};N={v:set() for v in tid.values()}
    for f,ts in old.faces.items():
        a,b=map(tid.get,ts);N[a].add(b);N[b].add(a)
    M=RecordMesh();geo=M.barycentric();c={v:rank(v) for v in range(M.vertices)}
    blocks=defaultdict(list);active=set();defects={e for e in M.stars if M.loop(e)!=id5}
    assert len(defects)==504 and all(tuple(sorted(map(rank,e)))==(0,3) for e in defects)
    for f in sorted(M.faces):
        T1,T2=sorted(M.faces[f]);p=mul(inv(M.chart(T2,c)),M.chart(T1,c))
        need=p!=M.link[f];pattern=tuple(sorted(map(rank,f)))
        assert need==(pattern in ((0,2,3),(1,2,3)))
        if need:
            blocks[next(v for v in f if rank(v)==3)].append(f);active.add(f)
    assert len(blocks)==126 and all(len(fs)==24 for fs in blocks.values())
    # Exact local case table: any block configuration affects at most two old tetrahedra per edge.
    edge_table=Counter()
    for e,Ts in M.stars.items():
        H=set(next(v for v in t if rank(v)==3) for t in Ts)
        pattern=tuple(sorted(map(rank,e)))
        if pattern==(0,1):
            assert all(not any(f in active for f in combinations(t,3) if set(e)<=set(f)) for t in Ts)
            assert M.loop(e)==id5;edge_table[pattern,"unchanged"]=edge_table[pattern,"unchanged"]+1
            continue
        af=sorted({f for t in Ts for f in combinations(t,3) if set(e)<=set(f) and f in active})
        B=sorted({next(v for v in f if rank(v)==3) for f in af})
        for bits in product(range(2),repeat=len(B)):
            S={v for v,b in zip(B,bits) if b}
            fs=[f for f in af if next(v for v in f if rank(v)==3) in S]
            for f in fs:M.flipbit(f)
            real=M.loop(e)!=id5
            if pattern==(0,3):
                expect=(next(v for v in e if rank(v)==3) not in S)
            elif pattern in [(0,2),(1,2)]:
                assert len(B)==2;expect=bool(sum(bits)%2)
            else:expect=False
            assert real==expect
            for f in reversed(fs):M.flipbit(f)
            edge_table[pattern,str(bits)]+=1
    return M,N,blocks,geo,dict((str(k),v) for k,v in sorted(edge_table.items(),key=str))

# One old tetrahedron: each correction belongs to one old face and toggles one of its 3 vertex/3 edge incidence edges.
# Within face cycle alternating (vertex, edge), with each link transposition on missing color 1 or 0.
def local_bits():
    old=tuple(range(4));F=list(combinations(old,3))
    pairs=[]
    for f in F:
        a,b,c=f
        pairs.extend([(f,'v',a),(f,'e',(a,b)),(f,'v',b),(f,'e',(b,c)),(f,'v',c),(f,'e',(a,c))])
    return F,pairs

def local_energy(mask,kset):
    F,X=local_bits();N=[i for i in range(24) if mask>>i&1]
    edge_v=Counter();edge_e=Counter();boundary=0
    for i in N:
        f,typ,q=X[i];boundary+= -1 if F.index(f) in kset else 1
        (edge_v if typ=='v' else edge_e)[q]+=1
    internal=sum((3-edge_v[v])%2 for v in range(4))+sum(edge_e[e]%2 for e in combinations(range(4),2))
    # Incomplete face center--tet center edge sees the ordered surviving transpositions.
    for j in range(4):
        p=id5
        for a in range(6):
            i=6*j+a
            if not(mask>>i&1):p=mul(trp((1 if a%2==0 else 0,4)),p)
        internal+=p!=id5
    return boundary+internal-4

def grouped_opt(k):
    kset=set(range(k));best=10**9;word=None
    for order in permutations(range(4)):
        mask=0;mx=0;path=[]
        for j in order:
            # Optimal ordering of six bits of this face, with other faces fully updated or untouched.
            D={0:(0,[])};D[0]=(local_energy(mask,kset),[])
            for sub in range(1,64):
                m=mask|(sub<<(6*j));here=local_energy(m,kset)
                cand=[]
                for a in range(6):
                    if sub>>a&1:
                        peak,w=D[sub^(1<<a)];cand.append((max(peak,here),w+[6*j+a]))
                D[sub]=min(cand,key=lambda u:(u[0],u[1]))
            peak,w=D[63];mx=max(mx,peak);path+=w;mask|=63<<(6*j)
        if mx<best:best=mx;word=path
    final=20-12*k
    # Exact lower bound from initial and the penultimate state (two internal defects,
    # last boundary contribution at most +1).
    lower=max(0,final+1)
    assert best==lower
    trace=[0];mask=0
    for i in word:mask|=1<<i;trace.append(local_energy(mask,kset))
    assert max(trace)==best and trace[-1]==final
    return dict(corrected_neighbors=k,end_change=final,minimum_peak=best,word=word,energy_trace=trace)

def local_actual(M,N,blocks,k,sched):
    v=min(N)
    # Match abstract tet's 4 vertices to actual old tetra. Old adjacency indexed from same sorted list.
    old=Mesh();T=sorted(old.cells);t=T[v-21];fs=list(combinations(t,3))
    actual_neigh=[21+T.index(next(iter(old.faces[f]-{t}))) for f in fs]
    corrected=set(actual_neigh[:k])
    orig=dict(M.link)
    for u in corrected:
        for f in blocks[u]:M.flipbit(f)
    oldenergy=sum(M.loop(e)!=id5 for e in M.stars)
    # Parent simplex face and edge barycentric vertex index as sorted original sets.
    oldfaces=sorted(old.faces);oldedges=sorted(old.deg)
    faceidx={f:147+i for i,f in enumerate(oldfaces)};edgeidx={e:399+i for i,e in enumerate(oldedges)}
    F,pairs=local_bits()
    actual=[]
    for f,typ,q in pairs:
        f0=tuple(t[i] for i in f);z=faceidx[f0]
        q0=t[q] if typ=='v' else edgeidx[tuple(t[i] for i in q)]
        actual.append(tuple(sorted((q0,z,v))))
    assert set(actual)==set(blocks[v])
    E={e for f in actual for e in combinations(f,2)};before=sum(M.loop(e)!=id5 for e in E)
    trace=[0]
    for i in sched['word']:
        M.flipbit(actual[i]);trace.append(sum(M.loop(e)!=id5 for e in E)-before)
    assert trace==sched['energy_trace'],(trace,sched)
    M.link=orig
    return dict(original_tet=t,initial_global_energy=oldenergy,actual_trace=trace)
def global_barrier(N):
    import random
    n=len(N);nn=[set(j-21 for j in N[i+21]) for i in range(n)]
    A=[sum(1<<j for j in L) for L in nn]
    # Complete connected induced-subset census through 8 nodes.
    cur={1<<i:(0,A[i]) for i in range(n)}
    counts=[];maxes=[]
    for k in range(1,9):
        counts.append(len(cur));maxes.append(max(e for e,b in cur.values()))
        if k==8:break
        new={}
        for mask,(e,b) in cur.items():
            q=b&~mask
            while q:
                z=q&-q;q-=z;i=z.bit_length()-1;m=mask|z
                if m not in new:new[m]=(e+(A[i]&mask).bit_count(),b|A[i])
        cur=new
    # Component partition bound valid for every (including disconnected) subset.
    bound=[0]
    for k in range(1,9):
        bound.append(max(maxes[i-1]+bound[k-i] for i in range(1,k+1)))
    energy_min=[20*k-12*bound[k] for k in range(1,9)]
    lower=max(energy_min)
    # Best deterministic greedy candidate among many orders (includes both tie policies).
    best=10**9;bo=None;seq=None
    for seed in range(800):
        rng=random.Random(seed);left=set(range(n));cnt=[0]*n;order=[];trace=[0]
        while left:
            k=max(cnt[i] for i in left);opt=[i for i in left if cnt[i]==k]
            if seed%2:
                v=max(sum(cnt[j]==1 for j in nn[i]&left) for i in opt)
                opt=[i for i in opt if sum(cnt[j]==1 for j in nn[i]&left)==v]
            i=rng.choice(sorted(opt));left.remove(i);order.append(i);trace.append(trace[-1]+20-12*k)
            for j in nn[i]:cnt[j]+=1
        assert trace[-1]==-504
        if max(trace)<best:best=max(trace);bo=order;seq=trace
    return dict(connected_subset_counts=counts,largest_internal_edges_connected=maxes,
      all_subset_edge_upper_bounds=bound[1:],energy_lower_by_size=energy_min,
      macro_barrier_lower=lower,macro_barrier_upper=best,
      elementary_sequential_block_barrier_lower=lower+1,elementary_sequential_block_barrier_upper=best+1,
      best_order=[i+21 for i in bo],best_energy=seq,trials=800)

def replay_global(M,N,blocks,loc,g):
    old=Mesh();T=sorted(old.cells);idx={t:21+i for i,t in enumerate(T)}
    faceidx={f:147+i for i,f in enumerate(sorted(old.faces))}
    edgeidx={e:399+i for i,e in enumerate(sorted(old.deg))}
    _,pairs=local_bits();S=set();H={e:M.loop(e)!=id5 for e in M.stars};initial=sum(H.values())
    trace=[0];mac=[0];en=initial
    for v in g['best_order']:
        t=T[v-21];oldface=list(combinations(t,3))
        # Reorder the four vertex slots so the first k abstract faces have corrected neighbors.
        omit_good=[];omit_bad=[]
        for f in oldface:
            u=idx[next(iter(old.faces[f]-{t}))]
            omitted=next(i for i in t if i not in f)
            (omit_good if u in S else omit_bad).append(omitted)
        k=len(omit_good);tp=tuple(reversed(omit_good+omit_bad));assert len(tp)==4
        aa=[]
        for f,typ,q in pairs:
            z=faceidx[tuple(sorted(tp[i] for i in f))]
            y=tp[q] if typ=='v' else edgeidx[tuple(sorted(tp[i] for i in q))]
            aa.append(tuple(sorted((y,z,v))))
        assert set(aa)==set(blocks[v])
        before=en
        for i,d in zip(loc[k]['word'],loc[k]['energy_trace'][1:]):
            f=aa[i];M.flipbit(f)
            for e in combinations(f,2):
                new=M.loop(e)!=id5;en+=int(new)-int(H[e]);H[e]=new
            assert en-before==d
            trace.append(en-initial)
        S.add(v);mac.append(en-initial)
    assert en==0 and max(trace)==g['elementary_sequential_block_barrier_upper'] and mac==g['best_energy']
    return dict(physical_face_updates=len(trace)-1,actual_peak_over_initial=max(trace),
        final_flux_energy=en,verified_macro_energies=mac,elementary_energy_trace=trace)

if __name__=='__main__':
    lift=lift_selection();M,N,blocks,geo,cases=macro_mesh()
    loc=[]
    for k in range(5):
        sc=grouped_opt(k);sc['actual']=local_actual(M,N,blocks,k,sc);loc.append(sc)
    g=global_barrier(N);replay=replay_global(M,N,blocks,loc,g)
    out=dict(lift_selection=lift,geometry=geo,
      exact_block_energy="E/J=504-4*|S|+6*|boundary S|",edge_cases=cases,
      local_macro_paths=loc,global_barrier=g,actual_global_replay=replay)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
