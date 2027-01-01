"""Two-particle three-family chiral erasure code, exact local checks."""
from itertools import product,permutations,combinations
from pathlib import Path
import json
import numpy as np
words=list(product(range(3),repeat=3));idx={x:i for i,x in enumerate(words)}
V=np.zeros((27,2))
for j in (1,2):
    for a in range(3):V[idx[(a,(a+j)%3,(a+2*j)%3)],j-1]=1/np.sqrt(3)
assert np.allclose(V.T@V,np.eye(2))
support=np.where(np.linalg.norm(V,axis=1)>0)[0]
assert len(support)==6 and all(sum(x!=0 for x in words[i])==2 for i in support)
I=np.eye(2);checks=0;maxres=0;recovery={}
for lost in range(3):
    keep=[i for i in range(3) if i!=lost]
    # Kraus for erasure of local qutrit. Decode remaining two labels
    # into logical j and lost-symbol syndrome; map is a permutation of 9 labels.
    R=np.zeros((9,9))
    for x,y in product(range(3),repeat=2):
        j=((y-x)*pow(keep[1]-keep[0],-1,3))%3
        a=(x-j*keep[0])%3
        # logical j is stored first
        R[3*j+(a+j*lost)%3,3*x+y]=1
    assert np.array_equal(R.T@R,np.eye(9))
    Ks=[]
    for z in range(3):
        A=np.zeros((9,27))
        for i,x in enumerate(words):
            if x[lost]==z:A[3*x[keep[0]]+x[keep[1]],i]=1
        Ks.append(A@V)
    for a,b in product(range(3),repeat=2):
        err=Ks[a].T@Ks[b]-(I/3 if a==b else np.zeros((2,2)))
        maxres=max(maxres,float(np.max(np.abs(err))));checks+=1
    # Direct Choi recovery with discarded syndrome; j=1,2 logical.
    Es=[]
    for K in Ks:
        W=(R@K).reshape(3,3,2)
        for a in range(3):Es.append(W[1:,a,:])
    F=sum(abs(np.trace(E))**2 for E in Es)/4
    assert abs(F-1)<1e-14
    recovery[str(lost)]=float(F)
assert maxres<1e-14
# Label numbers one each, and cyclic permutation invariant.
counts=np.array([sum((x.count(j)-1)**2 for j in range(3)) for x in words])
C=np.zeros((27,27))
for i,x in enumerate(words):C[idx[(x[2],x[0],x[1])],i]=1
H=np.diag(counts)+ (2*np.eye(27)-C-C.T)/3
e=np.rint(np.linalg.eigvalsh(H)).astype(int)
assert np.max(np.abs(H@V))<1e-14 and np.sum(e==0)==2
# Every <=2-site operator sees the same expectation in each chirality
# pure cat basis vector as its corresponding classical orbit mixture.
rho=[];classical=[]
for j in range(2):
    rho.append(np.outer(V[:,j],V[:,j]));classical.append(np.diag(V[:,j]**2))
def reduce(M,keep):
    out=np.zeros((3**len(keep),3**len(keep)),dtype=M.dtype)
    drop=[i for i in range(3) if i not in keep]
    for i,x in enumerate(words):
        for j,y in enumerate(words):
            if all(x[k]==y[k] for k in drop):
                a=0;b=0
                for z in keep:a=3*a+x[z];b=3*b+y[z]
                out[a,b]+=M[i,j]
    return out
twocheck=0
for j in range(2):
    for n in (1,2):
        for keep in combinations(range(3),n):
            assert np.allclose(reduce(rho[j],keep),reduce(classical[j],keep),atol=1e-15);twocheck+=1
# Full S3 action: sign controls logical flip, even perms identity.
permchecks=0
for p in permutations(range(3)):
    W=np.zeros((27,27))
    for i,x in enumerate(words):W[idx[tuple(x[j] for j in p)],i]=1
    parity=sum(p[i]>p[j] for i,j in combinations(range(3),2))%2
    target=np.array([[0,1],[1,0]]) if parity else I
    assert np.allclose(W@V,V@target,atol=1e-15);permchecks+=1
# Operational counterexample to a marginal eigenvalue cap. A 2D logical
# code is embedded in a 3-family direct sum with each amplitude in two
# families at equal weight (the internal index stores the qubit).
# Flagged success perfect conditional, erased branch always loses it.
p=.5;unconditional_F=1-p+p/4
# Explicit family Schmidt cap example: orthogonal left/right internals
# for the two active families; one state has reduced eigenvalues 1/2,1/2,0,
# yet projecting away one family destroys the relative phase.
psi=np.zeros(9);phi=np.zeros(9);psi[0]=psi[4]=1/np.sqrt(2);phi[0]=1/np.sqrt(2);phi[4]=-1/np.sqrt(2)
assert np.allclose(np.linalg.eigvalsh(psi.reshape(3,3)@psi.reshape(3,3).T),[0,.5,.5]);assert abs(psi@phi)<1e-14
# Erasing family 0 as trace-and-flag leaves same reduced density for + and -.
P=np.diag([0,0,0]+[1]*6)
assert np.allclose(np.outer(P@psi,P@psi),np.outer(P@phi,P@phi),atol=1e-15)
from collections import Counter
d=dict(code_dimension=2,particle_count=2,physical_sites=3,local_levels=3,KL_checks=checks,KL_residual=maxres,entanglement_fidelity=recovery,parent_spectrum=dict(sorted(Counter(map(int,e)).items())),reduced_density_checks=twocheck,permutation_checks=permchecks,direct_sum_half_loss_flag_fidelity=unconditional_F)
print(json.dumps(d,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
