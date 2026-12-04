"""Rank anchor candidates by regenerative precision on pilot seeds; evaluate held out."""
from pathlib import Path
import subprocess,sys,json,math,random,concurrent.futures,collections,os
P=Path(__file__).resolve().parent
PILOTS=[1717,24619,33739,73241]
TESTS=[22317,33419,63119,79123,85421,91231,123491,173911]
CAND=['anchor8','anchor16','anchor24','anchor32','anchor101','anchor102','anchor103','anchor104','anchor105','anchor106']
def row(j):
 L,steps,seed,m,base,inst=j
 p=subprocess.check_output(['node',str(P/'tuned_flux.js'),base,inst,str(L),str(steps),str(seed),m])
 r=json.loads(p)
 rows=r['cycles']
 assert sum(z[0] for z in rows)==r['last']-r['hit']
 counts=[x for _,*x in rows]
 sm=[sum(x[i] for x in counts) for i in range(3)]
 gram=[[sum(x[i]*x[j] for x in counts) for j in range(3)] for i in range(3)]
 return dict(L=L,steps=steps,seed=seed,method=m,sm=sm,gram=gram,lam=r['lambda'],depth=r['nmax'],N=len(rows),productive=sum(bool(sum(x)) for x in counts),longest=max((z[0] for z in rows),default=0),tours=r['roundtrips'],cpu=sum(r['burnCPU'].values())*1e-6)
def stats(xs):
 sm=[sum(x['sm'][i] for x in xs) for i in range(3)]
 gram=[[sum(x['gram'][i][j] for x in xs) for j in range(3)] for i in range(3)]
 N=sum(x['N'] for x in xs);cpu=sum(x['cpu'] for x in xs)
 if min(sm)==0 or N<2:return (math.inf, math.inf),(None,None),N,cpu
 costs=[];log=[]
 for i in [1,2]:
  v=(gram[i][i]/sm[i]**2 + gram[0][0]/sm[0]**2-2*gram[i][0]/(sm[i]*sm[0]))*N/(N-1)
  costs.append(v*cpu);log.append(math.log(sm[i]/sm[0])+xs[0]['depth']*math.log(xs[0]['lam'][i]/xs[0]['lam'][0]))
 return costs,log,N,cpu
def grouped(xs):
 out=collections.defaultdict(list)
 for x in xs:out[(x['L'],x['method'])].append(x)
 return out
def boot(x,y):
 a={z['seed']:z for z in x};b={z['seed']:z for z in y};s=sorted(a)
 assert s==sorted(b)
 rnd=random.Random(417430);samples=[[],[]]
 for k in range(2048):
  ss=rnd.choices(s,k=len(s))
  v,_,_,_=stats([a[i] for i in ss]);w,_,_,_=stats([b[i] for i in ss])
  for j in [0,1]:
   if v[j] and math.isfinite(v[j]+w[j]):samples[j].append(w[j]/v[j])
 return [(round(sorted(q)[int(.025*len(q))],3),round(sorted(q)[int(.975*len(q))],3)) if len(q)>1800 else None for q in samples]
def read(f):return [json.loads(s) for s in (P/f).read_text().splitlines()]
def save(jobs,f,nproc):
 with concurrent.futures.ThreadPoolExecutor(max_workers=nproc) as pool, (P/f).open('w') as out:
  for a in pool.map(row,jobs):out.write(json.dumps(a)+'\n');out.flush()
def pilot_winners(quiet=False):
 pilot=grouped(read('pilot.jsonl'));best={}
 for L in [4,5]:
  costs={m:stats(pilot[L,m])[0] for m in CAND}
  def obj(c):return math.sqrt(c[0]*c[1])
  best[L]=min(CAND,key=lambda m:obj(costs[m]))
  for m in ([] if quiet else sorted(CAND,key=lambda m:obj(costs[m]))):print('PILOT',L,m,'cost',*[round(v,5) for v in costs[m]],'score',round(obj(costs[m]),5))
  if not quiet:print('PILOT WINNER',L,best[L],flush=True)
 return best
def summary():
 best=pilot_winners()
 test=grouped(read('heldout.jsonl'))
 assert {x['seed'] for x in read('pilot.jsonl')}==set(PILOTS)
 assert all({x['seed'] for x in v}==set(TESTS) and len(v)==len(TESTS) for v in test.values())
 assert not (set(PILOTS)&set(TESTS))
 for L in [4,5]:
  ref=test[L,'anchor16'];b=stats(ref)[0]
  for m in sorted({best[L],'anchor16','anchor64'}):
   x=test[L,m];v,log,N,T=stats(x)
   print('HELDOUT',L,m,'cycles',N,'CPU',round(T,3),'logratios',*[round(z,6) for z in log],'cost',*[round(z,6) for z in v],
         'precision factor',*[round(z/w,4) for z,w in zip(b,v)],'seed bootstrap',boot(x,ref),'tours/CPU',round(sum(z['tours'] for z in x)/T,2))
if __name__=='__main__':
 if len(sys.argv)>1:
  kind,base,inst=sys.argv[1:4]
  nproc=int(sys.argv[4]) if len(sys.argv)>4 else 3
  if kind=='pilot':
   save([(L,140000,sd,m,base,inst) for L in [4,5] for m in CAND for sd in PILOTS],'pilot.jsonl',nproc)
   pilot_winners()
  else:
   best=pilot_winners(quiet=True)
   save([(L,400000,sd,m,base,inst) for L in [4,5] for m in sorted({best[L],'anchor16','anchor64'}) for sd in TESTS],'heldout.jsonl',nproc)
   summary()
 else:summary()
