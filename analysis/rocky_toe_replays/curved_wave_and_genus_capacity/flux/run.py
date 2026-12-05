"""Use disjoint pilot, held-out and exact-control seeds and archive all groups."""
import json, pathlib, concurrent.futures, subprocess,sys
import numpy as np
P=pathlib.Path(__file__).resolve().parent
seeds=[245367,819961,327285,672719,418563,582641,778513,988779]
def run(k):
 s,a,seed,steps,L=k; N=64 if L==2 else 1422
 r=json.loads(subprocess.check_output(['node','tilt.js','base.js','regen_depth.js',str(L),str(steps),str(seed),str(N),s,'1',str(a)],cwd=P)); raw=r.pop('cycles')
 c=np.asarray(raw,dtype=np.int64).reshape(-1,16)
 if len(c):assert sum(c[:,0])==r['last']-r['hit']
 z=c[:,1:]
 return dict(L=L,N=N,source=s,bonus=a,seed=seed,steps=steps,lam=r['lambda'],biases=r['biases'],cycles=len(c),productive=int(np.count_nonzero(z[:,12:].sum(axis=1))),maxlen=int(max(c[:,0],default=0)),mean=z.sum(axis=0).tolist(),gram=(z.T@z).tolist(),cpu=sum(r['burnCPU'].values())*1e-6)
if __name__=='__main__':
 mode=sys.argv[1]; sources=['straight','bend']
 if mode=='pilot':jobs=[(s,a,k+420119,250000,5) for k in seeds[:4] for s in sources for a in [0,1,2]]
 elif mode=='exact':jobs=[(s,2,k+522727,150000,2) for k in seeds for s in sources]
 elif mode=='holdout':
  winners=json.load(open(sys.argv[2])); jobs=[(s,a,k+728893+int(a)*198733,470000,5) for k in seeds for s in sources for a in sorted(set([0,winners[s]]))]
 else:raise ValueError(mode)
 with concurrent.futures.ThreadPoolExecutor(6) as x:
  for r in x.map(run,jobs):print(json.dumps(r),flush=True)
