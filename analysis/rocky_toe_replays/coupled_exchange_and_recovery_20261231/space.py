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
def rep():
    es=[(0,1),(1,2),(2,3),(3,4)]
    A=[choices(e) for e in E5]
    B=[A[E5.index(e)] for e in es];C={}
    for i,j in combinations(range(4),2):
        d={}
        for a,b in product(range(8),repeat=2):
            z=(B[i][a]*B[j][b])**(3 if j==i+1 else 2)
            if z==I8:d[a,b]=1
            elif z==-I8:d[a,b]=-1
        C[i,j]=d
    sol=[]
    for v in product(range(8),repeat=4):
        if all((v[i],v[j]) in C[i,j] for i,j in C):
            sol.append((v,[C[i,j][v[i],v[j]] for i,j in C]))
    v=(1,1,1,2);assert (v,[1]*6) in sol
    G=[B[i][k] for i,k in enumerate(v)]
    U={id5:I8};Q=deque([id5])
    while Q:
        p=Q.popleft()
        for q,g in zip(map(trp,es),G):
            r=mul(p,q);M=U[p]*g
            if r in U:assert U[r]==M
            else:U[r]=M;Q.append(r)
    assert len(U)==120
    for e in E5:
        u=U[trp(e)]
        assert u in A[E5.index(e)] or -u in A[E5.index(e)]
    checks=0
    for p,u in U.items():
        for e,a in P.items():
            b=P[tuple(sorted(p[i] for i in e))]
            assert u*a*u.T in (b,-b);checks+=1
    # Exact Pauli-twirl commutant: rational Hermitian basis; choose involutions.
    twirls={}
    for w,p in paulis.items():
        z=sum((u*p*u.T for u in U.values()),s.zeros(8))/120
        if z!=s.zeros(8):twirls[w]=z
    comm=s.Matrix.hstack(*[a.reshape(64,1) for a in twirls.values()]);assert comm.rank()==4
    # Find normalized traceless symmetric involutions and an anticommuting partner.
    candidates=[]
    for w,a in twirls.items():
        if w=='III':continue
        c=s.trace(a*a)/8
        assert a*a==c*I8
        if c:candidates.append((w,a/s.sqrt(c)))
    pair=None
    for (w,a),(v,b) in combinations(candidates,2):
        if a*b+b*a==s.zeros(8):pair=(w,v,a,b);break
    if pair is None:
        a=candidates[0][1]
        for w,b in candidates[1:]:
            c=s.trace(a*b)/8;bb=b-c*a
            q=s.trace(bb*bb)/8
            if q:pair=(candidates[0][0],w,a,bb/s.sqrt(q));break
    assert pair is not None
    w,v,Lx,Lz=pair;Ly=s.I*Lx*Lz
    assert Lx*Lx==Lz*Lz==Ly*Ly==I8
    assert Lx*Lz==-Lz*Lx
    for L in (Lx,Ly,Lz):
        for u in U.values():assert u*L==L*u
    def expansions(M):return {w:str(s.simplify(s.trace(p*M)/8)) for w,p in paulis.items() if s.trace(p*M)!=0}
    char={}
    for p,a in U.items():
        t=int(s.trace(a));assert t==2*(sum(i==p[i] for i in range(5))-1);char[str(cyctype(p))]=t
    groupkind=Counter("ordinary" if all(t==1 for t in signs) else "projective" for v,signs in sol)
    scalar_comm=Counter(tuple(signs[i] for i,(a,b) in enumerate(C) if b>a+1) for _,signs in sol)
    subgroups={}
    for fixed in range(4):
        H=[a for p,a in U.items() if all(p[i]==i for i in range(fixed))]
        T=sum(H,s.zeros(8))/len(H);assert T*T==T
        subgroups[fixed]=dict(order=len(H),fixed_rank=T.rank())
    # Projective alternative with anticommuting disjoint transpositions.
    SG=[B[i][k] for i,k in enumerate((0,0,0,5))]
    assert all(g*g==I8 for g in SG)
    for i,j in combinations(range(4),2):
        assert (SG[i]*SG[j])**(3 if j==i+1 else 2)==(I8 if j==i+1 else -I8)
    spin={tuple(I8):I8};queue=deque([I8])
    while queue:
        g=queue.popleft()
        for h in SG:
            q=g*h;k=tuple(q)
            if k not in spin:spin[k]=q;queue.append(q)
    assert len(spin)==240 and tuple(-I8) in spin
    spincomm=sum(s.trace(g)*s.conjugate(s.trace(g)) for g in spin.values())/len(spin)
    assert spincomm==2
    # Twirl verifies projective center algebra has two rank-four eigenspaces.
    ss=None;seed=None
    for w,a in paulis.items():
        if w=='III':continue
        if all(g*a==a*g for g in SG):
            ss=a;seed=w;break
    if ss is None:
        for w,a in paulis.items():
            if w=='III':continue
            z=sum((g*a*g.T for g in spin.values()),s.zeros(8))/len(spin)
            if z!=s.zeros(8):
                ss=z/s.sqrt(s.trace(z*z)/8);seed=w;break
    assert ss*ss==I8 and s.trace(ss)==0
    assert all(g*ss==ss*g for g in SG)
    spinout=dict(chosen_generator_options=[0,0,0,5],order=len(spin),commutant_rank=int(spincomm),
                 twirl_seed=seed,central_involution=expansions(ss),eigenspace_ranks=[4,4])
    return U,dict(face_swap_options=80,projective_solutions=len(sol),strict_positive_solutions=groupkind['ordinary'],
        disjoint_commutation_sign_counts={str(k):n for k,n in scalar_comm.items()},
        chosen_generator_options=[1,1,1,2],group_order=len(U),pauli_conjugation_checks=checks,
        character=char,commutant_rank=comm.rank(),logical_twirl_seed=[w,v],
        logical_X=expansions(Lx),logical_Y=expansions(Ly),logical_Z=expansions(Lz),
        fixed_subgroups=subgroups,twirl_nonzero=len(twirls),projective_double_cover=spinout)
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
    def syndrome(self):
        from heapq import heappush,heappop
        original=dict(self.link);H={e:self.loop(e) for e in self.stars}
        def parity(p):return sum(n-1 for n in cyctype(p))%2
        incidence=Counter(v for e,p in H.items() if parity(p) for v in e)
        assert all(n%2==0 for n in incidence.values())
        neg=sum(parity(p) for p in H.values());initial=sum(p!=id5 for p in H.values())
        face_adj=defaultdict(list)
        for f in sorted(self.faces):
            for e in combinations(f,2):face_adj[e].append(f)
        def changes(f):
            E=list(combinations(f,2));self.flipbit(f)
            old=sum(H[e]!=id5 for e in E);new=[self.loop(e) for e in E]
            self.flipbit(f)
            assert all(parity(H[e])!=parity(q) for e,q in zip(E,new))
            return sum(q!=id5 for q in new)-old
        delta={};heap=[];dist=Counter()
        for f in sorted(self.faces):
            d=changes(f);delta[f]=d;dist[d]+=1
            if d<0:heappush(heap,(d,f))
        # Two distinct triangles share at most one edge. Since each one-face energy
        # increase is >=1, two flips cannot descend: their shared-edge correction
        # is >=-2 (identity initially) or >=-1 (nontrivial initially).
        neutral=[];pair_hist=Counter()
        for e in sorted(face_adj):
            for f,g in combinations(face_adj[e],2):
                if delta[f]!=1 or delta[g]!=1 or H[e]!=id5:continue
                self.flipbit(f);self.flipbit(g);q=self.loop(e)
                if q==id5:neutral.append((f,g))
                self.flipbit(g);self.flipbit(f)
                pair_hist[int(q!=id5)]+=1
        # A neutral pair is a two-step virtual correction climbing then returning
        # to equal energy. Search a third local move which makes it downhill.
        triplet=None;triplet_checks=0
        for f,g in neutral:
            self.flipbit(f);self.flipbit(g)
            E=set(combinations(f,2))|set(combinations(g,2))
            oldH={e:H[e] for e in E}
            for e in E:H[e]=self.loop(e)
            assert sum(H[e]!=id5 for e in E)==sum(q!=id5 for q in oldH.values())
            for h in sorted({h for e in E for h in face_adj[e]}-{f,g}):
                d=changes(h);triplet_checks+=1
                if d<0:
                    triplet=dict(faces=[f,g,h],sequential_delta=[1,-1,d],total=d);break
            H.update(oldH);self.flipbit(g);self.flipbit(f)
            if triplet is not None:break
        steps=[]
        while heap:
            d,f=heappop(heap)
            if delta[f]!=d or d>=0:continue
            self.flipbit(f)
            E=list(combinations(f,2))
            for e in E:H[e]=self.loop(e)
            steps.append((f,d))
            for g in sorted({g for e in E for g in face_adj[e]}):
                delta[g]=changes(g)
                if delta[g]<0:heappush(heap,(delta[g],g))
        assert min(delta.values())>=0
        final=sum(p!=id5 for p in H.values());assert final==initial+sum(d for f,d in steps)
        assert {e:self.loop(e) for e in H}==H
        residual=self.stats();self.link=original
        return dict(odd_edge_fluxes=neg,vertices_with_odd_flux_incidence=len(incidence),all_vertex_sign_Bianchi_checks=self.vertices,
          initial_energy=initial,all_single_face_energy_changes=dict(sorted(dist.items())),greedy_steps=steps,
          greedy_final_energy=final,greedy_residual=residual,any_single_descent_after_greedy=False,
          local_changes_lower_bound=math.ceil(initial/3),potentially_neutral_pair_checks=sum(pair_hist.values()),neutral_pairs=len(neutral),strictly_downhill_pairs=0,neutral_pair_then_single_checks=triplet_checks,downhill_triplet=triplet)
    def stats(self):
        group=self.group()
        return dict(faces=len(self.faces),edges=len(self.stars),group_order=len(group),edge_holonomy_types=self.local(),
                    ordinary_character_fixed_dimension=sum(2*(sum(i==p[i] for i in range(5))-1) for p in group)//len(group))
    def recolor(self):
        # Extract rank colors directly from final simplex dimensions stored in labels below.
        # Rebuild from known original seed insertion index ranges.
        def color(v):return 0 if v<21 else 3 if v<147 else 2 if v<399 else 1
        c={v:color(v) for v in range(self.vertices)}
        assert all(len({c[i] for i in T})==4 for T in self.cells)
        n=0
        for f in sorted(self.faces):
            T,U=sorted(self.faces[f]);p=mul(inv(self.chart(U,c)),self.chart(T,c))
            correction=mul(p,inv(self.link[f]))
            if correction!=id5:
                e=tuple(sorted(set(id5)-{U.index(v) for v in f}));assert correction==trp(e);n+=1
                self.link[f]=p
        return n
if __name__=='__main__':
    U,r=rep()
    M=RecordMesh();before=M.stats();geo=M.barycentric();after=M.stats();forces=M.syndrome()
    n=M.recolor();flat=M.stats();assert len(M.record_masks)==2142 and sum(a.bit_count() for a in M.record_masks)==756;assert flat['group_order']==1 and sum(flat['edge_holonomy_types'].values())==flat['edge_holonomy_types']['(1, 1, 1, 1, 1)']
    out={"recoupling":r,"geometry":geo,"gauge_before":before,"gauge_after":after,"record_update_counts":dict(M.rec),"retained_internal_correction_masks":M.record_masks,"supplied_flux_energy":forces,
      "global_rank_recoloring_changed_face_bits":n,"gauge_after_recoloring":flat}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
