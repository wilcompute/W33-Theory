"""Finite mirror cell. Two spin components per charged Weyl flavor."""
import numpy as np,json,itertools
from functools import reduce
q=np.array([-10,-6,4,12,-11,-1,3,9])
assert q.sum()==(q**3).sum()==0 and not (q[:,None]+q==0).any()
def create(i):
    M=np.zeros((256,256))
    for n in range(256):
        if not n>>i&1:M[n|1<<i,n]=(-1)**((n%(1<<i)).bit_count())
    return M
c=list(map(create,range(8)))
def pair(i,j):return (c[2*i]@c[2*j+1]-c[2*i+1]@c[2*j])/np.sqrt(2)
A=pair(0,1)@pair(2,3)
H=A+A.T
w,U=np.linalg.eigh(H)
v=U[:,0]
spin=sum(c[2*i]@c[2*i+1].T for i in range(4))
assert np.allclose(H@spin,spin@H) and np.allclose(spin@v,0)
for Q in q.reshape(2,4):
    charge=sum(Q[i//2]*x@x.T for i,x in enumerate(c))
    assert np.allclose(charge@v,0) and np.allclose(charge@H,H@charge)
dens=np.array([x.T@v for x in c])
assert np.allclose(dens@dens.T,np.eye(8)/2)
assert np.allclose(np.array([x@v for x in c])@dens.T,0)
assert w[1]>w[0]+.1
# Neutral quartic interactions, one operator on each of four distinct flavors.
rows=[]
for ix in itertools.combinations(range(8),4):
    for signs in itertools.product([-1,1],repeat=3):
        r=np.zeros(8,int);r[list(ix)]=(1,*signs)
        if r@q==0:rows.append(r)
basis=[np.eye(8,dtype=int)[:4].sum(0),np.eye(8,dtype=int)[4:].sum(0)]
for r in rows:
    if np.linalg.matrix_rank(basis+[r])>len(basis):basis.append(r)
print(json.dumps(dict(charges=q.tolist(),cubic=(q.reshape(2,4)**3).sum(1).tolist(),
    spectrum=np.unique(w.round(10),return_counts=True)[0].tolist(),gap=w[1]-w[0],
    independent=np.array(basis).tolist(),continuous_phases=8-len(basis)),indent=2))
