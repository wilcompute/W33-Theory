from geometry import *
links=list(product(range(6),repeat=2))
L=np.zeros((36,36,4),dtype=np.int64)
for i,j in combinations(range(36),2):
 a,b,c,d,h,f=signature([links[i],links[j]]) # E00,E0T,ET0,hop,E6,Ebar
 rec=[d,b-c,h-b-c+a,f-b-c+a]
 L[i,j]=L[j,i]=[int(x*96)for x in rec]
rng=np.random.default_rng(20270101);best=[]
for k in [4,5,6,7,8]:
 # exhaustive size4/5, random 200k at each larger support
 combs=np.array(list(combinations(range(36),k))) if k<=5 else np.stack([np.sort(rng.choice(36,k,replace=False))for _ in range(200000)])
 pp=list(combinations(range(k),2));best0=None;matches=0;zeros=0
 for start in range(0,len(combs),10000):
  C=combs[start:start+10000]
  X=np.stack([L[C[:,a],C[:,b]]for a,b in pp],axis=1)
  if k<=5:
   signs=np.array([(1,*z)for z in product([-1,1],repeat=k-1)])
   W=np.array([signs[:,a]*signs[:,b]for a,b in pp]).T
   vals=np.einsum('lpc,sp->lsc',X,W)
   found=np.argwhere((vals[:,:,0]==-12)&(vals[:,:,1]==0))
   matches+=len(found)
   for i,j in found:
    v=vals[i,j];cost=int(v[2]**2+v[3]**2);zeros+=cost==0
    if best0 is None or cost<best0[0]:best0=(cost,[links[a]for a in C[i]],signs[j].tolist(),v.tolist())
  else:
   signs=rng.choice([-1,1],size=(len(C),k));signs[:,0]=1
   W=np.stack([signs[:,a]*signs[:,b]for a,b in pp],axis=1)
   vals=np.einsum('lpc,lp->lc',X,W)
   found=np.where((vals[:,0]==-12)&(vals[:,1]==0))[0]
   matches+=len(found)
   for i in found:
    v=vals[i];cost=int(v[2]**2+v[3]**2);zeros+=cost==0
    if best0 is None or cost<best0[0]:best0=(cost,[links[a]for a in C[i]],signs[i].tolist(),v.tolist())
 best.append(dict(k=k,checked=len(combs)*(2**(k-1) if k<=5 else 1),matched=matches,zeros=zeros,best=best0))
 print(best[-1],flush=True)
 # stop if exact zero
 if zeros:break
Path(__file__).with_name('search.json').write_text(json.dumps(best,indent=2)+'\n')
