"""Four-probe frame-free temporal-memory witness. Python 3 + NumPy."""
from fractions import Fraction as Q
from math import comb, sqrt, cos, sin, pi, cosh, log
import json
import numpy as np

def ten_raw_moment(k):
    parity=1+(-1)**k
    poles=Q(parity,72)
    pole_ring=Q(5*parity,36*5**(k//2)) if k%2==0 else Q(0)
    # Sum x_+^k+x_-^k for x_±=(-1±2√2)/5: odd sqrt2 powers cancel.
    cross=Q(2*sum(comb(k,j)*(-1)**(k-j)*8**(j//2) for j in range(0,k+1,2)),5**k)
    rings=Q(25,288)*(1+2*Q(1,5)**k+Q(-3,5)**k+2*cross)
    return poles+pole_ring+rings

def ico_raw_moment(k):
    if k%2: return Q(0)
    return Q(1,6)*(1+5*Q(1,5)**(k//2))
delta=[ten_raw_moment(k)-ico_raw_moment(k) for k in range(9)]
assert delta==[Q(0)]*5+[Q(8,225),Q(-32,1875),Q(1624,28125),Q(-4352,140625)]

def poly(t):
    # q = normalized trace overlap of two proper Cartesian rotations
    A=t*(t+2)/3; B=2*(1-t*t)/3; C=(1-t)**2/3
    return np.array([A,B,C])
def exact_poly(t):
    A=t*(t+2)/3; B=2*(1-t*t)/3; C=(1-t)**2/3
    x=[Q(1)]
    for _ in range(4):
        y=[Q(0)]*(len(x)+2)
        for i,v in enumerate(x):
            for j,w in enumerate([A,B,C]):y[i+j]+=v*w
        x=y
    return x
rational=[]
for i in range(100):
    t=Q(i,100)
    p=exact_poly(t)
    assert p[6]<=3*p[5]/4 and p[8]<=p[7]/8
    contrast=sum(a*b for a,b in zip(p,delta))
    assert contrast>0
    rational.append(str(contrast))

phi=(1+sqrt(5))/2
ten=np.array([[0,0,1],[0,0,-1]]+[[2*cos(k*pi/2+(pi/4 if z<0 else 0))/sqrt(5),2*sin(k*pi/2+(pi/4 if z<0 else 0))/sqrt(5),z/sqrt(5)] for z in [1,-1] for k in range(4)])
ico=np.array([np.roll([0,a,b*phi],j) for a in [-1,1] for b in [-1,1] for j in range(3)]); ico=ico/np.linalg.norm(ico,axis=1)[:,None]
dodeca=np.array([np.roll([0,a/phi,b*phi],j) for a in [-1,1] for b in [-1,1] for j in range(3)]+[[a,b,c] for a in [-1,1] for b in [-1,1] for c in [-1,1]])
dodeca=dodeca/np.linalg.norm(dodeca,axis=1)[:,None]
designs=[("ten",ten,np.array([1/12]*2+[5/48]*8)),("icosa",ico,np.full(12,1/12)),("dodeca",dodeca,np.full(20,1/20))]
for name,n,w in designs:
    p=n@n.T
    for k in range(9):
        target=ten_raw_moment(k) if name=="ten" else ico_raw_moment(k)
        if name!="dodeca":assert abs(w@(p**k)@w-float(target))<1e-14
    for i in range(5):
      for j in range(5-i):
       for k in range(5-i-j):
        def df(x):
            return np.prod(list(range(x,0,-2)),dtype=float) if x>0 else 1
        target=0 if i%2 or j%2 or k%2 else df(i-1)*df(j-1)*df(k-1)/df(i+j+k+1)
        assert abs(w@(n[:,0]**i*n[:,1]**j*n[:,2]**k)-target)<1e-14

def rotations(n,t):
    C=np.zeros((len(n),3,3))
    C[:,0,1]=-n[:,2]; C[:,0,2]=n[:,1]; C[:,1,0]=n[:,2]
    C[:,1,2]=-n[:,0]; C[:,2,0]=-n[:,1]; C[:,2,1]=n[:,0]
    return t*np.eye(3)+(1-t)*n[:,:,None]*n[:,None,:]+sqrt(max(0,1-t*t))*C

# Direct Choi density calculation (Cartesian spin-1 representation).
def actual(n,w,t):
    R=rotations(n,t);I=np.eye(3).reshape(9)/sqrt(3)
    v=R.reshape(-1,9)/sqrt(3); pR=3/(4-t*t); pI=1-pR
    rho=pI*I[None,:,None]*I[None,None,:]+pR*v[:,:,None]*v[:,None,:]
    F=np.einsum("iab,jab->ij",rho,rho)
    p=n@n.T; q=np.polynomial.polynomial.polyval(p,poly(t))
    theory=pI*pI+2*pI*pR*((1+2*t)/3)**2+pR*pR*q*q
    assert np.max(np.abs(F-theory))<3e-14
    assert np.max(np.abs(R@R.transpose(0,2,1)-np.eye(3)))<3e-14
    ch=np.einsum("i,iab->ab",w,rho)
    # Independent check against original positive boosts (complex matrices).
    # B=cosh(eta)I-(cosh(eta)-1)nn^T + i sinh(eta)[n×]; t=0 limiting channel only.
    if t>0:
      c=1/t; s=sqrt(c*c-1)
      C=np.zeros((len(n),3,3))
      C[:,0,1]=-n[:,2]; C[:,0,2]=n[:,1]; C[:,1,0]=n[:,2]; C[:,1,2]=-n[:,0]; C[:,2,0]=-n[:,1]; C[:,2,1]=n[:,0]
      B=c*np.eye(3)-(c-1)*n[:,:,None]*n[:,None,:]+1j*s*C
      vb=B.reshape(-1,9)/sqrt(4*c*c-1)
      cb=np.einsum("i,ia,ib->ab",w,vb,vb.conj())
      assert np.max(np.abs(ch-cb))<2e-14
    conditional=F@w
    base=float(w@F@w)
    assert np.max(np.abs(conditional-base))<3e-14
    both=float(w@(F*F)@w)
    # all refresh masks; explicit contraction of enumerated hidden directions
    fresh=fresh_cov=float(np.einsum("i,j,k,l,ij,kl",w,w,w,w,F,F,optimize=True))
    a_only=float(np.einsum("i,j,k,ij,ik",w,w,w,F,F,optimize=True))
    b_only=float(np.einsum("i,j,k,ij,kj",w,w,w,F,F,optimize=True))
    assert max(abs(x-base**2) for x in (fresh,a_only,b_only))<3e-14
    return F,ch,dict(mean=base,both_frozen=both,variance=both-base**2,fresh=fresh,a_only=a_only,b_only=b_only)
rng=np.random.default_rng(2409)
results=[];rotation_checks=0;pair_checks=0;mask_checks=0;channel_checks=0;memory_checks=0
for eta in [.05,.2,.5,1,1.5,2,3,5,10,100]:
    t=1/cosh(eta)
    # avoid numerical zero-strength covariance issue; robust polynomial positivity by exact rational proof.
    row={};ch0=None
    a=poly(t);p=np.polynomial.polynomial.polypow(a,4)
    pred=float(sum(a*float(b) for a,b in zip(p,delta))*(3/(4-t*t))**4)
    for name,n,w in designs:
      F,ch,stats=actual(n,w,t);pair_checks+=len(n)**2; mask_checks+=len(n)**4+2*len(n)**3+len(n)**2
      if ch0 is None:ch0=ch
      else:
        assert np.max(np.abs(ch-ch0))<2e-14
        channel_checks+=81
      row[name]=stats
      # rotate common latent frame globally; no absolute direction is required
      for i in range(4):
        M=rng.normal(size=(3,3));O,_=np.linalg.qr(M);O[:,0]*=np.linalg.det(O)
        F2,_,z=actual(n@O.T,w,t)
        assert np.max(np.abs(F2-F))<3e-14
        rotation_checks+=len(n)**2
      # exact mixed memory persistence and empirical ratio from algebraic expectation
      vals={}
      for r in [.2,.5,.8,.95,1.0]:
        y=[]
        for s1,s2 in [(1,1),(2,1),(2,2),(3,2),(5,4)]:
          alpha,beta=r**s1,r**s2
          actual_mix=(1-alpha)*(1-beta)*stats["fresh"]+alpha*(1-beta)*stats["a_only"]+(1-alpha)*beta*stats["b_only"]+alpha*beta*stats["both_frozen"]
          target=stats["mean"]**2+alpha*beta*stats["variance"]
          assert abs(actual_mix-target)<3e-14
          y.append(target)
          memory_checks+=1
        vals[str(r)]=y
      row[name]["persistence"]=vals
    contrast=row["ten"]["both_frozen"]-row["icosa"]["both_frozen"]
    assert abs(contrast-pred)<3e-14
    results.append(dict(eta=eta,t=t,contrast=contrast,prediction=pred,stats=row))
# Finite parity contrast exact at maximum spin rotation (t=0, eta infinite).
p=exact_poly(Q(0));contr=sum(a*b for a,b in zip(p,delta));masked=Q(3,4)**4*contr
assert masked==Q(283,62500)
print(json.dumps(dict(raw_moment_delta=list(map(str,delta)),rational_positivity_checks=len(rational),strong_rotation_contrast=str(contr),strong_hidden_coin_contrast=str(masked),strong_sample_upper_95=int(8*log(20)/float(masked)**2)+1,results=results,checks=dict(pair=pair_checks,common_frame_pairs=rotation_checks,explicit_refresh_weight_terms=mask_checks,choi_entries=channel_checks,memory=memory_checks)),indent=2))
