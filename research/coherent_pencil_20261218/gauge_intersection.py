"""Exact stabilizer systems in the Albert basis, using rational row reduction."""
from small_seed import *
from math import gcd
def independent(A):
    piv={};out=[]
    for X in A:
        v=X.ravel().astype(object)
        while v.any():
            k=int(np.flatnonzero(v)[0])
            if k not in piv:
                piv[k]=v;out.append(X);break
            w=piv[k];v=v*w[k]-w*v[k]
            d=gcd(*v)
            if d>1:v=v//d
    return np.array(out,dtype=np.int64)
def restrict(A,func):
    if not len(A):return A
    F=func(A).reshape(len(A),-1).T
    V=np.eye(len(A),dtype=np.int64)
    for row in F:
        if not row.any():continue
        w=V@row
        if not w.any():continue
        k=np.flatnonzero(w)[0]
        assert int(abs(w).max())*int(abs(V).max())<2**50
        V=np.delete(w[k]*V-w[:,None]*V[k],k,axis=0)
        if len(V)==0:return A[:0]
        V//=np.gcd.reduce(abs(V),axis=1)[:,None]
    R=(V@A.reshape(len(A),-1)).reshape(-1,27,27)
    assert not func(R).any()
    return R
def dim(A):
    if len(A)<2:return [len(A),0]
    Z=independent(x@y-y@x for x,y in itertools.combinations(A,2))
    return [len(A),len(Z)]
def slice_of(j):
    inside=[0,1,2,3,3+j,11,11+j,19,19+j]
    outside=sorted(set(range(27))-set(inside))
    return lambda A:A[:,inside][:,:,outside]
def fixed(y):return lambda A:y@A
def comm(M):return lambda A:A@M-M@A
def algebras():
    J,_=product();L=np.array(generators(J),dtype=np.int64)
    D=independent(x@y-y@x for x,y in itertools.combinations(L,2))
    assert D.shape==(52,27,27)
    return D,L
def run():
    D,L=algebras();G=next(actions());e=np.eye(27,dtype=int)[2]
    A=restrict(D,fixed(e));out=[]
    for j in [1,2,3]:
        C=restrict(D,slice_of(j));H=restrict(A,slice_of(j))
        B=restrict(H,comm(G[32]));assert not comm(G[35])(B).any()
        Z=restrict(H,lambda X:X[:,None]@H-H@X[:,None])
        assert len(Z)==1
        from collections import Counter
        def census(M,seeds):return Counter(len(restrict(M,fixed(y))) for y in seeds)
        mixed=[point([i,k]) for i in [0,1,2,3,8,9,10,11] for k in [4,5,6,7,12,13,14,15]]
        old=np.array(json.load(open('one_flow.json'))['witnesses'])
        row=dict(axis=j,slice=dim(C),corner=dim(A),both=dim(H),signs=dim(B),
             other_slices=[dim(restrict(H,slice_of(k))) for k in [1,2,3]],
             one_seed=dim(restrict(B,fixed(mixed[0]))),mixed_before=census(H,mixed),mixed_after=census(B,mixed),
             height7_before=census(H,old),height7_after=census(B,old),
             hypercharge=np.round(np.linalg.eigvals(Z[0]).imag,6).tolist())
        T=restrict(restrict(restrict(L,fixed(e)),slice_of(j)),comm(G[32]))
        row['extra_imaginary']=len(T)
        row['extra_imaginary_seed']=len(restrict(T,fixed(mixed[0])))
        out.append(row)
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
