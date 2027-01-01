"""Explore all distinct conjugate-height phase pairs; actual compatible polynomial maps."""
from exterior import *
import exterior as E
import random
z0,z1,z2,z3,z4=Z
D0=json.load(open(Path(__file__).with_name('exact.json')));reps=D0['reps'];RD=json.load(open(Path(__file__).with_name('radical.json')))['radicals']
# old maps from prior verifier:
def old():
 code=Path(__file__).with_name('extra.py').read_text().split("assert all(s.expand")[0]
 ns={};exec(code,ns);return ns['F'],ns['g'],ns['BD'],ns['BC']
F0,g0,BD0,BC0=old();rng=random.Random(72);turns=json.load(open(Path(__file__).with_name('turns.json')))['data']
def create(phases,vecs,randomize=False):
 ts=[(-x)%5 for x in phases];E.BD=BD0+[0,0];E.BC=BC0+ts
 G=g0.col_join(s.Matrix([Z[x]for x in ts]));new=[]
 for t,v in zip(ts,vecs):
  N=s.zeros(3,1)
  for x,(i,m)in zip(v,reps[t]):N[i]+=x*math.prod(z**a for z,a in zip(Z,m))
  new.append(N)
 cor=s.zeros(3,7)
 for i,c in enumerate(CC):
  target=[m for m in mons(3)if w(m)==c];idx={m:j for j,m in enumerate(target)}
  source=[(j,m)for j in range(7)for m in mons(2-BD0[j])if w(m)==(c-BC0[j])%5]
  A=s.zeros(len(target),len(source))
  for k,(j,m)in enumerate(source):
   for n,v in s.Poly(g0[j],*Z).terms():A[idx[add(m,n)],k]+=v
  B=s.zeros(len(target),1)
  for n,a in s.Poly(-sum(N[i]*Z[t]for N,t in zip(new,ts)),*Z).terms():
   if a:B[idx[n]]=a
  sol=A.gauss_jordan_solve(B)[0];sol=sol.subs({x:rng.randint(-3,3)if randomize else 0 for x in sorted(sol.free_symbols,key=s.default_sort_key)})
  for (j,m),a in zip(source,sol):cor[i,j]+=a*math.prod(z**d for z,d in zip(Z,m))
 FF=(F0+cor).row_join(new[0]).row_join(new[1])
 assert all(s.expand(x)==0 for x in FF*G)
 E.FP=[[[(m,v)for m,v in s.Poly(FF[i,j],*Z).terms()if v]for j in range(9)]for i in range(3)]
 E.GP=[[(m,v)for m,v in s.Poly(q,*Z).terms()if v]for q in G]
 return FF,G
def h2(t,p=101):
 A,B,C=dcols(2,1,t,False);v=len(B)-rank(C,p)
 A,B,C=dcols(2,0,(-t)%5,True);d=rank(C,p)
 A,B,C=dcols(2,1,(-t)%5,True);v+=len(A)-d-rank(C,p)
 return v
allres=[];found=False
for phases in ((0,2),(1,2),(0,1)):
 ts=[(-x)%5 for x in phases];wins=[x for x in turns if x['phases']==list(phases) and x['mirror_count']==0]
 choices=[]
 for t in ts:
  vv=[s.eye(len(reps[t]))[:,i]for i in range(len(reps[t]))]
  if str(t)in RD:vv.insert(0,s.Matrix([s.Rational(x)for x in RD[str(t)]]))
  choices.append(vv)
 for k,vec in enumerate(it.chain(it.product(*choices),((s.Matrix([rng.randint(-4,4)for _ in reps[t]])for t in ts)for _ in range(10)))):
  vec=list(vec)
  FF,G=create(phases,vec,k>=25);hs=[h2(t)for t in range(5)]
  print(phases,k,hs,flush=True);allres.append([phases,k,hs])
  poss=[w for w in wins if hs[w['color']]==0 and hs[w['weak']]>0]
  if poss:
   assert hs==[h2(t,103)for t in range(5)]
   out=dict(phases=phases,h2=hs,witness=poss,vec=[list(map(str,x))for x in vec],F=[[str(s.expand(x))for x in r]for r in FF.tolist()],g=list(map(str,G)),BD=E.BD,BC=E.BC,CC=CC)
   Path(__file__).with_name('candidate.json').write_text(json.dumps(out,indent=2)+'\n');found=True;print("SUCCESS",poss,flush=True);break
 if found:break
Path(__file__).with_suffix('.json').write_text(json.dumps(allres,indent=2)+'\n')
