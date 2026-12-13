"""Exact pointwise nonlinear BPS curvature and Bianchi certificates."""
import numpy as np
import itertools as it
import json,sys
from pathlib import Path

def modrank(a,p=101):
    a=np.array(a,dtype=np.int64)%p
    r=0;cols=[]
    for j in range(a.shape[1]):
        k=np.flatnonzero(a[r:,j])
        if not len(k):continue
        i=r+k[0];a[[r,i]]=a[[i,r]]
        a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
        a[r+1:]=(a[r+1:]-a[r+1:,j,None]*a[r])%p
        r+=1;cols.append(j)
        if r==len(a):break
    return r,cols

def toint(x):
    assert np.max(abs(x-np.rint(x)))==0
    return np.rint(x).astype(np.int64)

phi=np.zeros((7,7,7),int)
for s,sg in [('123',1),('145',1),('167',1),('246',1),('257',-1),('347',-1),('356',-1)]:
    a,b,c=(int(i)-1 for i in s)
    for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:
        phi[i,j,k]=sg;phi[j,i,k]=-sg
n=np.eye(7,dtype=int)[-1]
J=lambda n:np.einsum('i,ijk->kj',n,phi)
J0=J(n);U=[];used=set()
for j in range(6):
    if j in used:continue
    e=np.eye(7,dtype=int)[j];z=J0@e
    used|={j,int(np.argmax(abs(z)))};U.append(e-1j*z)
U=np.array(U).T
assert np.array_equal(U.conj().T@U,2*np.eye(3))
D=[-np.outer(e,n)-np.outer(n,e)-1j*J(e) for e in np.eye(7,dtype=int)[:6]]
ps=list(it.combinations(range(6),2))
# Eight times the curvature, with exact small Gaussian-integer entries.
F8=np.array([U.conj().T@(a@b-b@a)@U for a,b in it.combinations(D,2)])
assert np.max(abs(F8+F8.conj().swapaxes(1,2)))==0
assert not np.trace(F8,axis1=1,axis2=2).any()
T=[]
for i,j in it.combinations(range(3),2):
    a=np.zeros((3,3),complex);a[i,j]=1;a[j,i]=-1;T.append(a)
    a=np.zeros((3,3),complex);a[i,j]=a[j,i]=1j;T.append(a)
T.extend([1j*np.diag([1,-1,0]),1j*np.diag([0,1,-1])])
def coord(A):
    return toint([x for i,j in it.combinations(range(3),2) for x in [A[i,j].real,A[i,j].imag]]+[A[0,0].imag,-A[2,2].imag])
def parity(t):return (-1)**sum(x>y for i,x in enumerate(t) for y in t[i+1:])
terms=[]
for i,j in ps:
    rest=[a for a in range(6) if a not in (i,j)]
    terms.append([(ps.index(a),ps.index(b),parity((i,j,*a,*b))) for a,b in [(q,tuple(x for x in rest if x not in q)) for q in it.combinations(rest,2)]])
def bil(A,B):return np.array([sum(s*A[a]@B[b] for a,b,s in ts) for ts in terms])
def tf3(A):return 3*A-np.trace(A,axis1=1,axis2=2)[:,None,None]*np.eye(3)
assert np.array_equal(tf3(bil(F8,F8)),-60j*F8)
cols=[]
for j in range(15):
    for t in T:
        a=np.zeros_like(F8);a[j]=t
        L6=-1j*tf3(bil(a,F8)+bil(F8,a))+60*a
        z=np.concatenate([coord(x) for x in L6])
        assert np.all(z%6==0);cols.append(z//6)
# B = 4 times the linearized real curvature operator.
B=np.array(cols).T;I=np.eye(120,dtype=np.int64)
roots=[-10,0,6,8,18,20];P=I.copy()
assert int(np.sum(abs(B),axis=1).max()+20)**6<2**63
for r in roots:P=P@(B-r*I)
assert not P.any()
mult=[]
for r in roots:
    P=I.copy();den=1
    for z in roots:
        if z!=r:P=P@(B-z*I);den*=r-z
    assert np.trace(P)%den==0;mult.append(int(np.trace(P)//den))
assert mult==[1,14,35,30,20,20]
# Additional exact overflow-independent annihilating polynomial check.
for prime in (1000003,1000033):
    P=I.copy()
    for r in roots:P=(P@(B-r*I))%prime
    assert not P.any()
FF=np.zeros((6,6,3,3),complex)
for (i,j),a in zip(ps,F8):FF[i,j]=a;FF[j,i]=-a
def rot(a):
    return np.array([sum(a[k,l]*FF[l,m]+a[m,l]*FF[k,l] for l in range(6)) for k,m in ps])
def flat(r):return np.concatenate([coord(x) for x in r])
I6=np.eye(6,dtype=int)
rotations=[rot(np.outer(I6[i],I6[j])-np.outer(I6[j],I6[i])) for i,j in ps]
R=np.array([flat(r) for r in rotations]).T
assert not (B@R).any()
rr,idx=modrank(R);assert rr==14
Rot=[rotations[j] for j in idx];triples=list(it.combinations(range(6),3));bc=[]
for k in range(6):
    for r in Rot:
        bc.append(np.concatenate([coord((r[ps.index((j,l))] if k==i else 0*r[0])-(r[ps.index((i,l))] if k==j else 0*r[0])+(r[ps.index((i,j))] if k==l else 0*r[0])) for i,j,l in triples]))
BC=np.array(bc).T;br=modrank(BC)[0];assert br==82
psi=phi[:6,:6,:6];psi2=np.einsum('ai,ajk->ijk',J0[:6,:6],psi);tors=[]
for psi0 in [psi,psi2]:
    D0=[rot(psi0[k]) for k in range(6)]
    B0=[D0[i][ps.index((j,k))]-D0[j][ps.index((i,k))]+D0[k][ps.index((i,j))] for i,j,k in triples]
    assert not np.any(B0)
    assert not np.any(psi0@J0[:6,:6]+J0[:6,:6]@psi0)
    tors.append(np.concatenate([flat(x) for x in D0]))
assert modrank(tors)[0]==2
# Trace of the curvature Gram and stabilizer of its tangent rotation action.
assert int(np.vdot(F8,F8).real)==18*64
assert not np.any(rot(J0[:6,:6]))
out=dict(linearization_eigenvalues=[r/4 for r in roots],multiplicities=mult,
         rotation_rank=rr,bianchi_shape=list(BC.shape),bianchi_rank=br,
         independent_torsion_witnesses=2,curvature_squared=18,
         F8_real=F8.real.astype(int).tolist(),F8_imag=F8.imag.astype(int).tolist(),
         four_times_linearization=B.tolist(),bianchi_integer_matrix=BC.tolist())
if __name__=='__main__':
    print(json.dumps({k:v for k,v in out.items() if k not in ('F8_real','F8_imag','four_times_linearization','bianchi_integer_matrix')},indent=2))
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,separators=(',',':'))+'\n')
