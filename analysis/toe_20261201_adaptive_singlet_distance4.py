"""Concatenate 6-qutrit singlet blocks with a 3-qutrit erasure code.
Exact correction of unknown one-site errors; distance-four witness search."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,itertools,json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
p=R/'analysis'/'toe_20261201_native_vm_compiler.py'
exec(compile(p.read_text().split('out=[]\nfor n in [6,9,12,15]')[0],str(p),'exec'))
S=Sector((2,2,2));A=Sector((3,2,1));m=len(S.ts)
emb=np.eye(m)[:,:3];ix=np.array([A.idx[t[:-1]+(0,)] for t in S.ts])
def route(i):
    W=emb.copy()
    for k in range(i,5):W=S.d[k,:,None]*W+S.o[k,:,None]*W[S.p[k]]
    Y=np.zeros((len(A.ts),3));Y[ix]=W
    for k in reversed(range(i,5)):Y=A.d[k,:,None]*Y+A.o[k,:,None]*Y[A.p[k]]
    assert np.max(abs(Y.T@Y-np.eye(3)))<1e-12
    return Y
routes=[route(i) for i in range(6)]
def swap(i,j):
    W=emb.copy()
    for k in list(range(i,j))+list(reversed(range(i,j-1))):
        W=S.d[k,:,None]*W+S.o[k,:,None]*W[S.p[k]]
    return emb.T@W
swaps=[(i,j,swap(i,j)) for i in range(6) for j in range(i+1,6)]
C=np.zeros((3,3,3,3))
for j,k in itertools.product(range(3),repeat=2):C[k,(k+j)%3,(k+2*j)%3,j]=1/np.sqrt(3)
Q=C.reshape(27,3)
def logical(ops):
    X=np.kron(np.kron(*ops[:2]),ops[2]);return Q.T@X@Q
def scalar_err(M):return float(np.max(abs(M-np.trace(M)*np.eye(3)/3)))
single=max(scalar_err(logical([M if k==b else np.eye(3) for k in range(3)])) for b in range(3) for _,_,M in swaps)
assert single<1e-12
maxw=0;witness=None
for a,b in itertools.combinations(range(3),2):
    for i,j,M in swaps:
        for k,l,N in swaps:
            B=logical([M if t==a else N if t==b else np.eye(3) for t in range(3)])
            err=scalar_err(B)
            if err>maxw:maxw=err;witness=dict(blocks=[a,b],sites=[[i,j],[k,l]],logical_matrix=B.tolist())
assert maxw>1e-4
# 8 traceless qutrit Weyl errors: normalized color-coordinate vectors in HS metric.
omega=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(omega**np.arange(3))
E=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in itertools.product(range(3),repeat=2) if a or b]
assert max(abs(np.trace(e)) for e in E)<1e-12
color=np.array([e.ravel()/np.sqrt(3) for e in E]);assert np.max(abs(color.conj()@color.T-np.eye(8)))<1e-12
rng=np.random.default_rng(12773);v=rng.normal(size=3)+1j*rng.normal(size=3);v/=np.linalg.norm(v)
state=np.einsum('abcj,j->abc',C,v);target=np.outer(v,v.conj())
maxerr=0;checks=0
for b in range(3):
    rest=[x for x in range(3) if x!=b];a,c=rest
    # After measuring which block carries adjoint color, discard its color and multiplicity.
    for i in range(6):
        for e in color:
            x=np.moveaxis(state,b,0).reshape(3,9);errstate=np.einsum('u,vi,ij->uvj',e,routes[i],x).reshape(-1,9)
            rho=errstate.T@errstate.conj()
            D=np.zeros((9,9))
            for aa,cc in itertools.product(range(3),repeat=2):
                j=((cc-aa)*pow(c-a,-1,3))%3;k=(aa-a*j)%3;t=(k+b*j)%3
                D[3*j+t,3*aa+cc]=1
            z=(D@rho@D.T).reshape(3,3,3,3);rec=np.einsum('itjt->ij',z)
            maxerr=max(maxerr,float(np.max(abs(rec-target))));checks+=1
assert maxerr<1e-12
out=dict(physical_qutrits=18,logical_qutrits=1,inner_singlet=m,inner_adjoint=len(A.ts),recovery_checks=checks,recovery_error=maxerr,single_block_swap_KL=single,weight4_witness=maxw,witness=witness,scope='Exact one-unknown-site correction by block color flag and outer qutrit erasure decoder; all weight <=3 compressed operator products scalar by singlet selection plus outer single-block erasure. Weight4 product of two swaps not scalar, hence distance4. Does not implement physical color measurement hardware.')
print(json.dumps(out),flush=True)
(R/'data'/'toe_20261201_adaptive_singlet_distance4.json').write_text(json.dumps(out,indent=2)+'\n')
