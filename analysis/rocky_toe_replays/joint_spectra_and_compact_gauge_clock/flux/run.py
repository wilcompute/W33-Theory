import sys, pathlib, json, concurrent.futures, subprocess, collections
import numpy as np
P=pathlib.Path(__file__).parent.resolve()
seeds=[771207, 439677, 108973, 575363, 327889, 975061, 671293, 212891]
def run(j):
 L,N,seed,n,guide=j
 args=[str(a) for a in (L,n,seed,'anchor101' if L==4 else 'anchor16',N,{.226:.227,.074:.075}.get(guide,guide))]
 r=json.loads(subprocess.check_output(['node','bend.js' if guide in (.226,.074) else 'depth.js','base.js','regen_depth.js',*args],cwd=P))
 assert r['nmax']==N
 c=np.asarray(r.pop('cycles')).reshape(-1,16)
 assert sum(c[:,0])==r['last']-r['hit']
 Z=c[:,1:]; nn=len(c)
 return dict(L=L,N=N,seed=seed,guide=guide,lambda0=r['lambda'][0],lam=r['lambda'],cycles=nn,productive=int(np.count_nonzero(Z[:,12:].sum(axis=1))),maxlen=int(max(c[:,0],default=0)),mean=(Z.sum(axis=0)).tolist(),gram=(Z.T@Z).tolist(),cpu=sum(r['burnCPU'].values())*1e-6)
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='main': jobs=[(L,N,s,1200000,.227 if L>2 else .075) for s in seeds for L,N in [(4,484),(5,948)]]
 elif mode=='guide': jobs=[(L,N,s+940000,950000,alpha) for s in seeds for L,N,alpha in [(4,484,.19),(5,948,.19)]]
 elif mode=='stretch': jobs=[(L,N,s+1950000,1600000,.227) for s in seeds[:4] for L,N in [(4,726),(5,1422)]]
 elif mode=='bend': jobs=[(L,N,s+1450000,900000,.226) for s in seeds[:4] for L,N in [(4,484),(5,948)]]
 elif mode=='bend_l2': jobs=[(2,64,s+2520000,400000,.074) for s in seeds]
 else: jobs=[(2,64,s,400000,.075) for s in seeds]
 with concurrent.futures.ThreadPoolExecutor(6) as e:
  for r in e.map(run,jobs): print(json.dumps(r),flush=True)
