"""Correlated three-axis reference clock: exact chirality, low-spin obstruction, and counts."""
from pathlib import Path
from itertools import permutations,product
from fractions import Fraction as F
from math import comb,ceil,log,log1p
import numpy as np,json
from scipy.linalg import eigh
I=np.eye(2,dtype=complex)
PA=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
def op(i,a):
    X=[I]*3;X[i]=PA[a];return np.kron(np.kron(X[0],X[1]),X[2])
S=np.array([[op(i,a)for a in range(3)]for i in range(3)])
I8=np.eye(8,dtype=complex)
H0=sum(S[i,a]@S[j,a]for i,j in ((0,1),(1,2),(2,0))for a in range(3))/4
J=np.sum(S,axis=0)/2
J2=sum(A@A for A in J)
Pnum=15*I8-4*J2;P=Pnum/12
assert np.max(abs(P@P-P))<1e-15
def parity(p):return (-1)**sum(p[i]>p[j]for i in range(3)for j in range(i+1,3))
def triple(p,sign=(1,1,1)):
    return (I8+sign[0]*S[0,p[0]])@(I8+sign[1]*S[1,p[1]])@(I8+sign[2]*S[2,p[2]])/8
CHI=sum(parity(p)*S[0,p[0]]@S[1,p[1]]@S[2,p[2]] for p in permutations(range(3)))
assert np.max(abs(CHI@CHI-12*P))<1e-14
assert np.max(abs(CHI@H0-H0@CHI))<1e-14
# Exact Gaussian-integer matrix identity, clear all denominators:
N=sum(8*triple(p)for p in permutations(range(3)))
linear=6*I8+2*np.sum(S,axis=(0,1))
assert np.array_equal(Pnum@(N-linear)@Pnum,np.zeros((8,8),complex))
Ravg=N/48
def rho(beta,D,h,projected=False):
    H=H0+D*CHI-h*np.sum(J,axis=0)/np.sqrt(3)
    if projected:
        _,U=eigh(P);B=U[:,-4:]
        E,U=eigh(B.conj().T@H@B);U=B@U
    else:E,U=eigh(H)
    w=np.exp(-beta*(E-E.min()));w/=sum(w)
    return (U*w)@U.conj().T,E,w
def exp(R,A):return float(np.trace(R@A).real)
def partial(R,keep):
    A=R.reshape([2]*6)
    # trace dropped physical axes from high to low
    n=3
    for i in reversed([i for i in range(3)if i not in keep]):
        A=np.trace(A,axis1=i,axis2=i+n);n-=1
    return A.reshape(2**len(keep),2**len(keep))
def entropy(R):
    w=np.linalg.eigvalsh(R);p=w[w>1e-13]
    return float(-p@np.log(p))
def unpolarized(beta,D):
    r,E,w=rho(beta,D,0)
    rev,_,_=rho(beta,-D,0)
    kap=exp(r,CHI)/6
    Z=4*np.exp(-.75*beta)+4*np.exp(.75*beta)*np.cosh(2*np.sqrt(3)*beta*D)
    pred=-(4/np.sqrt(3))*np.exp(.75*beta)*np.sinh(2*np.sqrt(3)*beta*D)/Z
    assert abs(kap-pred)<1e-12
    probs=[]
    for s in product((-1,1),repeat=3):
        p=exp(r,triple((0,1,2),s));want=(1+kap*np.prod(s))/8
        assert abs(p-want)<1e-12;probs.append(p)
    marginal_error=max(np.max(abs(partial(r,keep)-partial(rev,keep)))for keep in ((0,),(1,),(2,),(0,1),(0,2),(1,2)))
    assert marginal_error<1e-12
    assert abs(entropy(r)-entropy(rev))<1e-12
    sym=exp(r,Ravg);assert abs(sym-1/8)<1e-12
    q=.5;f=4*probs[-1]/q;fr=4*exp(rev,triple((0,1,2)))/q
    return dict(beta=beta,D=D,kappa=kap,probs=probs,maximum_marginal_difference=float(marginal_error),global_entropy=entropy(r),reversed_entropy=entropy(rev),spatial_factor=f,reversed_spatial_factor=fr,symmetrized= sym)
def biased(beta,D,h,projected):
    r,E,w=rho(beta,D,h,projected)
    qvals=np.array([exp(r,(I8+S[i,a])/2)for i in range(3)for a in range(3)])
    q=qvals.mean();assert max(abs(qvals-q))<1e-12
    u=2*q-1
    v=exp(r,Ravg)
    pred=(3*q-1)/4
    if projected:assert abs(v-pred)<1e-12
    return dict(beta=beta,D=D,h=h,projected=projected,q=float(q),u=float(u),triple_sym=v,independent_triple=float(q**3),rank_half_prediction=float(pred),actual_spatial_factor=float(4*v/q),desired_spatial_factor=float(4*q*q),spatial_difference=float(4*v/q-4*q*q))
def counts(n,q):
    # Q counts the first reference's successes; conditional triples are Bin(Q,q²).
    Z=1-(1-q)**n;inv=sum(F(comb(n,k),k)*q**k*(1-q)**(n-k)for k in range(1,n+1))/Z
    v=q*q*(1-q*q)*inv
    p=1-q; N=ceil(log(.01)/log1p(-float(p)))
    return dict(n=n,q=str(q),mean_conditional=str(q*q),variance=float(v),reference_empty=float((1-q)**n),no_forward_tick=float(q**n),min_trials_for_one_forward_tick_99=N)
def main():
    U=[unpolarized(b,D)for b in (.3,1.,3.,8.)for D in (0.,.03,.15,.5)]
    B=[biased(b,D,h,p)for b in (2.,10.,30.)for D in (0.,.12)for h in (-.5,-.1,0.,.1,.5)for p in (False,True)]
    C=[counts(n,q)for n in (1,4,16,64,256)for q in (F(1,2),F(3,4),F(99,100),F(999,1000))]
    out=dict(unpolarized=U,biased=B,conditional_counts=C,exact_projected_operator_identity=True,
             scope='Supplied finite spin triangle and independent reference sampling; no exact stationary gravity metric derived, no hardware verification.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(len(U),len(B),len(C),'controls; example',U[-1],B[-1],C[-1])
if __name__=='__main__':main()
