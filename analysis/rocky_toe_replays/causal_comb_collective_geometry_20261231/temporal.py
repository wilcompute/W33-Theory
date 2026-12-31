import numpy as np,json
from itertools import product
d=3; I=np.eye(d); I9=np.eye(9); S=I9.reshape(d,d,9).transpose(1,0,2).reshape(9,9); w=np.exp(2j*np.pi/3)
U=(I9+S)/2+w*(I9-S)/2; t=abs((1-w)/2)**2
def apply(v,G,axes):
    sh=v.shape; rest=[i for i in range(len(sh)) if i not in axes]; perm=list(axes)+rest
    x=v.transpose(perm).reshape(G.shape[1],-1)
    return (G@x).reshape([sh[i] for i in perm]).transpose(np.argsort(perm))
def reduced(v,keep):
    rest=[i for i in range(v.ndim) if i not in keep]; D=int(np.prod([v.shape[i] for i in keep]))
    A=v.transpose(list(keep)+rest).reshape(D,-1)
    return A@A.conj().T
def tr(r,dims,axes):
    a=r.reshape(dims+dims); n=len(dims)
    for i in sorted(axes,reverse=True): a=np.trace(a,axis1=i,axis2=i+n);n-=1
    return a.reshape(int(np.prod([dims[i] for i in range(len(dims)) if i not in axes])),-1)
bell=(I/np.sqrt(d)).ravel()
# actual retained clock (basis already Fourier) and autonomous 3-state head
# axes reference, carrier A, carrier B, memory, head, clock. Head 0 routes A,
# 1 and 2 route B. Same fixed update at every tick. Fourier signs branches 0,+,-.
init=np.zeros((3,)*6,complex)
for k in range(d):
 for sign in (1,2):init[k,k,0,0,0,sign]=1/np.sqrt(6)
def tick(v):
    out=np.zeros_like(v)
    for h,s in product(range(3),repeat=2):
        # v component four data axes, same route dictated by head coordinate
        block=v[:,:,:,:,h,s];G=[I9,U,U.conj().T][s]
        out[:,:,:,:,(h+1)%3,s]=apply(block,G,(1 if h==0 else 2,3))
    return out
v=tick(init); assert np.max(abs(np.sum(abs(v)**2)-1))<1e-12
# accept first outgoing carrier in |0>; no operations touch it thereafter
v[:,1:,:,:,:,:]=0
p=float(np.sum(abs(v)**2)); assert abs(p-5/6)<1e-12
v=tick(tick(v))
rb=reduced(v,(0,2)); pb=np.vdot(bell,rb@bell).real; F=pb/p
assert abs(pb-25/36)<1e-12 and abs(F-5/6)<1e-12
clock_tests=[]
for s in (1,2):
    state=np.zeros_like(init);state[:,:,:,:,:,s]=np.sqrt(2)*init[:,:,:,:,:,s]
    x=tick(state);x[:,1:,:,:,:,:]=0;x=tick(tick(x)); R=reduced(x,(0,2))
    assert np.max(abs(R-rb))<1e-12
    clock_tests.append(float(np.vdot(bell,R@bell).real))
# Same sign inverse via 2 further clock ticks (U^2), no phase tuning.
# Sign-unobserved unitary normalization and invertibility by full basis check.
M=np.zeros((729,729),complex)
for j in range(729):
    z=np.zeros(729,complex);z[j]=1;M[:,j]=tick(z.reshape((3,)*6)).ravel()
