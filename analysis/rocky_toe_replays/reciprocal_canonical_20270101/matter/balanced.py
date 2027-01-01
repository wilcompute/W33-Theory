"""Finite Bergman/T-operator approximations on actual monad V(k).
Small levels, no convergence to true HYM claimed."""
import metric as m
from metric import np,it,json,Path,PTH
from scipy.linalg import null_space
from scipy.optimize import brentq
def mons(d,n=5):
 if n==1:yield (d,);return
 for i in range(d+1):
  for x in mons(d-i,n-1):yield (i,)+x
def red(v):
 if v[-1]<5:return [(v,1)]
 a=list(v);a[-1]-=5
 return [(tuple(a[i]+(5 if i==j else 0)for i in range(5)),-1)for j in range(4)]
def sections(k):
 B=[v for v in mons(k+1)if v[-1]<5];C=[v for v in mons(k+2)if v[-1]<5];loc={v:i for i,v in enumerate(C)}
 N=np.zeros((3*len(C),6*len(B)))
 for j in range(6):
  for l,v in enumerate(B):
   for i in range(3):
    z=m.ix[i,j];p=tuple(v[a]+(a==z)for a in range(5))
    for q,s in red(p):N[i*len(C)+loc[q],j*len(B)+l]+=m.A[i,j]*s
 # Exact Z5 character blocks (section action on monomial is fiber char minus degree weight).
 weights_B=np.array([(m.bc[j]-sum(i*v[i]for i in range(5)))%5 for j in range(6)for v in B])
 weights_C=np.array([(m.cc[j]-sum(i*v[i]for i in range(5)))%5 for j in range(3)for v in C])
 assert all(weights_C[i]==weights_B[j]for i,j in zip(*np.where(N)))
 mats=[];chars=[];modranks=[]
 for char in range(5):
  ii=np.where(weights_C==char)[0];jj=np.where(weights_B==char)[0];M=N[np.ix_(ii,jj)]
  # modular rank sanity check, independent exact arithmetic over GF101
  R=M.astype(np.int64)%101;l=0
  for q in range(R.shape[1]):
   piv=next((i for i in range(l,R.shape[0])if R[i,q]),None)
   if piv is None:continue
   R[[l,piv]]=R[[piv,l]];R[l]=R[l]*pow(int(R[l,q]),-1,101)%101
   R[l+1:]=(R[l+1:]-R[l+1:,q,None]*R[l])%101;l+=1
   if l==R.shape[0]:break
  S1=null_space(M);assert S1.shape[1]==len(jj)-l
  S2=np.zeros((N.shape[1],S1.shape[1]));S2[jj]=S1;mats.append(S2);chars.extend([char]*S1.shape[1]);modranks.append(l)
 S=np.concatenate(mats,axis=1);return B,S.reshape(6,len(B),-1),float(np.linalg.norm(N@S)),np.array(chars),modranks

def frame_eval(k,samp,B,S):
 z,J,s,G,WO,WF=samp
 f,df,R,P,L,Gi,cur=m.geom(z,J,s,G,np.ones(6))
 w,U=np.linalg.eigh(P);U=U[:,:,-3:]
 pol=np.prod(z[:,None,:]**np.array(B)[None,:,:],axis=-1)
 E=np.einsum('nac,nb,abf->ncf',U.conj(),pol,S,optimize=True)
 assert np.max(abs(f@np.einsum('nac,ncf->naf',U,E)))<1e-7
 # projecting exact kernel sections only removes roundoff; test rank.
 w=np.linalg.eigvalsh(E@E.conj().transpose(0,2,1));assert w.min()>1e-11
 return U,E,float(w.min())
def whiten(E,WO,chars):
 H=np.einsum('nca,ncb,n->ab',E.conj(),E,WO,optimize=True)/WO.sum();H*=chars[:,None]==chars[None,:]
 change=np.zeros(H.shape,complex)
 for c in range(5):
  ii=np.where(chars==c)[0];w,Q=np.linalg.eigh(H[np.ix_(ii,ii)]);assert w.min()>1e-12;change[np.ix_(ii,ii)]=Q/np.sqrt(w)[None,:]
 return E@change,change
