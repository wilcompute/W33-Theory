"""Actual quintic monad Dolbeault representatives and controlled trial norms.
Not a numerical HYM/Ricci-flat solution."""
import numpy as np,itertools as it,json,math
from pathlib import Path
from scipy.stats import qmc
from scipy.optimize import minimize
from fractions import Fraction
from ast import literal_eval
PTH=Path(__file__).parent
A=np.array([[7,7,1,5,9,8],[7,5,8,6,4,9],[3,5,3,2,5,9]],float)
bc=(0,1,2,3,4,0);cc=(0,1,4)
ix=np.array([[(v-u)%5 for u in bc]for v in cc])
reps=[(2,2),(1,3),(0,4)]
trial=[(j,a,b,c)for j,u in enumerate(bc)for a,b in it.combinations_with_replacement(range(5),2)for c in range(5)if (u-a-b+c)%5==0]
assert len(trial)==90
TJ,TA,TB,TC=map(np.array,zip(*trial))
def samples(power,seed):
 Z=[];J=[];WO=[];WF=[]
 rng=np.random.default_rng(seed)
 for j,k in it.permutations(range(5),2):
  u=[i for i in range(5)if i not in (j,k)]
  d=qmc.Sobol(7,scramble=True,seed=int(rng.integers(2**31))).random_base2(power)
  w=(d[:,:3]**.5)*np.exp(2j*np.pi*d[:,3:6])
  v=(-1-np.sum(w**5,axis=1)).astype(complex)**(.2)*np.exp(2j*np.pi*np.floor(5*d[:,6])/5)
  sel=(abs(v)<=1)&(abs(v)>=np.max(abs(w),axis=1))
  w=w[sel];v=v[sel];N=len(v)
  z=np.zeros((N,5),complex);z[:,j]=1;z[:,k]=v;z[:,u]=w
  h=np.zeros((N,5,3),complex);h[:,u,np.arange(3)]=1;h[:,k,:]=-(w/v[:,None])**4
  Z.append(z);J.append(h);WO.extend(1/(25*abs(v)**8))
  assert np.max(abs(np.sum(z**5,axis=1)))<1e-12
 z=np.concatenate(Z);J=np.concatenate(J);s=(abs(z)**2).sum(1)
 H=(s[:,None,None]*np.eye(5)-z[:,:,None]*z[:,None,:].conj())/s[:,None,None]**2
 G=np.einsum('nai,nab,nbj->nij',J.conj(),H,J,optimize=True)
 # Hermitian holomorphic tangent metric. Use Cholesky inverse to orthonormalize.
 gi=np.linalg.inv(G);vf=np.linalg.det(G).real
 return z,J,s,G,np.asarray(WO),vf

def geom(z,J,s,G,weights):
 # B metric diag(weights)/s; orthonormal fiber f transformed accordingly.
 c=A/np.sqrt(weights)[None,:]
 f=c[None,:,:]*z[:,ix]
 df=c[None,:,:,None]*J[:,ix,:] # n×3×6×3
 R=np.linalg.inv(f@f.conj().transpose(0,2,1))
 fdag=f.conj().transpose(0,2,1)
 P=np.eye(6)-fdag@R@f
 # alpha = P (dbar f†) R s; L maps C fiber to kernel-valued anti-holomorphic 1 form
 L=np.einsum('nab,nkbi,nkc->naic',P,df.conj(),R,optimize=True)
 # Check f L=0 and first/second fundamental mean curvature.
 assert np.max(abs(np.einsum('nka,naic->nkic',f,L,optimize=True)))<2e-9
 Gi=np.linalg.inv(G)
 # (S_i)^† S_j = P (∂i f)^† R ∂j f P.
 C=np.einsum('nkai,nkl,nlbj,nji->nab',df.conj(),R,df,Gi,optimize=True)
 cur=3*P-P@C@P
 # evaluate over kernel; trace integral of curvature should vanish with FS volume.
 return f,df,R,P,L,Gi,cur

