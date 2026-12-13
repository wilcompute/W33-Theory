"""Broader third-order cyclic Yukawa search on quotient-invariant symmetry-broken polynomial."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_full_yukawa_tangent.py').read_text(encoding='utf-8').split('\ndirections=[]')[0].replace('assert P0 is None','assert P0==101'))
rng=np.random.default_rng(242)
bas={}
for i,j in it.permutations(range(4),2):
 v=list(basisK(line(i,j)))
 if v:bas[i,j]=[{(i,j):x} for x in v]
def linear(A,Q):return projectmat(addmat((1,productmat(A,Q)),(1,productmat(Q,A))))
def null(cols):
 ks=sorted(set().union(*(c.keys() for c in cols)))
 M=[[int(c.get(k,0))%P0 for c in cols] for k in ks];n=len(cols);r=0;piv=[]
 for j in range(n):
  k=next((i for i in range(r,len(M)) if M[i][j]),None)
  if k is None:continue
  M[r],M[k]=M[k],M[r];M[r]=[(v*inv(M[r][j]))%P0 for v in M[r]]
  for i in range(len(M)):
   if i!=r and M[i][j]:
    c=M[i][j];M[i]=[(a-c*b)%P0 for a,b in zip(M[i],M[r])]
  piv.append(j);r+=1
 out=[]
 for j in range(n):
  if j in piv:continue
  v=[0]*n;v[j]=1
  for i,k in enumerate(piv):v[k]=(-M[i][j])%P0
  out.append(v)
 return out
def combine(bs,v):return addmat(*[(int(c),b) for b,c in zip(bs,v) if c])
def choices(ker):
 if not ker:return []
 return ker+[list((np.array(ker).T@rng.integers(0,7,len(ker)))%P0) for _ in range(2)]
nonamb=bas[0,1]+bas[0,2];lower=bas[1,3]+bas[2,3];rev=bas[3,0];extra=bas[1,2]+bas[2,1];allbasis=nonamb+lower+rev+extra
stats=Counter() if 'Counter' in globals() else __import__('collections').Counter()
examples=[];found=[]
def third(A):
 o2=productmat(A,A)
 assert not projectmat(o2)
 A2=prim(o2);o3=obs_at([{},A,A2],3);vv=projectmat(o3)
 if vv:
  cc=[linear(A,b) for b in allbasis];r,aug,ss=solve(cc,vv)
  if ss is None:stats['third_MC_obstructed']+=1;return
  A2=addmat((1,A2),(1,combine(allbasis,ss)));o3=obs_at([{},A,A2],3);assert not projectmat(o3)
 A3=prim(o3);stats['third_MC_solved']+=1
 W=[dual(A),dual(A2),dual(A3)];H=[liftw(A),liftw(A2),liftw(A3)]
 jets=[]
 for Ws,s,K in [(W,s,dK) for s in starts]+[(H,h0,deg2)]:
  jj=[s]
  for n in range(1,4):
   o=addmat(*[(1,ob(Ws[k-1],jj[n-k],K)) for k in range(1,n+1)])
   assert all(zero(D(v)) for v in o.values())
   if any(not zero(P(v,K(q))) for q,v in o.items()):stats['class_obstruction_order'+str(n)]+=1;return
   jj.append(primmod(o,K))
  jets.append(jj)
 stats['all_classes_lifted']+=1
 ans=[]
 for i,j in combinations_with_replacement(range(3),2):
  o=({}, {})
  for a in range(4):
   for b in range(4-a):
    o=plus((1,o),(1,cup(jets[i][a],jets[j][b],jets[3][3-a-b])))
  assert zero(D(o));pp=P(o,(0,0,0,0));ans.append(sum(int(v) for c in pp for v in c.values())%P0)
 if any(ans):found.append(ans)
# Small projective a choices, including independent asymmetric branches.
a_choices=[(1,0,1,0),(0,1,0,1),(1,1,1,1),(1,-1,1,-1),(1,0,0,1),(1,1,1,-1)]
a_choices += [tuple(map(int,rng.integers(-2,3,4))) for _ in range(22)]
for av in a_choices:
 if not any(av[:2]) or not any(av[2:]):continue
 A0=combine(nonamb,av);fk=null([linear(A0,b) for b in lower]);stats['top_directions']+=1
 if not fk:continue
 stats['top_with_lower_kernel']+=1
 for fv in choices(fk):
  F0=combine(lower,fv)
  if len(F0)!=2:continue
  AR=addmat((1,A0),(1,F0));rk=null([linear(AR,b) for b in rev])
  if not rk:continue
  stats['diamond_with_reverse_kernel']+=1
  for rv in choices(rk):
   if not any(rv):continue
   R0=combine(rev,rv);A=addmat((1,AR),(1,R0))
   assert not projectmat(productmat(A,A))
   for ex in [[0]*len(extra),list(map(int,rng.integers(-2,3,len(extra))))]:
    AA=addmat((1,A),(1,combine(extra,ex)))
    if projectmat(productmat(AA,AA)):continue
    stats['tested']+=1;before=len(found);third(AA);print('sample',stats['tested'],dict(stats),'nonzero',len(found),flush=True)
    if len(found)>before:examples.append(dict(top=av,lower=fv,reverse=rv,extra=ex,Yukawa=found[-1]))
    if stats['tested']>=12:break
   if stats['tested']>=12:break
  if stats['tested']>=12:break
 if stats['tested']>=12:break
print('CYCLIC SEARCH',dict(stats),'nonzero',examples[:3],flush=True)
data=Path(__file__).resolve().parents[1]/'data'
(data/'toe_20261212_broader_cubic_yukawa_search.json').write_text(json.dumps(dict(prime=P0,stats=dict(stats),nonzero_examples=examples,scope='finite field sampled quadratic-compatible mixed directions with third-order corrections; zero is not a rational or all-order proof; no stability or convergence'),indent=2),encoding='utf-8')
