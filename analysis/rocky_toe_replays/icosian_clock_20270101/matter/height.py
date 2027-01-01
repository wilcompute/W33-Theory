"""Full-height continuation of the prior actual rank3 monad, not independent rank5 model."""
import itertools as it, math, json, collections as co, sympy as s
from pathlib import Path
exec(Path(__file__).with_name("extra.py").read_text().split("assert all(s.expand")[0])
oldF=F;oldg=g;oldBD=BD;oldBC=BC
D=json.load(open(Path(__file__).with_name('exact.json')))
reps=D['reps']
# add O-character 0 and 4; choose exact witness S=e1 and N=charged radical
S=s.zeros(3,1);i,m=reps[0][1];S[i]=mon(m)
N=s.zeros(3,1)
rv=[s.Rational(x)for x in json.load(open(Path(__file__).with_name("radical.json")))['radicals']['4']]
for x,(i,m)in zip(rv,reps[4]):N[i]+=x*mon(m)
g=oldg.col_join(s.Matrix([z0,z4]));BD=oldBD+[0,0];BC=oldBC+[0,4]
# correct old f columns to maintain fg=0 while continuing both heights.
cor=s.zeros(3,7);maxrank=[]
for i,c in enumerate(CC):
 target=[m for m in mons(3)if w(m)==c];idx={m:j for j,m in enumerate(target)}
 source=[(j,m)for j in range(7)for m in mons(2-BD[j])if w(m)==(c-BC[j])%5]
 A=s.zeros(len(target),len(source))
 for k,(j,m)in enumerate(source):
  for n,a in s.Poly(mon(m)*oldg[j],*Z).terms():A[idx[n],k]+=a
 B=s.zeros(len(target),1)
 for n,a in s.Poly(-S[i]*z0-N[i]*z4,*Z).terms():
  if a:B[idx[n]]=a
 rr=A.rank();maxrank.append([rr,len(target)]);assert rr==len(target)
 sol=A.gauss_jordan_solve(B)[0]
 sol=sol.subs({x:0 for x in sol.free_symbols})
 for (j,m),a in zip(source,sol):cor[i,j]+=a*mon(m)
F=(oldF+cor).row_join(S).row_join(N)
assert all(s.expand(x)==0 for x in F*g)
for j,p in enumerate(g):assert all(sum(m)==BD[j]+1 and w(m)==BC[j]for m,x in s.Poly(p,*Z).terms()if x)
for i,j in it.product(range(3),range(9)):assert all(sum(m)==2-BD[j]and w(m)==(CC[i]-BC[j])%5 for m,x in s.Poly(F[i,j],*Z).terms()if x)
out=dict(g=list(map(str,g)),f=[[str(s.expand(x))for x in r]for r in F.tolist()],BD=BD,BC=BC,CC=CC,det_char=sum(BC)%5-sum(CC)%5,rank_correction=maxrank,composition_zero=True,correction=[[str(s.expand(x))for x in r]for r in cor.tolist()])
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n");print("rank",maxrank,"det",out['det_char'],flush=True)
