#!/usr/bin/env python3
"""Gauge-local four-port frame cover, matter energies, global orientation."""
import itertools as it, json, math
from collections import Counter, deque
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
P=list(it.permutations(range(4))); IDX={p:i for i,p in enumerate(P)}
I=(0,1,2,3); SW=(0,2,1,3)
def mul(g,f):return tuple(g[a] for a in f)
def inv(g):return tuple(g.index(a) for a in range(4))
def parity(g):return (-1)**sum(g[i]>g[j] for i in range(4) for j in range(i+1,4))
MUL=np.array([[IDX[mul(g,f)] for f in P] for g in P]); FP=np.array(P)

def quotient(n,m,twist):
    V=list(it.product(range(2),range(n),range(n),range(m))); vid={v:i for i,v in enumerate(V)}
    N=len(V); nb=np.zeros((N,4),int); G=np.zeros((N,4),int)
    for u,(s,x,y,z) in enumerate(V):
        for a in range(4):
            sign=1-2*s; w=[1-s,x+(a==1)*sign,y+(a==2)*sign,z+(a==3)*sign]
            w[1]%=n;w[2]%=n; flip=not 0<=w[3]<m
            w[3]%=m
            g=SW if flip and twist else I
            if g==SW: w[1],w[2]=w[2],w[1]
            nb[u,a]=vid[tuple(w)];G[u,a]=IDX[g]
    valid(nb,G)
    return V,nb,G

def valid(nb,G):
    for u in range(len(nb)):
      assert len(set(nb[u]))==4
      for a in range(4):
        v=nb[u,a];g=P[G[u,a]];b=g[a]
        assert nb[v,b]==u and P[G[v,b]]==inv(g)

def lift(nb,G):
    N=len(nb); f=np.tile(np.arange(24),N); u=np.repeat(np.arange(N),24)
    T=[]
    for i in range(4):
        a=FP[f,i]
        T.append(24*nb[u,a]+MUL[G[u,a],f])
    T=np.array(T)
    assert all(np.array_equal(t[t],np.arange(24*N)) for t in T)
    return T

def components(T):
    seen=set(); C=[]
    for r in range(len(T[0])):
      if r in seen:continue
      Q=[r]; seen.add(r)
      for x in Q:
        for y in T[:,x]:
          if y not in seen:seen.add(y);Q.append(int(y))
      C.append(Q)
    return C

def route(T,A):
    R=A.copy()
    for i in (0,1,2,0,1,2):R=T[i,R]
    return R

def cycles(R,A):
    idx={a:i for i,a in enumerate(A)}
    z=np.array([idx[b] for b in R]);seen=np.zeros(len(R),bool);out=[]
    for i in range(len(R)):
      if seen[i]:continue
      j=i;k=0
      while not seen[j]:seen[j]=True;k+=1;j=z[j]
      out.append(k)
    return out

def face(m,h,D=1):
    return -float(np.sqrt(D*D+2*h*h+2*h*h*np.cos(2*np.pi*np.arange(3*m)/(3*m))).sum())
def energy(c,h):return sum(face(m,h) for m in c)

def gauge(nb,G,q):
    N=len(nb); nn=np.zeros_like(nb);gg=np.zeros_like(G)
    for u in range(N):
      for a in range(4):
        v=nb[u,a]; b=q[u][a]; nn[u,b]=v;gg[u,b]=IDX[mul(q[v],mul(P[G[u,a]],inv(q[u])))]
    valid(nn,gg)
    return nn,gg

def cov_lap(nb,G,kind):
    if kind=='scalar': blocks=[np.ones((1,1)) for p in P]
    elif kind=='sign':blocks=[np.array([[parity(p)]],float) for p in P]
    else:
      Q=np.array([[1,1,1],[-1,-1,1],[1,-1,-1],[-1,1,-1]],float)/2
      blocks=[]
      for p in P:
        mat=np.eye(4)[:,p]
        blocks.append(Q.T@mat@Q)
    d=len(blocks[0]); N=len(nb);L=4*np.eye(d*N)
    for u in range(N):
      for a,v in enumerate(nb[u]):
        L[d*v:d*(v+1),d*u:d*(u+1)]-=blocks[G[u,a]]
    assert np.max(abs(L-L.T))<1e-12
    ev=eigvalsh(L);z=int(np.count_nonzero(abs(ev)<1e-9));return dict(nullity=z,gap=float(ev[z]))
