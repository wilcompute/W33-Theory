"""Classical redundancy on nondestructive photonic syndrome readout:
compare optimized four bits, five-bit parity rejection, seven-bit
Hamming correction. Cavity model and noise assumptions as prior pass."""
import itertools as it,numpy as np
from numpy.polynomial.hermite import hermgauss
from toe_20261211_photon240_cavity_qnd_feedback import S,zero,labels,evolve
# Preserve 15 outcome label order expected by evolve. Prioritize no
# error and the four single-step errors, then diagonal errors.
priority=sorted(range(15),key=lambda j:(sum(abs(x) for x in S[j]),abs(S[j][1]),S[j]))
assert priority[0]==zero
words4=list(it.product(range(2),repeat=4))
def encode(msg,kind):
 if kind=='raw4':return msg
 if kind=='parity5':return msg+(sum(msg)%2,)
 a,b,c,d=msg
 # Hamming(7,4): parity check columns binary1..7.
 return ((a+b+d)%2,(a+c+d)%2,a,(b+c+d)%2,b,c,d)
def code(kind):
 W=sorted([encode(m,kind) for m in words4],key=lambda w:(sum(w),w))
 N=len(W[0]);W=np.array(W,int)
 if kind!='raw4':
  ds=[sum(a!=b) for a,b in it.combinations(W,2)]
  assert min(ds)==(2 if kind=='parity5' else 3)
 assigned={s:w for s,w in zip(priority,W[:15])};out=np.array(list(it.product(range(2),repeat=N)))
 # For Hamming nearest unique (perfect), for parity accept exact
 # codeword only, raw likewise; unused 16th codeword rejected.
 D=np.full(len(out),15)
 for k,q in enumerate(out):
  dis=np.sum(W!=q,axis=1);j=np.argmin(dis)
  if dis[j]<=int(kind=='hamming7') and j<15:D[k]=labels.index(priority[j])
 return assigned,out,D
def channel(C,esc,bw,kind,gamma=.1,deph=.001):
 x,w=hermgauss(48);delta=np.sqrt(2)*bw*x;w=w/np.sqrt(np.pi)
 r0=1-esc/(.5-1j*delta);r1=1-esc/(.5-1j*delta+C*gamma/4/(gamma/2-1j*delta))
 U=np.stack([abs((r0+r1)/2)**2,abs((r0-r1)/2)**2],axis=1)
 U=(1-deph)*U+deph*U[:,::-1]
 V=np.tile([1-deph,deph],(len(w),1))
 A,out,D=code(kind);P=np.zeros((16,15))
 for s,q in A.items():
  z=[U if k else V for k in q]
  prob=np.ones((len(out),len(w)))
  for i,Z in enumerate(z):prob*=Z[:,out[:,i]].T
  np.add.at(P[:,s],D,prob@w)
 assert np.all(P.sum(0)<=1+1e-12)
 return P
# In ideal monochromatic no loss limit, all codes decode perfectly.
for kind in ['raw4','parity5','hamming7']:
 P=channel(1e12,1,0,kind,deph=0)
 assert np.allclose(evolve(P,32),(1,1),atol=1e-8)
for C in [100,300,1000]:
 for kind in ['raw4','parity5','hamming7']:
  P=channel(C,.995,.02,kind)
  for n in [32,128]:
   s,f=evolve(P,n)
   print('C',C,'code',kind,'cycles',n,'survival',s,'conditional fidelity',f,'joint survive and logical identity',s*f)
print('PASS redundant readout comparison; extra interactions trade loss for classical syndrome error correction, no measured device')
