"""Formal q=1 signed-Pascal limit realized by cube edge-square flags; exact disconnection."""
import itertools,collections,json
out=[]
for m in range(2,11):
 states=[(i,b,j) for i in range(m) for b in range(1<<m) if not (b>>i&1) for j in range(m) if i!=j]
 S=set(states);assert len(S)==m*(m-1)*2**(m-1)
 def nbr(t):
  i,b,j=t
  return [(i,b^(1<<j),j)]+[(i,b,k) for k in range(m) if k!=i and k!=j]
 assert all(len(nbr(t))==m-1 and all(u in S and t in nbr(u) for u in nbr(t)) for t in states)
 comp=[]
 while S:
  todo=[S.pop()];n=0
  while todo:
   t=todo.pop();n+=1
   for u in nbr(t):
    if u in S:S.remove(u);todo.append(u)
  comp.append(n)
 assert len(comp)==m and set(comp)=={(m-1)*2**(m-1)}
 out.append({'rank':m,'edges':m*2**(m-1),'squares':m*(m-1)//2*2**(m-2),'flags':len(states),'degree':m-1,'components':len(comp),'component_size':comp[0]})
print(json.dumps(out,indent=2))
