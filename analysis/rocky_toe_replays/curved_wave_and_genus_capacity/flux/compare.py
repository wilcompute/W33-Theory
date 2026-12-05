"""Cost ratios and matched-seed sensitivity for L5 complete-cycle estimates."""
import json,sys,math
import numpy as np
def load(f):return [json.loads(x) for x in open(f)]
def infer(rows):
 c=np.sum([r['mean'] for r in rows],axis=0,dtype=float)
 if np.any(c<=0):return None
 g=np.sum([r['gram'] for r in rows],axis=0,dtype=float)
 n=sum(r['cycles'] for r in rows); sec=sum(r['cpu'] for r in rows)
 if n<=1:return None
 cov=(g-np.outer(c,c)/n)*n/(n-1)/np.outer(c,c)
 L,N,bias,lam=[rows[0][k] for k in ['L','N','biases','lam']]
 anchors=[j*N//4 for j in range(5)]
 ds=np.diff(anchors)[:,None]; q=c.reshape(5,3)
 ell=np.asarray(lam)*np.exp((np.diff(np.log(q),axis=0)-np.diff(bias,axis=0))/ds)
 gap=3*L**3*(ell[:,0,None]-ell[:,1:])
 M=np.eye(2,3)*0
 M[:,0]=1; M[0,1]=M[1,2]=-1
 J=np.zeros((8,15))
 for i in range(4):
  coeff=3*L**3*(M*ell[i,:]/ds[i,0])
  J[i*2:i*2+2,i*3:i*3+3]=-coeff
  J[i*2:i*2+2,i*3+3:i*3+6]=coeff
 return gap, J@cov@J.T, sec
if __name__=='__main__':
 baseline,strong=(load(f) for f in sys.argv[1:3])
 for s in ['straight','bend']:
  sets=[[r for r in z if r['source']==s] for z in [baseline,strong]]
  a,b=(infer(z) for z in sets)
  if a is None or b is None:continue
  print(s)
  for z in sets:print('  cost, total/productive cycles, max duration',f'{sum(r["cpu"] for r in z):.4f}',sum(r['cycles'] for r in z),sum(r['productive'] for r in z),max(r['maxlen'] for r in z))
  print('  relative inverse variance per CPU:',np.diag(a[1])[-2:]*a[2]/(np.diag(b[1])[-2:]*b[2]))
  print('  strong minus zero late gaps ±SE:',b[0][-1]-a[0][-1],np.sqrt(np.diag(a[1]+b[1])[-2:]))
 from collections import defaultdict
 for name,rows in [('baseline',baseline),('strong',strong)]:
  pairs=defaultdict(dict)
  for r in rows:pairs[r['seed']][r['source']]=r
  ids=[i for i,v in pairs.items() if len(v)==2]
  if len(ids)<3:continue
  def f(ids):
   z=[infer([pairs[i][s] for i in ids]) for s in ['straight','bend']]
   return None if any(v is None for v in z) else z[1][0][-1]-z[0][0][-1]
  tot=f(ids); loo=[f([j for j in ids if j!=i]) for i in ids]
  if tot is not None and all(v is not None for v in loo):
   print(name,'paired source sensitivity: bent minus straight',tot,'leave-one seed ranges',np.min(loo,axis=0),np.max(loo,axis=0),'paired jackknife SE',np.std(loo,axis=0,ddof=0)*math.sqrt(len(ids)-1))
