import numpy as np,json
from toe_20261203a_baseline import TT,transform,P,M
from scipy.linalg import eigh

def sample(p):
 F,C,Cc=transform(p);qc=2*np.sin(p/2);qc[0]/=2;tc=TT(qc);phasec=np.exp(1j*np.array([(p[i]+p[j])/2 for i,j in P]));cols=[];freq=[]
 for alias in [0,1]:
  k=p.copy();k[0]=p[0]/2+alias*np.pi;q=2*np.sin(k/2);tf=TT(q);phase=np.exp(1j*np.array([(k[i]+k[j])/2 for i,j in P]));hf=np.zeros((12,2),complex);hf[::2]=phase[:,None]*tf/np.sqrt(2);hf[1::2]=np.exp(1j*k[0])*hf[::2]
  new=F@hf;cols.append(np.vstack([np.sqrt(2)*tc.T@M@(new[:6]/phasec[:,None]),new[9:11]]));freq.extend([np.sqrt(2*(q@q))]*2)
 J=np.hstack(cols);om=np.array(freq);inv=np.linalg.inv(J);Q=(J/(2*om))@J.conj().T;Pcov=(inv.conj().T*(om/2))@inv
 real=lambda A:np.block([[A.real,-A.imag],[A.imag,A.real]])
 Q,Pcov=real(Q),real(Pcov);indices=[0,1,4,5];other=[2,3,6,7]
 def sector(inds):
  q=Q[np.ix_(inds,inds)];p=Pcov[np.ix_(inds,inds)];e,u=eigh(q);qr=(u*np.sqrt(e))@u.T;nu=np.sqrt(np.maximum(eigh(qr@p@qr,eigvals_only=True),.25));return nu
 nu=np.sqrt(np.maximum(Q.diagonal()*Pcov.diagonal(),.25));a=sector(indices);b=sector(other);assert max(abs(np.sort(a)-np.sort(b)))<1e-5
 def entropy(v):
  n=np.maximum(v-.5,0);return float(sum((n+1)*np.log(n+1)-n*np.log(np.maximum(n,1e-300))))
 tails={str(d):float(min(1,sum(((nu-.5)/(nu+.5))**d))) for d in [3,9,27,81]}
 both=np.r_[a,b];wtails={str(d):float(min(1,sum(((both-.5)/(both+.5))**d))) for d in [3,9,27,81]}
 r=(a-.5)/(a+.5)
 def fail(d):return float(-np.expm1(np.sum(np.log1p(-r**d))))
 cutoff=1
 while fail(cutoff)>1e-6:cutoff*=2
 lo,hi=0,cutoff
 while hi-lo>1:
  mid=(lo+hi)//2
  if fail(mid)<=1e-6:hi=mid
  else:lo=mid
 return dict(schmidt_pair_failure={str(d):fail(d) for d in [3,9,27,81]},cutoff_for_1e_6=hi,p=p.tolist(),entanglement=entropy(a),local_nu=nu.tolist(),sector_nu=a.tolist(),independent_squeeze_union=tails,sector_Williamson_union=wtails,purity_residual=float(np.linalg.norm(Q@Pcov-np.eye(8)/4)))
rng=np.random.default_rng(20261203);rows=[sample(a*np.array([1,2,3])/np.sqrt(14)) for a in [.025,.1,.4,1.]];random=[sample(p) for p in rng.uniform(-np.pi,np.pi,(100,3))]
print(json.dumps(dict(rows=rows,random_samples=len(random),max_entanglement=max(r['entanglement'] for r in random),max_purity_residual=max(r['purity_residual'] for r in rows+random),max_cutoff=max(r["cutoff_for_1e_6"] for r in random),max_schmidt_failure={d:max(r["schmidt_pair_failure"][d] for r in random) for d in ["3","9","27","81"]},max_union={d:max(r['sector_Williamson_union'][d] for r in random) for d in ['3','9','27','81']}),indent=2))