def titer(E,WO,chars,steps=30,initial=None):
 n=E.shape[-1];H=np.eye(n) if initial is None else initial.copy();rows=[]
 for k in range(steps+1):
  Hinv=np.linalg.inv(H);K=E@Hinv@E.conj().transpose(0,2,1);Ki=np.linalg.inv(K)
  T=np.einsum('nca,ncd,ndb,n->ab',E.conj(),Ki,E,WO,optimize=True)/WO.sum()*n/3
  T*=chars[:,None]==chars[None,:]
  # invariant residual: tr H^-1(T-H) is zero; normalized Hilbert-Schmidt.
  w,Q=np.linalg.eigh(H);Hi=(Q/np.sqrt(w)[None,:])@Q.conj().T
  residual=np.linalg.norm(Hi@T@Hi-np.eye(n))/np.sqrt(n)
  rows.append(float(residual))
  if k<steps:
   H=(H+T)/2;H*=n/np.trace(H).real
 return H,rows
def cy_metric(samp):
 z,J,s,G,WO,WF=samp
 pairs=list(it.combinations_with_replacement(range(5),2));a,b=map(np.array,zip(*pairs))
 p=z[:,a]*z[:,b];dp=J[:,a,:]*z[:,b,None]+z[:,a,None]*J[:,b,:]
 same=np.array([i==j for i,j in pairs]);n1=(abs(p[:,same])**2).sum(1);n2=(abs(p[:,~same])**2).sum(1)
 r=brentq(lambda l: WO@(np.exp(l)*n1/(np.exp(l)*n1+n2))/WO.sum()-1/3,-8,8)
 return float(r)
def use_cy(samp,r):
 z,J,s,G,WO,WF=samp
 pairs=list(it.combinations_with_replacement(range(5),2));a,b=map(np.array,zip(*pairs))
 p=z[:,a]*z[:,b];dp=J[:,a,:]*z[:,b,None]+z[:,a,None]*J[:,b,:]
 w=np.exp(r)**np.array([i==j for i,j in pairs])
 κ=(abs(p)**2*w).sum(1)
 d1=np.einsum('na,nai,a->ni',p.conj(),dp,w,optimize=True)
 d2=np.einsum('nai,naj,a->nij',dp.conj(),dp,w,optimize=True)
 G=(d2/κ[:,None,None]-d1[:,:,None].conj()*d1[:,None,:]/κ[:,None,None]**2)/2
 assert np.linalg.eigvalsh(G).min()>0
 return z,J,s,G,WO,np.linalg.det(G).real
def gram_bal(samp,U,E,H,k):
 z,J,s,G,WO,WF=samp;Hi=np.linalg.inv(H);out=np.zeros((99,99),complex)
 for i in range(0,len(z),128):
  sl=slice(i,i+128);d,_=m.features(z[sl],J[sl],s[sl],G[sl],np.ones(6));d=d.reshape(-1,6,3,99)
  d=np.einsum('nac,najb->ncjb',U[sl].conj(),d,optimize=True)
  K=E[sl]@Hi@E[sl].conj().transpose(0,2,1);f=m.A[None,:,:]*z[sl][:,m.ix];detf=np.linalg.det(f@f.conj().transpose(0,2,1)).real
  scale=(np.linalg.det(K).real/detf)**(1/3);Ki=np.linalg.inv(K)*(s[sl]*scale)[:,None,None]
  assert np.max(abs(np.linalg.det(Ki).real*detf/s[sl]**3-1))<1e-9
  w,Q=np.linalg.eigh(Ki);Z=(Q*np.sqrt(w)[:,None,:]).conj().transpose(0,2,1)
  d=np.einsum('nca,najb->ncjb',Z,d,optimize=True)
  M=(d*np.sqrt(WO[sl])[:,None,None,None]).reshape(-1,99);out+=M.conj().T@M
 return out/WO.sum()
