"""Common exact transverse Cayley parent in uniform/orthogonal Hadamard basis."""
import itertools as it
import numpy as np
from scipy.linalg import hadamard
from functools import lru_cache
from cayley_u1 import matrices

def subsets(n,q):return list(it.combinations(range(n),q))
def determinant(A):
    # Exact Bareiss minors of the integer Hadamard matrix.
    a=[list(map(int,row))for row in A];n=len(a)
    if n==0:return 1
    sg=1;previous=1
    for k in range(n-1):
        j=next((j for j in range(k,n)if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[k],a[j]=a[j],a[k];sg=-sg
        v=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=a[i][j]*v-a[i][k]*a[k][j]
                assert num%previous==0
                a[i][j]=num//previous
            a[i][k]=0
        previous=v
    return sg*a[-1][-1]

def ext(A,q):
    c=subsets(len(A),q)
    return np.array([[determinant(A[np.ix_(I,J)]) for J in c]for I in c],np.int64)

@lru_cache(None)
def native():
    _,H,num,Q16,_=matrices()
    assert np.max(np.abs(H.imag))==0 and np.all(H.real==np.rint(H.real))
    H=H.real.astype(np.int64)
    A=hadamard(8).astype(np.int64)
    blocks=[];full=[];cs=[]
    for q in range(9):
        rows=subsets(8,q);inds=[sum(1<<(7-i) for i in s) for s in rows]
        B=ext(A,q);den=8**q
        assert np.array_equal(B.T@B,den*np.eye(len(rows),dtype=np.int64))
        h=B.T@H[np.ix_(inds,inds)]@B
        assert np.all(h%den==0)
        h=h//den+24*np.eye(len(rows),dtype=np.int64)
        full.append(h)
        empty=[i for i,s in enumerate(rows) if 0 not in s];occ=[i for i,s in enumerate(rows)if 0 in s]
        assert np.all(h[np.ix_(empty,occ)]==0)
        if q<8:
            blocks.append(h[np.ix_(empty,empty)])
        if 0<q<=7:
            ss=subsets(7,q); rr=subsets(7,q-1); d={r:i for i,r in enumerate(rr)}
            mats=[]
            for a in range(7):
                M=np.zeros((len(rr),len(ss)),np.int64)
                for j,s in enumerate(ss):
                    if a in s:M[d[tuple(i for i in s if i!=a)],j]=(-1)**s.index(a)
                mats.append(M)
            cs.append(mats)
    # exact native normalized raw 3-form
    val,v=np.linalg.eigh(blocks[3])
    phi=np.rint(np.sqrt(28)*v[:,0]).astype(np.int64)
    assert np.dot(phi,phi)==28 and np.all(blocks[3]@phi==0)
    if phi[np.flatnonzero(phi)[0]]<0:phi=-phi
    spectra=[]
    for h in blocks:
        ev=np.rint(np.linalg.eigvalsh(h)).astype(np.int64)
        d=np.unique(ev)
        poly=np.eye(len(h),dtype=np.int64)
        for e in d:poly=poly@(h-e*np.eye(len(h),dtype=np.int64))
        assert np.all(poly==0)
        spectra.append(list(map(int,d)))
    # Exact add/remove shell weights in transverse basis.
    for a in range(7):
        y=cs[2][a]@phi; z=cs[3][a].T@phi
        assert np.all(blocks[2]@y==16*y) and np.all(blocks[4]@z==12*z)
        assert y@y==12 and z@z==16
    return blocks,full,cs,phi,spectra
