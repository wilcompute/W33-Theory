import json, heapq
from fractions import Fraction as F
from collections import defaultdict, deque
# labels (SU3 Dynkin p,q; SU2 doubled spin j; integer hypercharge y=6Y)
vac=(0,0,0,0)
# particles and antiparticles, unit cost per supplied excitation
species=[('Q',1,1,1),('u',-1,0,-4),('d',-1,0,2),('L',0,1,-3),('e',0,0,6),('H',0,1,3)]
def center(R):
 p,q,j,y=R; return (2*(p-q)+3*j+y)%6

def c3(p,q): return F(p*p+q*q+p*q+3*p+3*q,3)
def c2(j): return F(j*(j+2),4)
def C(R,w):
 p,q,j,y=R; return w[0]*c3(p,q)+w[1]*c2(j)+w[2]*y*y

def color(p,q,s):
 if not s:return [(p,q)]
 if s==1:return [(a,b) for a,b in [(p+1,q),(p-1,q+1),(p,q-1)] if min(a,b)>=0]
 return [(b,a) for a,b in color(q,p,1)]
def neighbors(R,mode):
 p,q,j,y=R
 if mode=='adjoint':
  # 8=3*3bar-1; obtain tensor multiplicities before subtracting identity
  from collections import Counter
  cnt=Counter(t for a,b in color(p,q,1) for t in color(a,b,-1)); cnt[p,q]-=1
  for (a,b),z in cnt.items():
   if z>0:yield(a,b,j,y)
  for k in (j+2,j,j-2):
   if k>=0 and k>=abs(j-2):yield(p,q,k,y)
  return
 for name,s,d,z in species:
  for sign in [-1,1]:
   for a,b in color(p,q,s*sign):
    for k in ([j] if d==0 else [j+1]+([j-1] if j else [])):
     yield(a,b,k,y+sign*z)
def bfs(start,mode,depth):
 d={start:0}; todo=deque([start]); edges=0
 while todo:
  r=todo.popleft()
  if d[r]==depth:continue
  for t in neighbors(r,mode):
   assert center(t)==center(r)
   edges+=1
   if t not in d:d[t]=d[r]+1;todo.append(t)
 return d,edges

def adjdist(p,q):
 # Exact weight-polytope bound for adjoint insertions to neutralize triality zero.
 return max((2*p+q)//3,(p+2*q)//3)

def envelope(d,w):
 # lines endpoint cloud cost 2n + length*electric tension. retain least slope at each n
 slopes={}
 for R,n in d.items():
  v=C(R,w)
  if n not in slopes or (v,R)<slopes[n]:slopes[n]=(v,R)
 # only strict decreasing slope lines matter
 lines=[]; best=None
 for n,(v,R) in sorted(slopes.items()):
  if best is None or v<best:lines.append((n,v,R));best=v
 # exact lower envelope compare rational intersection candidates
 breaks={F(0)}
 for a,u,_ in lines:
  for b,v,_ in lines:
   if u!=v:
    t=F(2*(b-a),1)/(u-v)
    if t>=0:breaks.add(t)
 out=[]
 B=sorted(breaks)
 for i,x in enumerate(B):
  mid=(x+B[i+1])/2 if i+1<len(B) else x+1
  n,v,R=min(lines,key=lambda l:2*l[0]+mid*l[1]);
  if not out or out[-1][1:]!=(n,str(v),R):out.append((str(x),n,str(v),R))
 return out

def main():
 d,edges=bfs(vac,'adjoint',20); checks=0
 for p in range(16):
  for q in range(16):
   if (p-q)%3==0:
    for j in range(0,11,2):
     assert d[p,q,j,0]==adjdist(p,q)+j//2;checks+=1
 # All product representation labels in a finite window with center-neutrality match BFS.
 matter,me=bfs(vac,'matter',12); boundcheck=0; worst=0
 for p in range(5):
  for q in range(5):
   for j in range(5):
    for y in range(-18,19):
     R=(p,q,j,y)
     if center(R)==0:
      # explicit construction using d, anti-d, H and e.
      b=p+q+j+abs((y+2*p-2*q-3*j)//6)
      if b<=12:
       assert R in matter and matter[R]<=b;boundcheck+=1;worst=max(worst,matter[R])
     else:assert R not in matter
 # center-sector asymptotic slope exact: choose minimal rep in each triality/parity, smallest |y|.
 W=[(F(1),F(1),F(1,24)),(F(1),F(2),F(1,1)),(F(1,10),F(1,10),F(1))]
 results=[]
 for w in W:
  exact={c:min((C((p,q,j,y),w),(p,q,j,y)) for p,q in [(0,0),(1,0),(0,1)] for j in range(2) for y in range(-3,4) if center((p,q,j,y))==c) for c in range(6)}
  for c,(v,R) in exact.items():
   assert all(C((p,q,j,y),w)>=v for p in range(5) for q in range(5) for j in range(5) for y in range(-15,16) if center((p,q,j,y))==c)
  examples=[]
  for R in [(3,0,2,0),(2,2,0,0),(1,0,1,1),(0,0,1,3),(0,0,0,12),(1,0,0,0),(0,0,0,1),(2,1,3,7)]:
   reach,e=bfs(R,'matter',8)
   # ensure the asymptotic minimal flux is reachable; no need to claim finite-depth envelope global if >8 clouds could matter
   assert min(C(t,w) for t in reach)==exact[center(R)][0]
   examples.append({'R':R,'sector':center(R),'reachable':len(reach),'zero_flux_depth':reach.get(vac),'envelope':envelope(reach,w)})
  results.append({'weights':list(map(str,w)),'asymptotic':{str(c):[str(v),R] for c,(v,R) in exact.items()},'examples':examples})
 print(json.dumps({'adjoint_exact_checks':checks,'adjoint_states':len(d),'adjoint_edges':edges,'matter_states':len(matter),'matter_edges':me,'constructive_bound_checks':boundcheck,'max_depth_in_window':worst,'weights':results},indent=2))
if __name__=='__main__':main()
