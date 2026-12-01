"""Metric Whitney Hodge-Dirac heat trace on refined triangulated unit S2."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
import numpy as np,json,itertools
from scipy.spatial import ConvexHull
from scipy.linalg import eigh,solve
root=Path(__file__).resolve().parents[1]
phi=(1+np.sqrt(5))/2
v=np.array([(0,a,b*phi) for a,b in itertools.product([-1,1],repeat=2)])
v=np.concatenate([v,np.roll(v,1,axis=1),np.roll(v,2,axis=1)])
v=v/np.linalg.norm(v,axis=1)[:,None];f=ConvexHull(v).simplices
def orient(v,f):
    return np.array([t if np.dot(np.cross(v[t[1]]-v[t[0]],v[t[2]]-v[t[0]]),v[t[0]])>0 else t[[0,2,1]] for t in f])
def refine(v,f):
    a=list(v);m={};out=[]
    def mid(i,j):
        e=tuple(sorted((i,j)))
        if e not in m:
            x=v[i]+v[j];m[e]=len(a);a.append(x/np.linalg.norm(x))
        return m[e]
    for i,j,k in f:
        x,y,z=mid(i,j),mid(j,k),mid(k,i)
        out.extend([(i,x,z),(j,y,x),(k,z,y),(x,y,z)])
    return np.array(a),np.array(out)
times=[.05,.1,.2,.4,.8]
def exact(t):
    l=np.arange(150);return float(4*np.sum((2*l+1)*np.exp(-t*l*(l+1)))-2)
rows=[]
for level in range(4):
    f=orient(v,f);edges=sorted(set(tuple(sorted((i,j))) for t in f for i,j in itertools.combinations(t,2)));ix={e:i for i,e in enumerate(edges)}
    N,E,F=len(v),len(edges),len(f);M0=np.zeros((N,N));M1=np.zeros((E,E));M2=np.zeros(F);d0=np.zeros((E,N));d1=np.zeros((F,E));area=0.
    for a,(i,j) in enumerate(edges):d0[a,i]=-1;d0[a,j]=1
    for k,t in enumerate(f):
        X=(v[t[1:]]-v[t[0]]).T;gram=X.T@X;G=X@np.linalg.inv(gram);G=np.c_[-G.sum(1),G];A=np.sqrt(np.linalg.det(gram))/2;area+=A;M2[k]=1/A
        W=A/12*(np.ones((3,3))+np.eye(3));M0[np.ix_(t,t)]+=W
        loc=[(0,1),(1,2),(2,0)];sg=[1 if t[i]<t[j] else -1 for i,j in loc];ii=[ix[tuple(sorted((t[i],t[j])))] for i,j in loc]
        for a,(i,j) in enumerate(loc):
            d1[k,ii[a]]=sg[a]
            for b,(p,q) in enumerate(loc):
                M1[ii[a],ii[b]]+=sg[a]*sg[b]*(W[i,p]*G[:,j]@G[:,q]-W[i,q]*G[:,j]@G[:,p]-W[j,p]*G[:,i]@G[:,q]+W[j,q]*G[:,i]@G[:,p])
    assert np.max(abs(d1@d0))==0
    l0=eigh(d0.T@M1@d0,M0,eigvals_only=True,check_finite=False)
    # top-form operator in M2-orthonormal coordinates
    B=np.sqrt(M2)[:,None]*d1
    l2=eigh(B@solve(M1,B.T,assume_a='pos',check_finite=False),eigvals_only=True,check_finite=False)
    assert abs(l0[0])<1e-7 and abs(l2[0])<1e-7 and min(l0[1],l2[1])>0
    vals=np.r_[0,0,np.repeat(l0[1:],2),np.repeat(l2[1:],2)]
    row=dict(level=level,f=[N,E,F],area=area,scalar_first=l0[1:4].tolist(),top_first=l2[1:4].tolist(),heat=[dict(t=t,discrete=float(np.exp(-t*vals).sum()),exact=exact(t),normalized=float(t*np.exp(-t*vals).sum()/4),exact_normalized=t*exact(t)/4) for t in times])
    rows.append(row);print(json.dumps(row),flush=True)
    if level<3:v,f=refine(v,f)
out=dict(rows=rows,scope='Whitney FEEC mass matrices on polyhedral approximations to unit sphere; all Hodge eigenvalues via exact/coexact pairing. Finite heat trace convergence at fixed t, not proof of 4D quantum gravity or native chiral fermion determinant.')
(root/'data/toe_20261201b_whitney_sphere_heat.json').write_text(json.dumps(out,indent=2)+'\n')
