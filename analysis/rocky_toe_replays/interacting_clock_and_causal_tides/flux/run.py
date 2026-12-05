import json, pathlib, concurrent.futures, subprocess,sys
import numpy as np
P=pathlib.Path(__file__).resolve().parent
seeds=[372653,824821,297829,972443,486197,419081,780021,101471]
def run(j):
 src, strength, seed, steps=j
 L,N=(2,64) if steps==250000 else (5,1422)
 r=json.loads(subprocess.check_output(['node','tilt.js','base.js','regen_depth.js',str(L),str(steps),str(seed),str(N),src,str(strength)],cwd=P)); raw=r.pop('cycles')
 c=np.asarray(raw,dtype=np.int64).reshape(-1,16)
 assert sum(c[:,0])==r['last']-r['hit']
 Z=c[:,1:]; z=Z.sum(axis=0); g=Z.T@Z
 return dict(L=L,N=N,source=src,strength=strength,seed=seed,steps=steps,lambda0=r['lambda'][0],lam=r['lambda'],biases=r['biases'],cycles=len(c),productive=int(np.count_nonzero(Z[:,12:].sum(axis=1))),maxlen=int(max(c[:,0],default=0)),mean=z.tolist(),gram=g.tolist(),cpu=sum(r['burnCPU'].values())*1e-6)
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='pilot':
  jobs=[(src,a,s+1000000,420000) for s in seeds[:4] for a in [0,.55,1] for src in ['straight','bend']]
 elif mode=="cal":
  jobs=[(src,1,s+3050000,250000) for s in seeds[:6] for src in ["straight","bend"]]
 elif mode=='trial':
  a=float(sys.argv[2]); jobs=[(src,a,s+2000000+int(10000*a),900000) for s in seeds for src in ['straight','bend']]
 else: raise ValueError(mode)
 with concurrent.futures.ThreadPoolExecutor(6) as e:
  for r in e.map(run,jobs):print(json.dumps(r),flush=True)
