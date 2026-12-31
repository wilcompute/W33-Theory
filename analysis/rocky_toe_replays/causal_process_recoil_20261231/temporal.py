import numpy as np, json
from fractions import Fraction
from itertools import product
from collections import Counter

def native(d):
    w=np.exp(2j*np.pi/3); q=np.exp(2j*np.pi/d)
    I=np.eye(d); I2=np.eye(d*d)
    S=I2.reshape(d,d,d*d).transpose(1,0,2).reshape(d*d,d*d)
    U=(I2+S)/2+w*(I2-S)/2
    X=np.roll(I,1,axis=0); Z=np.diag(q**np.arange(d))
    F=q**np.outer(np.arange(d),np.arange(d))/np.sqrt(d)
    P=np.diag(q**(np.arange(d)*(np.arange(d)-1)//2))
    G=[np.kron(g,h) for g,h in [(X,I),(Z,I),(F,I),(P,I),(I,X),(I,Z),(I,F),(I,P)]]
    return I2,S,U,G

exact=[]
for d in (3,5,7,11,13,17):
    I,S,U,G=native(d)
    W=U@G[0]@U.conj().T@G[0].conj().T
    assert np.max(abs(U@U@U-I))<1e-12
    assert abs(np.trace(W)-d*d/4)<1e-11
    exact.append({'d':d,'trace':str(Fraction(d*d,4)),'trace_abs_squared':str(Fraction(d**4,16))})

I,S,U,G=native(3)
W=[g@G[0]@g.conj().T@G[0].conj().T for g in [U,U.conj().T]]
phi=np.arccos(-1/8)
for v in W:
    assert max(abs(np.linalg.eigvalsh((v+v.conj().T)/2)-np.repeat([-1/8,1],[6,3])))<1e-12
    assert np.max(abs((v-I)@(v@v+v/4+I)))<1e-12
K=np.array([(v-v.conj().T)/(2j*np.sin(phi)) for v in W])
assert np.max(abs(K@K@K-K))<1e-12

# Irreducible adjoint orbit in both simultaneously controlled clock branches.
# This is an independent numerical Lie-space check of the analytic Goursat proof.
pairs=np.array([[g,g] for g in G]+[[U,U.conj().T]])
def realvec(A):
    return np.r_[A.real.ravel(),A.imag.ravel()]
basis=[]; mats=[]; levels=[]
def add(A):
    x=realvec(A)
    if basis:
        B=np.array(basis); x-=B.T@(B@x); x-=B.T@(B@x)
    n=np.linalg.norm(x)
    if n<1e-9:return False
    basis.append(x/n); mats.append(A)
    return True
add(K)
j=0
while j<len(mats):
    for gg in pairs:
        add(gg@mats[j]@gg.conj().transpose(0,2,1))
    j+=1
    if j==1 or len(basis)==160 or j%10==0: levels.append([j,len(basis)])
    if len(basis)==160:break
assert len(basis)==160
B=np.array(basis)
ortho=np.max(abs(B@B.T-np.eye(160)))
# Explicit local module mixing under partial SWAP for local Z.
A=U@G[1]@U.conj().T
AA=A.reshape(3,3,3,3)
a=np.trace(AA,axis1=1,axis2=3)/3
b=np.trace(AA,axis1=0,axis2=2)/3
joint=A-np.kron(a,np.eye(3))-np.kron(np.eye(3),b)
assert np.linalg.norm(joint)>1
# Adaptive witness search over finite words, no continuous controls.
rng=np.random.default_rng(90231)
Pminus=(I-S)/2
gates=np.concatenate([pairs,pairs.conj().transpose(0,1,3,2)])
# random-circuit prefix beam search, both branch minus-support overlaps are tested.
# Keep gate words, independently replay winners afterwards.
def witness(R,threshold):
    P=R@Pminus@R.conj().T
    init=np.zeros(9,complex); init[0]=1
    states=np.tile(init,(1,2,1)); words=np.zeros((1,0),np.int8)
    best=-1; bestw=None; bestp=None
    for depth in range(1,41):
        new=np.einsum('gbij,nbj->gnbi',gates,states,optimize=True).reshape(-1,2,9)
        scoreb=np.einsum('nbi,ij,nbj->nb',new.conj(),P,new,optimize=True).real
        score=np.min(scoreb,axis=1)
        # Round only to remove duplicate score configurations, keeping diversity.
        order=np.argsort(-score)
        if score[order[0]]>best:
            idx=order[0]; g,n=divmod(idx,len(states))
            best=float(score[idx]); bestw=np.r_[words[n],g].astype(int); bestp=scoreb[idx]
        if best>threshold:break
        # many equal phase-related states; prune by pair-component occupations and scores
        key=np.round(np.c_[scoreb,abs(new.reshape(-1,18))**2],7)
        _,uniq=np.unique(key,axis=0,return_index=True)
        idx=uniq[np.argsort(-score[uniq])[:420]]
        # diversity via 80 random surviving states
        if len(uniq)>500:
            idx=np.r_[idx,rng.choice(uniq,size=80,replace=False)]
        gi,ni=np.divmod(idx,len(states))
        words=np.c_[words[ni],gi].astype(np.int8); states=new[idx]
    vv=np.tile(init,(2,1))
    for g in bestw:vv=np.einsum('bij,bj->bi',gates[g],vv)
    replay=np.einsum('bi,ij,bj->b',vv.conj(),P,vv).real
    assert np.max(abs(replay-bestp))<1e-11
    return bestw.tolist(),replay.tolist()

tests=[]
for eta in [.5,.4,.35]:
    R0=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); R0,_=np.linalg.qr(R0)
    R=np.kron(R0,np.eye(3))
    # negative iff overlap > (1+2eta)/(6eta)
    threshold=(1+2*eta)/(6*eta)
    word,p=witness(R,threshold)
    vals=[(1+2*eta-6*eta*x)/9 for x in p]
    assert max(vals)<0, (eta,vals)
    tests.append({'eta':eta,'threshold':threshold,'overlaps':p,'formal_probabilities':vals,'word':word,'depth':len(word),
                  'rotation_real':R0.real.tolist(),'rotation_imag':R0.imag.tolist()})
print(json.dumps({'prime_trace_certificate':exact,'qutrit_eigenphase_cos':-1/8,'pair_adjoint_span':len(basis),
 'span_growth':levels,'basis_orthogonality_residual':float(ortho),'local_to_joint_frobenius':float(np.linalg.norm(joint)),
 'gate_alphabet':['X1','Z1','F1','P1','X2','Z2','F2','P2','exchange sign pair']+['inverse '+s for s in ['X1','Z1','F1','P1','X2','Z2','F2','P2','exchange sign pair']],
 'finite_word_witnesses':tests},indent=2))
