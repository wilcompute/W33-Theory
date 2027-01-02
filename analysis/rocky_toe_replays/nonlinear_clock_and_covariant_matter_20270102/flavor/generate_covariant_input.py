"""Generate the eight frozen relation spaces from exact upstream Pass13204_size.
Usage: python generate_covariant_input.py --upstream path/to/analysis > covariant_input.json"""
import argparse,sys,json
from pathlib import Path
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--upstream',default='analysis');args=p.parse_args()
sys.path.insert(0,str(Path(args.upstream).resolve()))
import toe_pass13204_size as Z
fix=[(0,1,0,3,0),(0,2,0,0,2),(1,0,1,0,2),(0,0,0,0,4),(0,0,0,3,1),(0,0,1,1,2),(0,1,0,0,3)]
o=[]
for seed in range(8):
 r=np.random.default_rng(seed);s=Z.M({m:r.normal() for m in fix},r);A={}
 for c in (1,2):
  G=[('c',2,s.ga)];ix=s.sp(G,c);R=s.rel(G,c,ix,[(j,s.db[j],s.sb[j])for j in range(7)],{j:[('c',s.f[j])]for j in range(7)})
  A[c]=dict(mons=[m for _,m in ix],R=R and np.array(R).tolist())
 o.append(dict(seed=seed,F=[(m,x)for m,x in s.F.items()],A=A))
print(json.dumps(o,separators=(',',':')))