def features(z,J,s,G,weights):
 f,df,R,P,L,Gi,cur=geom(z,J,s,G,weights); n=len(z)
 # baseline 3 representatives, C third component.
 sec=np.zeros((n,3,3),complex)
 for i,(a,b)in enumerate(reps):sec[:,2,i]=z[:,a]*z[:,b]
 α=np.einsum('naic,ncj->naij',L,sec,optimize=True)
 # six exact holomorphic B sections of characteristic degree1.
 b=np.zeros((n,6,6),complex)
 for j,u in enumerate(bc):b[:,j,j]=np.sqrt(weights[j])*z[:,u]
 ex1=-np.einsum('naic,nck,nkj->naij',L,f,b,optimize=True)
 # degree (2,1)/s global smooth B sections, projected to V, their dbar derivative.
 zprod=z[:,TA]*z[:,TB];cz=z[:,TC].conj()
 bm=zprod*cz/s[:,None]*np.sqrt(weights[TJ])[None,:]
 ds=np.einsum('na,nai->ni',z,J.conj(),optimize=True)
 db=zprod[:,:,None]*(J[:,TC,:].conj()/s[:,None,None]-cz[:,:,None]*ds[:,None,:]/s[:,None,None]**2)*np.sqrt(weights[TJ])[None,:,None]
 # P b derivative term, −L f b term
 ex2=np.einsum('naj,nji->naij',P[:,:,TJ],db,optimize=True)-np.einsum('naic,ncj,nj->naij',L,f[:,:,TJ],bm,optimize=True)
 all=np.concatenate([α,ex1,ex2],axis=-1)
 # Norm contraction over anti-holomorphic covectors: sum_{i,j} alpha_i^* alpha_j (G^-T)_{ji}.
 # eigen root of G^-T gives whitening of anti-hol tangent.
 w,Q=np.linalg.eigh(Gi.conj());W=Q*np.sqrt(w)[:,None,:]
 data=np.einsum('naik,nij->najk',all,W,optimize=True)/np.sqrt(s)[:,None,None,None]
 return data.reshape(n,18,-1),cur
def gram(samp,weights):
 z,J,s,G,WO,WF=samp
 mats=[np.zeros((99,99),complex)for _ in range(2)];traces=[]
 for i in range(0,len(z),128):
  s1=slice(i,i+128);d,cur=features(z[s1],J[s1],s[s1],G[s1],weights)
  for j,w in enumerate((WF[s1],WO[s1])):
   M=(d*np.sqrt(w)[:,None,None]).reshape(-1,99)
   mats[j]+=M.conj().T@M
  traces.append((np.trace(cur,axis1=1,axis2=2).real,np.sum(abs(cur)**2,axis=(1,2))))
 mats=[m/np.sum(w)for m,w in zip(mats,(WF,WO))]
 trace=np.concatenate([t[0]for t in traces]);norm=np.concatenate([t[1]for t in traces])
 return mats,dict(FS_trace=float(WF@trace/WF.sum()),FS_HYM_rms=float(np.sqrt(WF@norm/WF.sum())),Omega_HYM_rms=float(np.sqrt(WO@norm/WO.sum())),n=len(z))
def solve(train,test,k):
 if k==0:return train[:3,:3],test[:3,:3],0
 B=train[3:k+3,3:k+3];C=train[3:k+3,:3]
 w,V=np.linalg.eigh(B); keep=w>max(w)*1e-10
 X=-(V[:,keep]/w[keep])@(V[:,keep].conj().T@C)
 P=np.r_[np.eye(3),X]
 return P.conj().T@train[:k+3,:k+3]@P,P.conj().T@test[:k+3,:k+3]@P,int(keep.sum())
def describe(M,V):
 M=(M+M.conj().T)/2;Q=V.conj().T@M@V;d=np.sqrt(np.diag(Q).real);Qn=Q/d[:,None]/d[None,:]
 return dict(metric=[[str(complex(x))for x in r]for r in M],metric_eigenvalues=np.linalg.eigvalsh(M).tolist(),idempotent_correlations=abs(Qn[np.triu_indices(3,1)]).tolist(),idempotent_normalized_condition=float(np.linalg.cond(Qn)),idempotent_metric=[[str(complex(x))for x in r]for r in Qn])