assert np.max(abs(M.conj().T@M-np.eye(729)))<1e-12
# Real causal normalized Choi matrices at 1-3 slots, incoming half Bell,
# final memory traced. Ordering O1,R1,O2,R2,...,M.
chois=[]; ch=[]
for n in (1,2,3):
    v=bell.reshape(3,3)
    for k in range(1,n):v=np.tensordot(v,bell.reshape(3,3),axes=0)
    v=np.tensordot(v,np.eye(3)[0],axes=0)
    for k in range(n):v=apply(v,U if k%2==0 else U.conj().T,(2*k,2*n))
    R=reduced(v,tuple(range(2*n))); m=reduced(v,(2*n,))
    e=np.linalg.eigvalsh(m); target=np.sort(np.array([1/4**n+(1-1/4**n)/3]+[(1-1/4**n)/3]*2))
    assert np.max(abs(e-target))<1e-12
    # nonzero Choi eigenvalues equal memory spectrum
    ce=np.linalg.eigvalsh(R); assert np.max(abs(ce[-3:]-e))<1e-12 and min(ce)>-1e-12
    prev=chois[-1] if chois else np.array([[1.]])
    residual=np.max(abs(tr(R,[3]*(2*n),[2*n-2])-np.kron(prev,I/3)))
    assert residual<1e-12
    chis=[]
    for k in range(1,n):
        mat=R.reshape((3,)*(4*n)); axes=list(range(2*k))+list(range(2*n,2*n+2*k))
        tail=[i for i in range(4*n) if i not in axes]
        sing=np.linalg.svd(mat.transpose(axes+tail).reshape(3**(4*k),-1),compute_uv=False)
        rank=int(sum(sing>1e-11)); assert rank==9
        chis.append({'cut':k,'operator_schmidt_rank':rank,'least_nonzero_singular_value':float(sing[rank-1])})
    chois.append(R);ch.append({'slots':n,'rank':int(sum(ce>1e-11)),'nonzero_eigenvalues':e.tolist(),'causal_residual':float(residual),'temporal_cuts':chis})
# Noncausal positive TP comparator, local marginals identical to causal baseline.
A=np.diag([1,-1,0]);B=A.copy();O=np.kron(np.kron(np.kron(A,I),I),B);J0=np.eye(81)/81
nc=[]
for eps in (0,.1,.5,1):
    J=J0+eps*O/81
    assert min(np.linalg.eigvalsh(J))>=-1e-12
    assert np.max(abs(tr(J,[3]*4,[0,2])-np.eye(9)/9))<1e-12
    assert all(np.max(abs(tr(J,[3]*4,ax)-I9/9))<1e-12 for ax in ([0,1],[2,3]))
    caus=np.max(abs(tr(J,[3]*4,[2])-np.eye(27)/27))
    dist=np.sum(abs(np.linalg.eigvalsh(J-J0)))
    witness=np.trace(O@J).real
    assert abs(dist-4*eps/9)<1e-12 and abs(witness-dist)<1e-12
    # future input 0 or 1, earlier output channel from normalized Choi
    arr=J.reshape((3,)*8)
    outs=[]
    for j in (0,1):
        # ignore R1 (max mixed input), O2 and condition R2=j
        temp=3*np.einsum('abcdbc->ad',arr[:,:,:,j,:,:,:,j])
        assert np.max(abs(temp-(I+eps*(1 if j==0 else -1)*A)/3))<1e-12
        outs.append(temp)
    sep=np.sum(abs(np.linalg.eigvalsh(outs[0]-outs[1])))
    assert abs(sep-4*eps/3)<1e-12
    nc.append({'epsilon':eps,'choi_min_eigenvalue':float(min(np.linalg.eigvalsh(J))),'causal_residual':float(caus),'trace_norm_distance_to_causal':float(dist),'diamond_norm_distance_to_causal':float(sep/2)})
print(json.dumps({'autonomous_head':{'dimension':729,'unitarity_residual':float(np.max(abs(M.conj().T@M-np.eye(729)))),'success':p,'joint_bell_success':float(pb),'conditional_bell_fidelity':float(F),'per_sign_joint_success':clock_tests,'two_dimensional_memory_joint_bound':2*p/3,'witness_violation':float(pb-2*p/3)},'choi_prefixes':ch,'noncausal_comparator':nc},indent=2))
