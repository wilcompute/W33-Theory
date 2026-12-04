import json,sys,subprocess,concurrent.futures as cf,pathlib
import numpy as np
P=pathlib.Path(__file__).resolve().parent
PILOT=[37327,48991,63521,71899,85711,98209]
TEST=[2281,8263,8329,9619,13523,15401,19219,24971]
def job(L,n,s,on,src):
 r=json.loads(subprocess.check_output(['node',str(P/'tag_cv.js'),src,str(L),str(n),str(s),'anchor16',str(on)]))
 x=np.asarray(r['cycles'])
 assert len(x)>1 and int(sum(x[:,0]))==r['last']-r['hit']
 assert np.max(np.abs(x[:,4:7].sum(1)))<1e-8 and np.max(np.abs(x[:,7:10].sum(1)))<1e-8
 x=x[:,[1,2,3,5,6,8,9]]
 return dict(L=L,n=n,seed=s,on=on,N=len(x),CPU=sum(r['burnCPU'].values())*1.e-6,sum=x.sum(0).tolist(),G=(x.T@x).tolist(),depth=r['nmax'],l=r['lambda'])
def save(name,js):
 with cf.ThreadPoolExecutor(max_workers=4) as pool, (P/name).open('w') as f:
  for row in pool.map(lambda j:job(*j),js):
   f.write(json.dumps(row)+'\n');f.flush()
def read(f):return [json.loads(x) for x in (P/f).read_text().splitlines()]
def stat(X):
 n=sum(x['N'] for x in X);s=np.sum([x['sum'] for x in X],axis=0);G=np.sum([x['G'] for x in X],axis=0)-np.outer(s,s)/n;W=np.zeros((7,2))
 for a in range(2):
  W[0,a]=-n/s[0];W[a+1,a]=n/s[a+1]
 return n,s,G,W,sum(x['CPU'] for x in X)
def fit(X):
 n,s,G,W,_=stat(X)
 C=G[3:,3:];B=G[3:,:]@W
 # Conservative half-shrink + ridge relative to each control channel.
 return .5*np.linalg.solve(C+.1*np.diag(C.diagonal())+1e-12*np.eye(4),B)
def report(X,B):
 n,s,G,W,t=stat(X)
 O=W.copy();O[3:]=-B
 mean=np.log(s[1:3]/s[0])+X[0]['depth']*np.log(np.array(X[0]['l'][1:])/X[0]['l'][0])
 centered=mean-B.T@s[3:]/n
 var0=(W.T@G@W).diagonal()/(n*(n-1));var=(O.T@G@O).diagonal()/(n*(n-1))
 return mean,centered,var0,var,t
def summary():
 pil,test=read('pilot.jsonl'),read('test.jsonl')
 assert not (set(PILOT)&set(TEST))
 rng=np.random.default_rng(82278)
 for L in (4,5):
  pred=fit([x for x in pil if x['L']==L]);on=[x for x in test if x['L']==L and x['on']];off=[x for x in test if x['L']==L and not x['on']]
  assert len(on)==len(off)==len(TEST)
  a,b,v0,v,t=report(on,pred);c,d,u0,u,T=report(off,np.zeros((4,2)))
  assert np.max(np.abs(a-c))<1e-12 and np.max(np.abs(v0-u0))<1e-12
  rr=[]
  for _ in range(1600):
   idx=rng.integers(len(on),size=len(on));A=[on[i] for i in idx];F=[off[i] for i in idx]
   _,_,_,vv,tt=report(A,pred)
   _,_,vv0,_,tt0=report(F,np.zeros((4,2)))
   rr.append(vv0*tt0/(vv*tt))
  _,_,G,W,_=stat(on)
  oracle=np.linalg.solve(G[3:,3:],G[3:,:]@W)
  oracle_gain=(v0/report(on,oracle)[3]).tolist()
  print('L',L,'posthoc best variance factor',oracle_gain,'beta',pred.tolist(),'cycles',sum(x['N'] for x in on),'raw',a.tolist(),'corrected',b.tolist(),'raw SE',np.sqrt(v0).tolist(),'corrected SE',np.sqrt(v).tolist(),'variance factor', (v0/v).tolist(),'CPU exposure',T,t,'precision per CPU ratio',(u0*T/(v*t)).tolist(),'seed bootstrap',np.quantile(rr,[.025,.975],axis=0).tolist())
if __name__=='__main__':
 if len(sys.argv)>1:
  src=sys.argv[1];save('pilot.jsonl',[(L,220000,s,1,src) for L in (4,5) for s in PILOT])
  save('test.jsonl',[(L,400000,s,on,src) for L in (4,5) for s in TEST for on in (0,1)])
 summary()