def curvature(samp,B,S,H,cap=420):
 # Determinant-normalized tracefree mean curvature from local holomorphic free rows.
 z,J,s,G,WO,WF=samp;idx=np.random.default_rng(13).choice(len(z),size=min(cap,len(z)),replace=False);z=z[idx];J=J[idx];G=G[idx];WO=WO[idx]
 powers=np.array(B);pol=np.prod(z[:,None,:]**powers[None,:,:],axis=-1)
 deriv=[]
 for a in range(5):
  pp=powers.copy();pp[:,a]=np.maximum(pp[:,a]-1,0)
  deriv.append(np.prod(z[:,None,:]**pp[None,:,:],axis=-1)*powers[None,:,a])
 dp=np.einsum('anb,nai->nbi',np.array(deriv),J,optimize=True)
 F=m.A[None,:,:]*z[:,m.ix];comb=list(it.combinations(range(6),3));maj=np.array([np.abs(np.linalg.det(F[:,:,p]))for p in comb]).argmax(0)
 free=np.array([[i for i in range(6)if i not in comb[j]]for j in maj])
 E=np.einsum('nb,ncbf->ncf',pol,S[free],optimize=True)
 Ei=np.einsum('nbi,ncbf->ncfi',dp,S[free],optimize=True)
 Hi=np.linalg.inv(H);K=E@Hi@E.conj().transpose(0,2,1);Ki=np.linalg.inv(K)
 # horizontal residual derivative: Ei - Ei H^-1 E† K^-1 E
 Hproj=Hi-Hi@E.conj().transpose(0,2,1)@Ki@E@Hi
 C=np.einsum('ncfi,nfg,ndgj,nij->ncd',Ei,Hproj,Ei.conj(),np.linalg.inv(G),optimize=True)
 w,Q=np.linalg.eigh(Ki);U=(Q*np.sqrt(w)[:,None,:])@Q.conj().transpose(0,2,1)
 C=U@C@U;C-=np.trace(C,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3
 return float(np.sqrt(WO@np.sum(abs(C)**2,axis=(1,2))/WO.sum()))
def main():
 raw=json.loads((PTH/'tensor.json').read_text());y={m.literal_eval(k):float(m.Fraction(v))for k,v in raw.items()}
 Y=np.array([[[y[tuple(sorted((i,j,k)))]for i in range(3)]for j in range(3)]for k in range(3)])
 w,V=np.linalg.eig(np.linalg.solve(Y[0],Y[1]));V=V[:,np.argsort(w)]
 s0=m.samples(9,12);s1=m.samples(9,31);r=cy_metric(s0);s0=use_cy(s0,r);s1=use_cy(s1,r)
 out=[]
 for k in (3,4):
  B,S,res,chars,modranks=sections(k);print('sections',k,S.shape[-1],res,flush=True)
  U,E,mi=frame_eval(k,s0,B,S);U1,E1,mi1=frame_eval(k,s1,B,S)
  E,change=whiten(E,s0[4],chars);E1=E1@change
  H,rows=titer(E,s0[4],chars,steps=30)
  _,held=titer(E1,s1[4],chars,steps=0,initial=H)
  print('T',k,rows[0],rows[-1],flush=True)
  G0=gram_bal(s0,U,E,H,k);G1=gram_bal(s1,U1,E1,H,k);d=[]
  for q in (0,6,96):
   tr,te,rank=m.solve(G0,G1,q);assert min(np.linalg.eigvalsh(tr))>0 and min(np.linalg.eigvalsh(te))>0
   d.append(dict(trial=q,rank=rank,train=m.describe(tr,V),heldout=m.describe(te,V)))
  out.append(dict(k=k,sections=S.shape[-1],section_residual=res,character_modular_rank=modranks,character_section_dims=[int(sum(chars==c))for c in range(5)],eval_min=[mi,mi1],T_residuals=rows,T_heldout_residual=held[0],HYM_tracefree_rms=curvature(s1,B,S@change,H),metrics=d))
  print('metric',k,d[-1]['heldout']['idempotent_correlations'],flush=True)
 (PTH/'balanced.json').write_text(json.dumps(dict(O2_log_square_cross=r,Omega_volume_metric=True,controls=out),indent=2)+'\n')
if __name__=='__main__':main()
