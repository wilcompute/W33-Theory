from exterior import *
import random
# Only change f by homogeneous corrections preserving g, same added height columns.
oldF=F.copy();rng=random.Random(19);basisK=[]
for i,c in enumerate(CC):
 target=[m for m in mons(3)if w(m)==c];idx={m:j for j,m in enumerate(target)}
 source=[(j,m)for j in range(7)for m in mons(2-BD[j])if w(m)==(c-BC[j])%5]
 A=s.zeros(len(target),len(source))
 for k,(j,m)in enumerate(source):
  for n,a in GP[j]:A[idx[add(m,n)],k]+=a
 for x in A.nullspace():
  B=s.zeros(3,9)
  for (j,m),a in zip(source,x):B[i,j]+=a*math.prod(z**d for z,d in zip(Z,m))
  basisK.append(B)
print("kernel dims",len(basisK),flush=True)
import exterior as E
def setF(A):
 E.FP=[[[(m,v)for m,v in s.Poly(A[i,j],*Z).terms()if v]for j in range(9)]for i in range(3)]
def h2(t,p=101):
 A,B,C=dcols(2,1,t,False);v=len(B)-rank(C,p)
 A,B,C=dcols(2,0,(-t)%5,True);d=rank(C,p)
 A,B,C=dcols(2,1,(-t)%5,True);v+=len(A)-d-rank(C,p)
 return v
res=[]
# rank4 original g/f continuation changes only quadratic order; explore different corrections.
for seed in range(51):
 if seed==0:cf=oldF
 else:cf=oldF+sum((rng.randint(-3,3)*q for q in basisK),s.zeros(3,9))
 setF(cf)
 hs=[h2(t) for t in range(5)]
 res.append(hs);print(seed,hs,flush=True)
 if (hs[0]==0 and hs[4]>0)or(hs[2]==0 and hs[1]>0):
  assert hs==[h2(t,103)for t in range(5)]
  print("SUCCESS",seed,flush=True)
  out=dict(seed=seed,h2=hs,F=[[str(s.expand(x))for x in r]for r in cf.tolist()],g=raw['g'],BD=BD,BC=BC,CC=CC)
  Path(__file__).with_name('candidate.json').write_text(json.dumps(out,indent=2)+'\n');break
Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n')
