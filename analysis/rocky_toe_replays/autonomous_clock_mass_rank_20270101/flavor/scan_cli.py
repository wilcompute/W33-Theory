"""Run finite screens from frozen Pass13203 prospect list/upstream sources."""
from rr_scan import *
from source_dim import source_dim
import argparse
from pathlib import Path
arg=argparse.ArgumentParser();arg.add_argument('mode',choices=['full','family','tune']);arg.add_argument('--prime',type=int,default=101);arg.add_argument('--shard',type=int,default=0);arg.add_argument('--shards',type=int,default=1);a=arg.parse_args()
def check(s,p,seed,qv=None,old=None,verify_source=False):
 try:
  if qv is None:q,b,v=build(s,p,seed)
  else:
   D.P=E.P=p;G.prime(p);M=S.setup(2)[0];mons=[m for i,m in enumerate(M)if s>>i&1]
   q=dict(zip(mons,qv));g=np.random.default_rng(seed);b=E.member(2,q,g)
   if b is None:return
   v=D.V5(b,g)
  if not v.ok():return
  r=rr(v)
  out=dict(**(old if old is not None else dict(support=s)),prime=p,seed=seed,rr=r)
  if qv is not None:out['coeff']=qv
  if verify_source and r is not None and 'rank'in r:out['source']=source_dim(v)
  print(json.dumps(out,separators=(',',':')),flush=True)
 except Exception as z:
  print(json.dumps(dict(support=s,prime=p,seed=seed,error=str(z)),separators=(',',':')),flush=True)
if a.mode=='full':
 rows=json.loads(Path(__file__).with_name('eligible.json').read_text())
 for old in rows[a.shard::a.shards]:check(old['support'],a.prime,1,old=old,verify_source=True)
elif a.mode=='family':
 for j in range(a.shard,16,a.shards):
  s=16960+sum(1<<a0 for i,a0 in enumerate([0,1,2,5])if j>>i&1)
  for seed in range(1,5):check(s,a.prime,seed)
else:
 for i,(x,y)in enumerate(itertools.product(range(1,a.prime),repeat=2)):
  if i%a.shards!=a.shard:continue
  for seed in (1,2,3):check(16960,a.prime,seed,[1,x,y])
