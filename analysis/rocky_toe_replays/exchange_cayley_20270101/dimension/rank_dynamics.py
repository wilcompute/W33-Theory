"""Rank-changing quantum covers with exact automorphism compression.
Fixed 2^R sheets, translations of every physical edge by nonzero deck element.
Outputs numerical spectrum of projected matter-vacuum graph model and exact counts.
"""
import math,json
from pathlib import Path
from collections import Counter
from itertools import combinations,permutations
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
from vacuum import plane
from cover import exact
from quantum_lift import ground
from rank_selection import subspaces

def mask(code):return sum(1<<x for x in code)
def span(rows):
 c=[0]
 for x in rows:c.extend(y^x for y in c[:])
 return c
def basis(code):
 # greedy independent elements; canonical for sorted code
 seen={0};out=[]
 for x in sorted(code):
  if x not in seen:
   out.append(x);seen|={y^x for y in seen}
 return out

def prepare():
 B=plane(2);edges,D,C,F,k,chords,_=exact(B,6);n=len(B)
 tree=set(range(len(edges)))-set(chords)
 nbr=[[] for _ in range(2*n)]
 for j,(u,v) in enumerate(edges):
  if j in tree:nbr[u].append((v,j));nbr[v].append((u,j))
 E=[]
 for k in range(len(edges)):
  g={0:0};Q=[0]
  for u in Q:
   for v,j in nbr[u]:
    if v not in g:g[v]=g[u]^(k==j);Q.append(v)
  E.append(sum((g[u]^g[v]^(k==j))<<s for s,j in enumerate(chords) for u,v in [edges[j]]))
 assert len(set(E))==21 and 0 not in E and [E[i] for i in chords]==[1<<i for i in range(8)]
 ix={tuple(sorted(e)):i for i,e in enumerate(edges)}
 lifts=[]
 lines=[tuple(np.flatnonzero(B[:,i])) for i in range(n)]
 autom=[]
 for p in permutations(range(n)):
  L=[tuple(sorted(p[x] for x in line)) for line in lines]
  if all(x in lines for x in L):
   v=list(p)+[n+lines.index(x) for x in L]
   autom.append(v);autom.append([(x+n)%(2*n) for x in v])
 assert len(autom)==336
 for p in autom:
  em=[ix[tuple(sorted((p[u],p[v])))] for u,v in edges]
  lifts.append(span([E[em[i]] for i in chords]))
  assert all(lifts[-1][E[e]]==E[em[e]] for e in range(21))
 assert len(lifts)==336 and len(set(tuple(x) for x in lifts))==336
 # exact graph-energy spectrum for all characters
 E0,_=ground(B);en=[]
 for x in range(256):
  A=B.copy()
  for j,i in enumerate(chords):
   if x>>j&1:
    u,v=edges[i];A[u,v-n]*=-1
  ex,_=ground(A);en.append(ex-E0)
 assert min(en[1:])>0
 assert max(abs(en[x]-en[a[x]]) for a in lifts for x in range(256))<1e-12
 return E,lifts,np.array(en)

def orbit_compress(E,lifts,en):
 reps=[];rank=[];cost=[];orbit=[];index={}
 for r in range(9):
  for b,c in subspaces(8,r):
   m=mask(c)
   if m in index:continue
   orb={mask(span([a[x] for x in b])) for a in lifts}
   assert not any(x in index for x in orb)
   i=len(reps)
   for x in orb:index[x]=i
   reps.append(b);rank.append(r);cost.append(np.mean(en[c]));orbit.append(len(orb))
 print('compressed',len(index),len(reps),Counter(rank),flush=True)
 assert len(index)==417199
 return reps,np.array(rank),np.array(cost),np.array(orbit),index

