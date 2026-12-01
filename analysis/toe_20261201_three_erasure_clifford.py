"""Three-erasure recovery and transversal logical Clifford gates for [[18,1,4]]_3."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,itertools,json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
p=R/'analysis'/'toe_20261201_native_vm_compiler.py'
exec(compile(p.read_text().split('out=[]\nfor n in [6,9,12,15]')[0],str(p),'exec'))
S=Sector((2,2,2));D=len(S.ts);seed=np.zeros(D);seed[S.idx[(0,1,2,0,1,2)]]=1
v=init(6).ravel();X=[seed];Y=[v];k=0
while k<len(X) and len(X)<D:
    for j in range(5):
        x=S.swap(X[k],j);y=np.swapaxes(Y[k].reshape((3,)*6),j,j+1).ravel()
        for a,b in zip(X,Y):
            c=np.vdot(a,x);x=x-c*a;y=y-c*b
        n=np.linalg.norm(x)
        if n>1e-10:X.append(x/n);Y.append(y/n)
    k+=1
V=np.array(Y).T@np.array(X).conj()
assert V.shape==(729,5) and np.max(abs(V.conj().T@V-np.eye(5)))<1e-12
for j in range(5):
    M=np.eye(5);M=S.d[j,:,None]*M+S.o[j,:,None]*M[S.p[j]]
    assert np.max(abs(V@M-np.swapaxes(V.reshape((3,)*6+(5,)),j,j+1).reshape(729,5)))<1e-12
V=V[:,:3];channels=[];kl=0
for i in range(6):
    K=np.moveaxis(V.reshape((3,)*6+(3,)),i,0).reshape(3,243,3)
    W=np.concatenate(K,axis=1)*np.sqrt(3)
    kl=max(kl,float(np.max(abs(W.conj().T@W-np.eye(9)))))
    # recovery Kraus W_a^dagger, with arbitrary complement (unoccupied)
    A=[W[:,3*a:3*a+3].conj().T@K[b] for a,b in itertools.product(range(3),repeat=2)]
    J=sum(np.outer(a.ravel(),a.ravel().conj()) for a in A)
    channels.append(J)
assert kl<1e-12
I=np.eye(3);J0=np.outer(I.ravel(),I.ravel())
assert max(np.max(abs(J-J0)) for J in channels)<1e-12
C=np.zeros((3,3,3,3))
for j,k in itertools.product(range(3),repeat=2):C[k,(k+j)%3,(k+2*j)%3,j]=1/np.sqrt(3)
Q=C.reshape(27,3)
# Outer Choi recovery for each erased block.
outer=[];outererr=0
for b in range(3):
    r,s=[x for x in range(3) if x!=b];K=np.moveaxis(C,b,0).reshape(3,9,3)
    P=np.zeros((9,9))
    for a,c in itertools.product(range(3),repeat=2):
        j=((c-a)*pow(s-r,-1,3))%3;k=(a-r*j)%3;t=(k+b*j)%3
        P[3*j+t,3*a+c]=1
    A=[(P@K[e]).reshape(3,3,3)[:,t,:] for e,t in itertools.product(range(3),repeat=2)]
    J=sum(np.outer(a.ravel(),a.ravel().conj()) for a in A);outererr=max(outererr,float(np.max(abs(J-J0))));outer.append(J)
assert outererr<1e-12
counts={};checks=0
for mask in itertools.combinations(range(18),3):
    r=[sum(x//6==b for x in mask) for b in range(3)];key=str(sorted(r));counts[key]=counts.get(key,0)+1
    if max(r)>=2:
        discard=r.index(max(r));assert all(r[b]<=1 for b in range(3) if b!=discard)
        for b in range(3):
            if b!=discard:
                for x in mask:
                    if x//6==b:assert np.max(abs(channels[x%6]-J0))<1e-12
        assert np.max(abs(outer[discard]-J0))<1e-12
    else:
        for x in mask:assert np.max(abs(channels[x%6]-J0))<1e-12
    checks+=1
omega=np.exp(2j*np.pi/3);F=omega**np.outer(np.arange(3),np.arange(3))/np.sqrt(3);X=np.roll(I,1,axis=0);Z=np.diag(omega**np.arange(3));P=np.diag(omega**(np.arange(3)**2))
gates=[('X',np.kron(np.kron(I,X),X@X),X),('Z',np.kron(np.kron(Z.conj(),Z),I),Z),('Fourier inverse',np.kron(np.kron(F,F),F),F.conj()),('quadratic phase squared',np.kron(np.kron(P,P),P),P@P)]
errs={}
for name,U,L in gates:
    errs[name]=float(np.max(abs(U@Q-Q@L)));assert errs[name]<1e-12
# Two-block transversal SUM on outer shares, each pair at same index.
W=np.kron(Q,Q).reshape((3,)*6+(9,));Y=np.zeros_like(W)
for a in itertools.product(range(3),repeat=6):Y[a[:3]+tuple((a[i]+a[i+3])%3 for i in range(3))]=W[a]
L=np.zeros((9,9))
for a,b in itertools.product(range(3),repeat=2):L[3*a+(a+b)%3,3*a+b]=1
errs['SUM']=float(np.max(abs(Y.reshape(729,9)-W.reshape(729,9)@L)));assert errs['SUM']<1e-12
# Exchange Lie closure on full singlet multiplicity.
B=[];queue=[]
def add(A):
    v=np.r_[A.real.ravel(),A.imag.ravel()]
    for b in B:v-=np.dot(v,b)*b
    n=np.linalg.norm(v)
    if n>1e-9:B.append(v/n);queue.append((v[:25]+1j*v[25:]).reshape(5,5)/n)
for j in range(5):
    M=np.eye(5);M=S.d[j,:,None]*M+S.o[j,:,None]*M[S.p[j]];add(1j*M)
i=0
while i<len(queue):
    A=queue[i]
    for M in queue[:i]:add(A@M-M@A)
    i+=1
out=dict(inner_kl=kl,outer_choi=outererr,three_erasure_patterns=checks,pattern_counts=counts,gate_errors=errs,exchange_lie_rank=len(B),scope='Composable exact Choi recovery for all known three-erasure patterns; logical Clifford gates transversal across inner blocks, not physical transversal on 18 sites. Exchange Lie controllability, no pulse compilation or circuit-level fault tolerance.')
print(json.dumps(out),flush=True)
(R/'data'/'toe_20261201_three_erasure_clifford.json').write_text(json.dumps(out,indent=2)+'\n')