def balls(T,nb,N,r=3):
    a=0;seen={a};S=seen.copy(); base=[]
    for k in range(r+1):
      # A root graph balls from 2 matching steps
      base.append((len(seen),len({x//24 for x in seen})))
      seen|={int(T[j,T[i,x]]) for x in S for i in range(4) for j in range(4)};S=seen.copy()
    return base

def main():
    rng=np.random.default_rng(731);results=[]; rep=0
    for n,m in ((3,3),(4,5),(5,6)):
      for twist in (False,True):
        V,nb,G=quotient(n,m,twist); N=len(V)
        A=np.arange(N//2*24);T=lift(nb,G); R=route(T,A)
        assert np.array_equal(A,R)
        C=components(T); sh=Counter(map(len,C))
        assert len(C)==(12 if twist else 24) and set(sh)=={N*(2 if twist else 1)}
        # Relative translations commute on entire frame lift.
        shifts=[T[0,T[i,A]] for i in (1,2,3)]
        assert all(np.array_equal(x[y],y[x]) for x,y in it.combinations(shifts,2))
        for _ in range(3):
          q=[P[i] for i in rng.integers(24,size=N)];nn,gg=gauge(nb,G,q);T2=lift(nn,gg)
          F=np.array([24*u+MUL[IDX[q[u]],f] for u in range(N) for f in range(24)])
          assert np.array_equal(T2[:,F],F[T]);rep+=T.size
        spec={s:cov_lap(nb,G,s) for s in ('scalar','vector','sign')}
        assert spec['scalar']['nullity']==1
        assert spec['vector']['nullity']==(2 if twist else 3)
        assert spec['sign']['nullity']==(0 if twist else 1)
        if twist:
          upper=4-math.sqrt(10+6*math.cos(math.pi/m)); assert abs(spec['sign']['gap']-upper)<1e-10
          spec['sign']['antiperiodic_uniform_exact_eigenvalue']=upper
        # A root graph winding along relative species3 then0 m times.
        x=0
        for _ in range(m): x=int(T[0,T[3,x]])
        assert x//24==0
        assert P[x%24]==(SW if twist else I)
        b=balls(T,nb,N); assert all(c>=v and c<=(2 if twist else 1)*v for c,v in b)
        results.append(dict(n=n,m=m,twist=twist,vertices=N,frame_cover_components=dict(sh),route_starts=len(A),defects=0,energy_per_site=24/2*face(1,.43),winding_frame=P[x%24],spectra=spec,ball_sizes_cover_base=b))
    # Enumerate every one-edge flux variation compatible with the used bond on small twisted base.
    V,nb,G=quotient(3,3,True);N=len(V);A=np.arange(N//2*24);hist=Counter();cyclehist=Counter();gaps=[];classgap=Counter();test=0
    for u in range(N//2):
      for a,v in enumerate(nb[u]):
        old=P[G[u,a]];b=old[a]
        for p in P:
          if p[a]!=b or p==old:continue
          gg=G.copy();gg[u,a]=IDX[p];gg[v,b]=IDX[inv(p)]
          T=lift(nb,gg);R=route(T,A);D=int(np.count_nonzero(R!=A));assert D>0
          c=cycles(R,A);assert sum(c)==len(A)
          gap=energy(c,.43)-len(A)*face(1,.43);assert gap>0
          typ=2 if parity(mul(p,inv(old)))<0 else 3
          assert Counter(x for x in c if x!=1)==Counter({typ:36//typ})
          classgap[str(typ)]=gap
          hist[D]+=1;cyclehist[str(sorted(Counter(x for x in c if x!=1).items()))]+=1;gaps.append(gap);test+=1
    # Small explicit dense six-stage Hamiltonian for one local defect, using a single routed cycle.
    # Exact cycle energy already follows by Fourier; independently diagonalize mixed cycle types.
    rr=[]
    for m in (1,2,3,4,5):
      X=np.roll(np.eye(6*m),1,axis=0);Gamma=np.diag([1,-1]*(3*m))
      for h in (.1,.43,1,3):
        e=eigvalsh(Gamma-h*(X+X.T));rr.append(abs(e[e<0].sum()-face(m,h)))
    assert max(rr)<1e-10
    out=dict(quotients=results,gauge_covariance_exact_entries=rep,one_link_defects=dict(cases=test,route_defects=dict(sorted(hist.items())),cycle_types=cyclehist,gap_min=min(gaps),gap_max=max(gaps),class_gaps=classgap),dense_energy_checks=len(rr),dense_max_residual=max(rr))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