def build(R,E,reps,rank,orbit,index):
 # R x 8 voltage matrix X. Rank-r orbit of GL(R) has size m_R(r)
 def mult(r):return math.prod(2**R-2**i for i in range(int(r)))
 n=int(np.sum(rank<=R));O=2**R
 weight=[int(orbit[i])*mult(rank[i]) for i in range(n)]
 T={}
 for i,b in enumerate(reps[:n]):
  r=len(b);code=span(b);M=mask(code);t=Counter()
  for e in E:
   if M>>e&1:
    # v in image, eval(e,v)=1: unique hyperplane not containing e, rank drops
    j=code.index(e)
    assert j
    for a in range(1,1<<r):
     if (a&j).bit_count()%2:
      c=[x for k,x in enumerate(code) if not (a&k).bit_count()%2]
      t[index[mask(c)]]+=1
    # all remaining nonzero translations preserve rowspace exactly
    t[i]+=O-1-(1<<(r-1))
   else:
    # v in image, nonzero: graph of a linear functional over W
    for a in range(1,1<<r):
     c=[x^(e if (k&a).bit_count()%2 else 0) for k,x in enumerate(code)]
     t[index[mask(c)]]+=1
    # v outside image: enlarge by e
    if R>r:t[index[mask(code+[x^e for x in code])]]+=O-(1<<r)
  assert sum(t.values())==21*(O-1)
  T[i]=t
  if R<=4:
   brute=Counter()
   for e in E:
    for v in range(1,O):
     rows=[(b[j] if j<r else 0)^(e if v>>j&1 else 0) for j in range(R)]
     c={0}
     for x in rows:c|={y^x for y in c}
     brute[index[mask(c)]]+=1
   assert brute==t
 assert sum(weight)==1<<(8*R)
 rows=[];cols=[];vals=[]
 for i,t in T.items():
  for j,k in t.items():
   q=T[j][i];assert q and k*weight[i]==q*weight[j]
   rows.append(i);cols.append(j);vals.append(math.sqrt(k*q)/(21*(O-1)))
 A=csr_matrix((vals,(rows,cols)),shape=(n,n))
 assert (A-A.T).nnz==0
 v=np.sqrt(np.array(weight,dtype=float)/(1<<(8*R)))
 assert np.linalg.norm(A@v-v)<1e-12
 # Compression is genuinely GL(R)- and graph-invariant; rank probabilities recovered from normalized orbit amplitudes.
 return A,v,np.array(weight,dtype=float)

def scan(R,A,v,rank,cost):
 n=A.shape[0];out=[]
 rr=rank[:n];d=cost[:n]
 for g in np.r_[0.,np.geomspace(1e-5,1.,81)]:
  if g==0:psi=np.zeros(n);psi[0]=1;energy=0;gap=d[1:].min()
  else:
   H=diags(d)-g*A
   ev,U=eigsh(H,k=2,which='SA',v0=v,tol=1e-10)
   idx=np.argsort(ev);energy=float(ev[idx[0]]);psi=U[:,idx[0]];gap=ev[idx[1]]-energy
   assert np.linalg.norm(H@psi-energy*psi)<1e-9
   v=psi
  p=np.bincount(rr,weights=psi**2,minlength=R+1)
  out.append(dict(g=float(g),energy=energy,invariant_sector_gap=float(gap),rank_prob=p.tolist(),mean_rank=float(p@np.arange(R+1))))
 return out

def main():
 E,lifts,en=prepare(); reps,rank,cost,orbit,index=orbit_compress(E,lifts,en)
 result=dict(orbit_counts=dict(Counter(int(x) for x in rank)),subspace_counts=dict(Counter({r:int(orbit[rank==r].sum()) for r in range(9)})),runs=[])
 for R in (1,2,3,4,5,6,7,8):
  A,v,W=build(R,E,reps,rank,orbit,index)
  rows=scan(R,A,v,rank,cost); maxima=[];windows=[]
  for r in range(R+1):
   z=max(rows,key=lambda x:x['rank_prob'][r])
   hits=[x['g'] for x in rows if np.argmax(x['rank_prob'])==r]
   maxima.append(dict(rank=r,g=z['g'],prob=z['rank_prob'][r]))
   windows.append(dict(rank=r,mode_points=len(hits),first=min(hits) if hits else None,last=max(hits) if hits else None))
  print('R',R,'n',A.shape,'nonzero',A.nnz,'rank3',maxima[3] if R>=3 else None,windows[3] if R>=3 else None,flush=True)
  result['runs'].append(dict(R=R,brute_representative_switch_checks=(int(A.shape[0]*21*(2**R-1)) if R<=4 else 0),compressed_states=A.shape[0],nnz=A.nnz,probability_maxima=maxima,modal_windows=windows,runs=rows))
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,separators=(',',':'))+'\n',encoding='utf-8')
if __name__=='__main__':main()
