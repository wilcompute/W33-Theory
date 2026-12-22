import numpy as np,itertools,json
from native_graph import graph
A=graph(3);D=A/(4*np.sqrt(3));N=len(A)
P=[(D@D-D)/2,np.eye(N)-D@D,(D@D+D)/2]
S=np.array(list(itertools.combinations(range(N),4)));k=4
edges=(abs(A[S[:,:,None],S[:,None,:]])>0).sum(axis=(1,2))//2;clique=edges==6
base=np.diag(np.repeat([-1.,0.,1.],4))
fs=[.05,.1,.25,.45];E={f:np.empty(len(S)) for f in fs+[-x for x in fs]}
for start in range(0,len(S),1000):
 s=S[start:start+1000];B=[]
 for p in P:
  vals,vec=np.linalg.eigh(p[s[:,:,None],s[:,None,:]])
  B.append((vec*np.sqrt(np.maximum(vals,0))[:,None,:])@vec.conj().transpose(0,2,1))
 b=np.concatenate(B,axis=1);V=b@b.conj().transpose(0,2,1)
 for f in E:E[f][start:start+len(s)]=np.linalg.eigvalsh(base+f*V)[:,:4].sum(axis=1)
rows=[]
for f in fs:
 for tag,ev in [('positive',E[f]),('symmetric',(E[f]+E[-f])/2)]:
  best=ev.min();gap=float(np.min(ev[ev>best+1e-10])-best)
  winners=abs(ev-best)<1e-10
  assert winners.sum()>0
  vals=[]
  for x in [1,5,10,20]:
   beta=x/gap;W=np.exp(-beta*(ev-best))
   vals.append(dict(beta_gap=x,best_probability=float(W[winners].sum()/W.sum()),clique_probability=float(W[clique].sum()/W.sum())))
  rows.append(dict(f=f,choice=tag,winners=int(winners.sum()),clique_winners=int((winners&clique).sum()),gap=gap,thermal=vals))
print(json.dumps(rows,indent=2))
