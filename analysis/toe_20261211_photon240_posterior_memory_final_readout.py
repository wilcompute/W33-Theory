"""Posterior-memory decoding for 240-mode Weyl recovery with persistent
spectral detuning and counted final readout. Sequential importance
sampling of accepted measurement histories; all conditional hidden
state posteriors exact on the 80x48 torus and discrete quadrature.
No hardware or global optimal-control claim."""
import numpy as np,itertools as it
from numpy.polynomial.hermite import hermgauss
S=list(it.product(range(5),range(3)))
ctr=lambda x,m:(x+m//2)%m-m//2
Axy=np.array([(ctr(a,5),ctr(b,3)) for a,b in S])
priority=sorted(range(15),key=lambda j:(sum(abs(Axy[j])),abs(Axy[j,1]),tuple(Axy[j])))
words=np.array(sorted(it.product(range(2),repeat=4),key=lambda x:(sum(x),x)))
fixed=np.zeros((15,4),int);fixed[priority]=words[:15]
prior=np.ones(15)*(.01/15)
for a,b,p in [(0,0,.75),(1,0,.1),(-1,0,.1),(0,1,.025),(0,-1,.025)]:prior[(a%5)*3+b%3]+=.99*p
# Reflections depend on absolute detuning, so use positive half of
# even Gauss-Hermite nodes, double weights.
x,w=hermgauss(12);x=x[6:];w=w[6:]*2/np.sqrt(np.pi)
assert abs(sum(w)-1)<1e-13
idx=(np.arange(80)[:,None]%5)*3+np.arange(48)[None,:]%3
def model(C,bw,escape=.995,gamma=.1,flip=.001):
 d=np.sqrt(2)*bw*x;r0=1-escape/(.5-1j*d);r1=1-escape/(.5-1j*d+C*gamma/4/(gamma/2-1j*d))
 U=np.stack([abs((r0+r1)/2)**2,abs((r0-r1)/2)**2]);U=(1-flip)*U+flip*U[::-1]
 V=np.tile(np.array([1-flip,flip])[:,None],(1,len(w)))
 return U,V
def noise(D):
 return .75*D+.1*(np.roll(D,1,-2)+np.roll(D,-1,-2))+.025*(np.roll(D,1,-1)+np.roll(D,-1,-1))
def syndrome(D):
 return D.reshape(*D.shape[:-2],16,5,16,3).sum(axis=(-4,-2)).reshape(*D.shape[:-2],15)
def probs(U,V,mask,bit):
 return np.where(mask[:,None,:],U[bit][None,:,None],V[bit][None,:,None])
def static_channel(U,V):
 P=[]
 for bits in it.product(range(2),repeat=4):
  L=np.ones((len(w),15))
  for k,b in enumerate(bits):L*=probs(U,V,fixed[None,:,k].astype(bool),b)[0]
  P.append(L)
 P=np.array(P)
 dec=np.argmax(np.einsum('ofs,f,s->os',P,w,prior),axis=1)
 return P,dec
def exact_baseline(C,bw,n):
 U,V=model(C,bw);P,dec=static_channel(U,V)
 D=np.zeros((len(w),80,48));D[:,0,0]=w
 for _ in range(n):
  N=noise(D);D=np.zeros_like(D)
  for o,s in enumerate(dec):
   a,b=Axy[s];D+=np.roll(N*P[o][:,idx],(-a,-b),axis=(-2,-1))
 return D.sum(),D[:,0,0].sum()
def sample(C,bw,n,B,seed,mode,threshold=.997):
 rng=np.random.default_rng(seed);U,V=model(C,bw);F=len(w)
 D=np.zeros((B,F,80,48));D[:,:,0,0]=w;weight=np.ones(B);readouts=np.zeros(B)
 br=np.arange(B)
 for step in range(n):
  D=noise(D);post=syndrome(D);assert np.allclose(post.sum((1,2)),1)
  code=np.broadcast_to(fixed,(B,15,4)).copy()
  if mode=='adaptive':
   order=np.argsort(-post.sum(1),axis=1,kind='stable')
   code[br[:,None],order]=words[:15]
  likelihood=np.ones_like(post);used=np.zeros((B,4),bool);active=np.ones(B,bool)
  # Choose bit maximizing one-step posterior correctness, with
  # actual probability loss. At intermediate rounds allow stopping;
  # final round read all four bits to count explicit final readout.
  for j in range(4):
   if mode=='adaptive':
    score=np.zeros((B,4))
    for k in range(4):
     mask=code[:,:,k].astype(bool)
     score[:,k]=sum((post*probs(U,V,mask,b)).sum(1).max(1) for b in [0,1])
    score[used]=-1;k=score.argmax(1)
    if j and step<n-1:active&=(post.sum(1).max(1)<threshold)
   else:k=np.full(B,j)
   used[br,k]=True;mask=code[br[:,None],np.arange(15)[None,:],k[:,None]].astype(bool)
   L0,L1=[probs(U,V,mask,b) for b in (0,1)]
   q0=(post*L0).sum((1,2));q1=(post*L1).sum((1,2));sv=q0+q1
   bit=rng.random(B)>=q0/sv;L=np.where(bit[:,None,None],L1,L0)
   L[~active]=1;weight*=np.where(active,sv,1);readouts+=active
   post*=L;post/=post.sum((1,2),keepdims=True);likelihood*=L
  D*=likelihood[:,:,idx];D/=D.sum((1,2,3),keepdims=True)
  assert np.allclose(syndrome(D),post,atol=1e-10)
  # Final MAP full Weyl displacement, not just nearest syndrome,
  # after actual 4-bit measurement. Static baseline uses its usual
  # prior-only decoder, even on final step.
  if mode=='static':
   s=np.einsum('bfs,f,s->bs',likelihood,w,prior).argmax(1);a,b=Axy[s].T
  elif step==n-1:
   z=D.sum(1).reshape(B,-1).argmax(1);a,b=z//48,z%48
  else:
   s=post.sum(1).argmax(1);a,b=Axy[s].T
  # Physically shift by chosen correction (ideal Weyl operations).
  D=np.take_along_axis(D,((np.arange(80)[None,:]+a[:,None])%80)[:,None,:,None],axis=2)
  D=np.take_along_axis(D,((np.arange(48)[None,:]+b[:,None])%48)[:,None,None,:],axis=3)
  assert np.allclose(D.sum((1,2,3)),1)
 score=weight*D[:,:,0,0].sum(1)
 return dict(survival=float(weight.mean()),joint=float(score.mean()),conditional=float(score.sum()/weight.sum()),se=float(score.std(ddof=1)/np.sqrt(B)),queries=float(readouts.mean()/n))
# Common noise/model, 192 histories each. Independent seeds across
# methods; statistical errors reported rather than overinterpreting.
if __name__=='__main__':
 for C,bw,n in [(100,.02,32),(1000,.02,32),(100,.1,64)]:
  ex=exact_baseline(C,bw,n);print('case',C,bw,n,'exact static survival/joint',ex,flush=True)
  for j,mode in enumerate(['static','memory','adaptive']):
   ans=sample(C,bw,n,192,1211+j,mode)
   if mode=='static':assert abs(ans['joint']-ex[1])<5*ans['se']+1e-5
   print(mode,ans,flush=True)
 print('PASS posterior memory, dynamic routing and explicit final readout; no spectral-reset or free ideal final syndrome assumption')
