import json,numpy as np,sympy as s
from pathlib import Path
from collections import Counter
from sympy.matrices.normalforms import hermite_normal_form as hnf,smith_normal_form as snf
data=json.loads(Path(__file__).with_name('toe_20261218_icosa.json').read_text())
X=np.array([[1-2*int(t) for t in format(int(row['negative_bits'],16),'0720b')] for row in data['e8_lines']])
G=X@X.T//120
assert np.array_equal(G*120,X@X.T)
piv=s.Matrix(G).rref()[1]
A=s.Matrix(G)[:,piv]
H=hnf(A.T)
K=H.T*s.Matrix(G)[piv,piv].inv()*H
B=np.array(A*H.inv().T,dtype=int)
assert np.array_equal(B@np.array(K,dtype=int)@B.T,G)
def reduce(K):
    M=np.array(K,dtype=float)
    R=np.linalg.cholesky(M)
    U=np.eye(len(M),dtype=np.int64)
    i=1
    while i<len(M):
        A=np.linalg.qr((U@R).T)[1]
        for j in range(i-1,-1,-1):
            t=round(A[j,i]/A[j,j])
            if t:
                U[i]-=t*U[j]
                A[:,i]-=t*A[:,j]
        if A[i,i]**2+A[i-1,i]**2<.99*A[i-1,i-1]**2:
            U[[i-1,i]]=U[[i,i-1]]
            i=max(1,i-1)
        else:i+=1
    return U
U=reduce(K)
D=U@np.array(K,int)@U.T
C=B@np.array(s.Matrix(U).inv(),int)
assert np.array_equal(C@D@C.T,G)
assert s.Matrix(D).det()==75582720
assert abs(s.Matrix(U).det())==1
def short(M,cap):
    # Exact Fincke-Pohst with rowwise cleared denominators.
    from math import isqrt,lcm
    from fractions import Fraction
    L,T=s.Matrix(M).LDLdecomposition(hermitian=False)
    decomp=[]
    for i in range(24):
        d=lcm(*[int(t.q) for t in L[:,i]])
        w=[int(d*t) for t in L[i+1:,i]]
        decomp.append((d,w,Fraction(T[i,i])/d**2))
    den=lcm(*[f.denominator for d,w,f in decomp])
    coeff=[(d,w,int(f*den)) for d,w,f in decomp]
    x=[0]*24
    def walk(i,b):
        if i<0:
            if b!=cap*den:yield x.copy()
            return
        d,w,a=coeff[i]
        z=sum(u*v for u,v in zip(w,x[i+1:]))
        h=isqrt(b//a)
        for t in range(-((h+z)//d),(h-z)//d+1):
            x[i]=t
            yield from walk(i-1,b-a*(t*d+z)**2)
    return np.array(list(walk(23,cap*den)))
S=short(D,6)
dual=np.array(30*s.Matrix(D).inv(),int)
V=reduce(dual)
Y=short(V@dual@V.T,36)@V
assert len(S)==1680 and np.all((S@D*S).sum(1)==6)
assert len(Y)==80 and np.all((Y@dual*Y).sum(1)==36)
Y=Y[:40]
assert len(set(map(tuple,np.vstack([Y,-Y]))))==80
Z=Y@C.T
assert set(np.unique(Z))=={-1,0,1}
assert np.array_equal(Z.T@Z,2*G)
def profile(x):return tuple(np.bincount(abs(x@D@S.T)))
profiles=Counter(profile(x) for x in S)
assert profiles[profile(C[0])]==240 and all(profile(x)==profile(C[0]) for x in C)
assert np.all(np.abs(S@Y.T).sum(1)==12) and np.max(abs(S@Y.T))==1
out=dict(gram=D.tolist(),generator_coords=C.tolist(),snf=[abs(int(t)) for t in snf(s.Matrix(D),domain=s.ZZ).diagonal()],dual_reps=Y.tolist(),profiles={str(tuple(map(int,k))):v for k,v in profiles.items()},incidence=Z.tolist())
print(out['profiles'])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
assert abs(s.Matrix(V).det())==1 and np.array_equal(D@dual,30*np.eye(24,dtype=int))
