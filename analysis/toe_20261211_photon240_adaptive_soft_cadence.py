"""Adaptive lossy cavity syndrome readout: two-step Bayes query policy,
soft decoding, periodic recovery cadence, persistent spectral detuning.
Only a supplied scattering/noise model; no device demonstration."""
import itertools as it,numpy as np
from numpy.polynomial.hermite import hermgauss
S=list(it.product(range(-2,3),range(-1,2)));zero=S.index((0,0));labels=[zero]+[i for i in range(15) if i!=zero]
priority=sorted(range(15),key=lambda j:(sum(abs(x) for x in S[j]),abs(S[j][1]),S[j]))
prior=np.zeros(15);prior[zero]=.75
for a,b,p in [(-1,0,.1),(1,0,.1),(0,-1,.025),(0,1,.025)]:prior[S.index((a,b))]=p
prior=.99*prior+.01/15
codes=np.array(list(it.product(range(2),repeat=4)));words=sorted(codes.tolist(),key=lambda w:(sum(w),w));A=np.zeros((15,4),int)
for s,w in zip(priority,words[:15]):A[s]=w
queries={tuple((A@np.array(w))%2) for w in codes[1:]};queries|={tuple(1-np.array(q)) for q in list(queries)};queries|={tuple(int(i==j) for i in range(15)) for j in range(15)}
Q=np.array(sorted(queries));assert len(Q)>30
x,w=hermgauss(24);w/=np.sqrt(np.pi)
def model(C,bw,esc=.995,gamma=.1,deph=.001):
 d=np.sqrt(2)*bw*x;r0=1-esc/(.5-1j*d);r1=1-esc/(.5-1j*d+C*gamma/4/(gamma/2-1j*d))
 U=np.stack([abs((r0+r1)/2)**2,abs((r0-r1)/2)**2],axis=0);U=(1-deph)*U+deph*U[::-1]
 V=np.tile(np.array([1-deph,deph])[:,None],(1,len(w)))
 assert np.max(U.sum(0))<=1+1e-12
 return U,V
def channels(C,bw,depth=6,threshold=0):
 U,V=model(C,bw);L=np.where(Q[:,None,:,None],U[None,:,None,:],V[None,:,None,:])
 P=np.zeros((16,15,len(w)));M=P.copy()
 for row,bits in enumerate(codes):
  v=np.ones((15,len(w)))
  for i,b in enumerate(bits):v*=np.where(A[:,i,None],U[b],V[b])
  q=next((labels.index(s) for s in range(15) if np.array_equal(A[s],bits)),15)
  P[q]+=v
  q=labels.index(np.argmax(prior*(v@w)));M[q]+=v
 T=np.zeros_like(P);leaves=[]
 def walk(v,n,history):
  post=prior*(v@w);val=post.max();z=post.argmax()
  if n:
   # two-step lookahead, stop option. Weighted unnormalized
   # posterior incorporates loss; no assumed global optimality.
   V1=L*v[None,None,:,:]
   pp=np.einsum('qbsf,f,s->qbs',V1,w,prior)
   scores=pp.max(2)
   if n>=2:
    for i in range(len(Q)):
     for b in range(2):
      P2=np.einsum('qcsf,sf,f,s->qcs',L,V1[i,b],w,prior,optimize=True)
      scores[i,b]=max(scores[i,b],P2.max(2).sum(1).max())
   j=np.argmax(scores.sum(1));score=scores[j].sum()
   if score>val+1e-12:
    for b in range(2):walk(V1[j,b],n-1,history+[(j,b)])
    return
  q=labels.index(z) if val>=threshold*post.sum() else 15
  T[q]+=v;leaves.append((history,z))
 walk(np.ones((15,len(w))),depth,[])
 assert np.all(T.sum(0)<=1+1e-12)
 return P,M,T,leaves
def evolve(P,n,preserve,interval=1):
 # Persistent detuning: exact probability calculation for diagonal
 # frequency scattering, no frequency mixing, tracing final spectrum.
 # Reset variant redraws initial frequency distribution each cycle.
 if preserve:D=np.zeros((len(w),80,48));D[:,0,0]=w;Q0=P.transpose(2,0,1)
 else:D=np.zeros((1,80,48));D[:,0,0]=1;Q0=(P@w)[None,:,:]
 synd=np.array([S.index((((a+2)%5)-2,((b+1)%3)-1)) for a,b in it.product(range(80),range(48))]).reshape(80,48)
 logical=np.array([((a-S[s][0])%80==0 and (b-S[s][1])%48==0) for a,b,s in [(a,b,synd[a,b]) for a,b in it.product(range(80),range(48))]]).reshape(80,48)
 prob=Q0[:,:15,synd]
 for i in range(n):
  N=.75*D+.1*(np.roll(D,1,1)+np.roll(D,-1,1))+.025*(np.roll(D,1,2)+np.roll(D,-1,2))
  if (i+1)%interval:
   D=N;continue
  D=np.zeros_like(N)
  for row,s in enumerate(labels):
   a,b=S[s];D+=np.roll(N*prob[:,row],(-a,-b),axis=(1,2))
 # Fidelity is logical identity AFTER an ideal final syndrome trace/
 # correction. It is not the probability of residual syndrome zero.
 return D.sum(),D[:,logical].sum()/D.sum()
I=np.zeros((16,15,len(w)))
for row,s in enumerate(labels):I[row,s]=1
assert np.allclose(evolve(I,32,True),(1,1))
for C,bw in [(100,.02),(1000,.02),(100,.1)]:
 P,M,T,L=channels(C,bw);print('case',C,bw,'adaptive leaves',len(L),'maxdepth',max(len(h) for h,z in L))
 for name,V in [('raw',P),('MAP',M),('adapt',T)]:
  a,b=evolve(V,32,False);c,d=evolve(V,32,True)
  print(name,'32 cycles reset',a,b,a*b,'persistent',c,d,c*d,flush=True)
  if name=='MAP':continue
  scores=[]
  for interval in [1,2,4,8,16,32,64,128]:
   s,f=evolve(V,128,False,interval);scores.append((s*f,interval,s,f))
  best=max(scores);print(name,'128 interval scores',[(x[1],round(x[0],9)) for x in scores],'best',best,flush=True)
  s,f=evolve(V,128,True,best[1]);print(name,'best persistent',best[1],s,f,s*f,flush=True)
print('PASS adaptive and cadence comparison, spectral persistence control; no globally optimal or hardware fault-tolerant claim')