def derivative_check(samp):
 z,J,s,G,WO,WF=samp
 zz=z[:1];jj=J[:1];ss=s[:1];gg=G[:1]
 f,df,R,P,L,Gi,cur=geom(zz,jj,ss,gg,np.ones(6))
 z0=zz[0];j0=jj[0]
 def funcs(z):
  f=A*z[ix];R=np.linalg.inv(f@f.conj().T);P=np.eye(6)-f.conj().T@R@f
  S=np.zeros((3,3),complex)
  for i,(a,b)in enumerate(reps):S[2,i]=z[a]*z[b]
  b=f.conj().T@R@S
  j,a,bb,c=trial[7];v=np.zeros(6,complex);v[j]=z[a]*z[bb]*z[c].conj()/np.vdot(z,z).real
  return np.c_[b,P@v]
 ans=np.zeros((6,3,4),complex)
 for i,(a,b)in enumerate(reps):ans[:,:,i]=L[0,:,:,2]*z0[a]*z0[b]
 j,a,bb,c=trial[7];v=z0[a]*z0[bb]*z0[c].conj()/ss[0];ds=z0@j0.conj()
 dv=z0[a]*z0[bb]*(j0[c].conj()/ss[0]-z0[c].conj()*ds/ss[0]**2)
 ans[:,:,3]=P[0,:,j,None]*dv[None,:]-np.einsum('aic,c->ai',L[0],f[0,:,j])*v
 eps=2e-6;fd=np.zeros_like(ans)
 for i in range(3):
  t=j0[:,i];dx=(funcs(z0+eps*t)-funcs(z0-eps*t))/(2*eps);dy=(funcs(z0+1j*eps*t)-funcs(z0-1j*eps*t))/(2*eps)
  fd[:,i,:]=(dx+1j*dy)/2
 err=float(np.max(abs(fd-ans)));assert err<2e-8
 return err
def main():
 raw=json.loads((PTH/'tensor.json').read_text());y={literal_eval(k):float(Fraction(v))for k,v in raw.items()}
 Y=np.array([[[y[tuple(sorted((i,j,k))) ]for i in range(3)]for j in range(3)]for k in range(3)])
 w,V=np.linalg.eig(np.linalg.solve(Y[0],Y[1]));V=V[:,np.argsort(w)]
 s0=samples(10,12);s1=samples(10,31)
 print('accepted',len(s0[0]),len(s1[0]),flush=True)
 # Optimize a small diagonal ambient metric ansatz to decrease mean-curvature defect;
 # not a gauge HYM solution. Independent subset for fitting.
 ii=np.random.default_rng(88).choice(len(s0[0]),size=min(700,len(s0[0])),replace=False);ss=tuple(x[ii]for x in s0)
 def objective(x):
  wei=np.exp(np.r_[x,-sum(x)]);_,_,_,_,_,_,cur=geom(*ss[:4],wei)
  n=np.sum(abs(cur)**2,axis=(1,2));return float(ss[5]@n/ss[5].sum())
 opt=minimize(objective,np.zeros(5),method='L-BFGS-B',bounds=[(-.8,.8)]*5,options={'maxiter':50,'gtol':1e-6})
 weights=np.exp(np.r_[opt.x,-sum(opt.x)])
 print('weights',weights,'objective',opt.fun,flush=True)
 out=[]
 for name,wei in [('induced',np.ones(6)),('diagonal_curvature_fit',weights)]:
  G0,Q0=gram(s0,wei);G1,Q1=gram(s1,wei)
  rows=[]
  for n,(a,b)in enumerate(zip(G0,G1)):
   for k in (0,6,96):
    tr,te,r=solve(a,b,k)
    assert min(np.linalg.eigvalsh(tr))>0 and min(np.linalg.eigvalsh(te))>0
    rows.append(dict(volume=('FS' if n==0 else 'Omega'),trial=k,trial_rank=r,train=describe(tr,V),heldout=describe(te,V)))
  out.append(dict(name=name,weights=wei.tolist(),curvature_train=Q0,curvature_heldout=Q1,rows=rows))
  print(name,Q0,Q1,flush=True)
 data=dict(derivative_residual=derivative_check(s0),modes=trial,accepted=[len(s0[0]),len(s1[0])],chart_samples_per_chart=1024,initial_curvature_objective=float(objective(np.zeros(5))),fitted_curvature_objective=float(opt.fun),controls=out)
 (PTH/'metric.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
