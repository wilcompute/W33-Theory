"""Native flag relative records: closure, commutation length, kinetic obstruction."""
from hex_records import EDGES,EI,CYCLES,tree,adj,word,red,t_reduce
from pathlib import Path
import itertools as it,json
from collections import Counter
import numpy as np
import sympy as sp
def frame(flag):
 es=[i for i,e in enumerate(EDGES)if not set(e)&set(flag)]
 tr=tree(es+[i for i in range(21)if i not in es])
 assert len(es)==16 and len(set(es)&set(tr))==11
 residual=[i for i in range(21)if i not in es and i not in tr]
 assert len(residual)==3
 hx=[c for c in CYCLES if not set(c)&set(flag)]
 assert len(hx)==12
 assert set.union(*({EI[tuple(sorted((a,b)))]for a,b in zip(c,c[1:]+c[:1])}for c in hx))==set(es)
 return es,tr,residual,hx
def path(A,a,b):
 Q=[a];d={a:None}
 for u in Q:
  if u==b:break
  for w,*_ in A[u]:
   if w not in d:d[w]=u;Q.append(w)
 assert b in d
 out=[b]
 while out[-1]!=a:out.append(d[out[-1]])
 return list(reversed(out))
def route(A,res,j):
 a,b=EDGES[res[abs(j)-1]]
 return (a,b)if j>0 else (b,a)
def route_word(A,res,w,anchor=None):
 es=[route(A,res,j)for j in w]
 if anchor is None:anchor=es[0][0]
 p=[anchor]
 for a,b in es:
  p+=path(A,p[-1],a)[1:];p.append(b)
 p+=path(A,p[-1],anchor)[1:]
 assert red(word(tuple(p[:-1]),res))==tuple(w)
 return p
def metric(tr,res):
 D=sp.zeros(14,21)
 for i,(a,b)in enumerate(EDGES):D[a,i]=1;D[b,i]=-1
 d=D[1:,:];C=sp.eye(21)-d.T*(d*d.T).inv()*d
 M=C.extract(res,res)/14
 assert M.det()>0
 return M
def gauge(P,tr):
 p=len(P[0]);I=np.arange(p);A=adj(tr);g=[None]*14;g[0]=I;Q=[0]
 inv=[np.argsort(a)for a in P]
 for u in Q:
  for v,i,s in A[u]:
   if g[v] is None:
    g[v]=(P[i]if s>0 else inv[i])[g[u]];Q.append(v)
 gi=[np.argsort(a)for a in g]
 return [gi[b][P[i][g[a]]]for i,(a,b)in enumerate(EDGES)]
def kernel(Q):
 p=len(Q[0]);I=np.arange(p)
 if any(np.any(a[b]!=b[a])for a,b in it.combinations(Q,2)):return None
 j=next((i for i,a in enumerate(Q)if np.any(a!=I)),None)
 if j is None:return None
 b=Q[j];orbit=[0]
 for _ in range(p-1):orbit.append(b[orbit[-1]])
 if len(set(orbit))<p:return None
 index=np.argsort(orbit)
 a=tuple(int(index[q[0]])for q in Q)
 assert a[j]==1
 return a
def census(p):
 es,tr,res,hx=frame(EDGES[0]);I=np.arange(p);rows=Counter()
 for j in range(3):
  for tail in it.product(range(p),repeat=2-j):
   a=(0,)*j+(1,)+tail
   P=[I.copy()for _ in EDGES]
   for i,k in zip(res,a):P[i]=(I+k)%p
   assert kernel([P[i]for i in res])==a
   for i in range(21):
    for x,y in it.combinations(range(p),2):
     Q=P.copy();Q[i]=P[i].copy();Q[i][x],Q[i][y]=Q[i][y],Q[i][x]
     G=gauge(Q,tr)
     if any(np.any(G[e]!=I)for e in es):rows['hex_record_defect']+=1;continue
     W=[G[e]for e in res]
     if any(np.any(a[b]!=b[a])for a,b in it.combinations(W,2)):rows['commutator_defect']+=1;continue
     assert kernel(W) is None
     rows['disconnected']+=1
 assert sum(rows.values())==(p*p+p+1)*21*(p*(p-1)//2)
 return dict(prime=p,checks=sum(rows.values()),failures=rows)
def main():
 frames=[]
 for flag in EDGES:
  es,tr,res,hx=frame(flag)
  A=adj([i for i in range(21)if i not in res])
  # Every selected hex word lies in zero subgraph; on selected core tree
  # their Tietze reduction kills every residual CORE generator.
  core_ch=[i for i in es if i not in tr]+res
  g,w,steps=t_reduce([word(c,core_ch)for c in hx]);assert len(steps)==5 and g==[6,7,8] and not w
  anchor,paths0=min(((a,[route_word(A,res,(j,),a)for j in (1,2,3)])for a in range(14)),key=lambda t:(max(map(len,t[1])),sum(map(len,t[1])),t[0]))
  lengths=[len(p)-1 for p in paths0]
  comms=[route_word(A,res,(i,j,-i,-j))for i,j in it.combinations((1,2,3),2)]
  frames.append(dict(flag=flag,tree=tr,remaining=res,anchor=anchor,generator_paths=paths0,generator_lengths=lengths,
   commutator_paths=comms,commutator_lengths=[len(x)-1 for x in comms]))
 # Across all flags in arbitrary attachment tree gauge, ensure each generator
 # can be represented by some ≤8-hop loop. The fixed representative has 6.
 assert max(max(x['generator_lengths'])for x in frames)<=8
 ex=frames[0];res=ex['remaining'];M=metric(ex['tree'],res)
 assert ex['generator_lengths']==[6,6,6]
 # Bloch spectrum controls for exact quadratic coefficient M (unnormalized graph Laplacian).
 def L(k):
  A=np.zeros((14,14),complex)
  for i,(a,b)in enumerate(EDGES):
   A[a,b]=np.exp(1j*k[res.index(i)])if i in res else 1;A[b,a]=A[a,b].conj()
  return 3*np.eye(14)-A
 controls=[]
 for v in ((1,0,0),(1,1,0),(1,1,1),(1,-2,3)):
  pred=float((sp.Matrix(v).T*M*sp.Matrix(v))[0])
  for t in (.01,.001):
   value=float(np.linalg.eigvalsh(L(t*np.array(v)))[0]/t**2)
   print(v,t,pred,value); assert abs(value-pred)<3e-4
   controls.append([v,t,pred,value])
 out=dict(frames=frames,exact_acoustic_metric=[[str(M[i,j])for j in range(3)]for i in range(3)],
  metric_determinant=str(M.det()),bloch_controls=controls,physical_switch_census=[census(p)for p in (3,5,7)])
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print('PASS:',out['exact_acoustic_metric'],out['physical_switch_census'])
if __name__=='__main__':main()
