"""Exact syndrome barrier and orthogonal-cycle cutwidth. Requires NumPy.
Run from this directory with pascal_next.py present.
"""
import numpy as np, collections as co, json, math
from pascal_next import levels,checks,rank

def masks(a):return tuple(sum(1<<i for i,c in enumerate(a) if c==v) for v in (1,2))
def add(x,y):
 a,b=x;c,d=y
 return ((a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c))
def wt(x):return x[0].bit_count()+x[1].bit_count()
def dual(A,G):
 a=G.copy()%3;r=0;p=[]
 for j in range(a.shape[1]):
  ids=np.flatnonzero(a[r:,j])
  if not len(ids):continue
  i=r+ids[0];a[[r,i]]=a[[i,r]];a[r]=a[r]*a[r,j]%3;c=a[:,j].copy();c[r]=0;a=(a-c[:,None]*a[r])%3;p.append(j);r+=1
  if r==len(a):break
 out=[];r0=rank(A,3)
 for f in set(range(a.shape[1]))-set(p):
  z=np.zeros(a.shape[1],int);z[f]=1;z[p]=-a[:r,f]%3
  if rank(np.vstack([A]+out+[z]),3)>r0+len(out):out.append(z)
 return np.array(out)
def bfs(A,X,bound):
 moves=[]
 for i in range(A.shape[1]):
  s,l=masks(A[:,i]),masks(X[:,i]);moves.extend([(s,l,i,1),(s[::-1],l[::-1],i,2)])
 zero=(0,0);lab={zero:zero};par={};q=co.deque([zero]);edges=0
 while q:
  s=q.popleft()
  for v,l,i,c in moves:
   t=add(s,v)
   if wt(t)>bound:continue
   edges+=1;z=add(lab[s],l)
   if t in lab:
    if lab[t]!=z:
     def path(u):
      a=[]
      while u!=zero:
       u0,j,d=par[u];a.append((j,d));u=u0
      return a[::-1]
     P=path(s)+[(i,c)]+[(j,3-d) for j,d in path(t)[::-1]]
     err=np.zeros(A.shape[1],int);hist=[]
     for j,d in P:err[j]=(err[j]+d)%3;hist.append(int(np.count_nonzero(A@err%3)))
     assert not np.any(A@err%3) and np.any(X@err%3)
     return dict(bound=bound,states=len(lab),edges=edges,logical=True,path=P,energy=hist,weight=int(np.count_nonzero(err)))
   else:lab[t]=z;par[t]=(s,i,c);q.append(t)
 return dict(bound=bound,states=len(lab),edges=edges,logical=False)
def quadric(L,m):
 mask=(1<<m)-1;U0=frozenset(range(1<<m));return np.array([(-1)**(m-int(math.log2(len(U&U0)))) if all(((x&mask)&(x>>m)).bit_count()%2==0 for x in U) else 0 for U in L[m]],dtype=int)%3
def cut_profile(M):
 a,b=M.shape;best=[10**9]*(a+b+1);deg=int(M.sum(axis=1)[0])
 for bits in range(1<<a):
  ix=[i for i in range(a) if bits>>i&1];v=np.sort(M[ix].sum(axis=0))[::-1];e=np.r_[0,np.cumsum(v)];u=len(ix)
  for j in range(b+1):best[u+j]=min(best[u+j],int(deg*(u+j)-2*e[j]))
 return best
def main():
 out={};L=levels(4);A,G=checks(L,2,1,1);X=dual(A,G);assert len(X)==7
 out['bfs']=[bfs(A,X,b) for b in [3,4,5]]
 assert [d['logical'] for d in out['bfs']]==[False,True,True]
 for m in [2,3]:
  L=levels(2*m);A,G=checks(L,m,1,1);z=quadric(L,m);pos=np.flatnonzero(z==1);neg=np.flatnonzero(z==2);M=A[:,pos].T@A[:,neg];assert np.all(M<=1) and np.all(M.sum(axis=0)==2**m-1) and np.all(M.sum(axis=1)==2**m-1)
  prof=cut_profile(M);idx=list(pos)+list(neg);J=np.block([[np.zeros((len(pos),len(pos)),int),M],[M.T,np.zeros((len(neg),len(neg)),int)]])
  paths=[]
  for start in range(len(J)):
   S=[start];ener=[int(J[start].sum())]
   while len(S)<len(J):
    j=min(set(range(len(J)))-set(S),key=lambda i:(int(J[i].sum()-2*J[i,S].sum()),i));ener.append(ener[-1]+int(J[j].sum()-2*J[j,S].sum()));S.append(j)
   paths.append((max(ener),S,ener))
  upper,S,e=min(paths);assert max(prof)<=upper
  out[str(m)]=dict(cycle_weight=len(idx),cut_profile=prof,monotone_lower=max(prof),greedy_upper=upper,energy=e,path=[[int(idx[j]),int(z[idx[j]])] for j in S])
 assert out['2']['monotone_lower']==out['2']['greedy_upper']==5
 assert out['3']['monotone_lower']==out['3']['greedy_upper']==41
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
