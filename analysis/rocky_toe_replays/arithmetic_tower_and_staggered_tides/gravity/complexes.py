"""Integer-exact direct-lattice checks of the staggered spin-2 complex."""
import numpy as np
import sys
from itertools import product

N=6 # even side deliberately includes all Nyquist corners
rng=np.random.default_rng(4509)
s=(-1,1,1,1)
st=(0,1,2,4)
pairs=list(product(range(4),repeat=2))
def fld():return rng.integers(-5,6,(N,)*3,dtype=np.int64)
def d0(a,i,q):
    if q & st[i]:
        return a-np.roll(a,1,axis=i-1)
    return np.roll(a,-1,axis=i-1)-a
ORDER=int(sys.argv[1]) if len(sys.argv)>1 else 1
assert ORDER in (1,3)
def D(a,i,q):
    a1=d0(a,i,q)
    if ORDER==1:return a1
    a3=d0(d0(a1,i,q^st[i]),i,q)
    a5=d0(d0(a3,i,q^st[i]),i,q)
    return 1920*a1-80*a3+9*a5 # 1920*h*D^(6), no fractions needed
def derivative(f,i,q):
    if i==0:return lambda k:f(k+1)
    return lambda k:D(f(k),i,q)
def apply(f,q,*inds):
    for i in inds:
        f=derivative(f,i,q)
        q ^= st[i]
    return f
def add(*args):return lambda k:sum(f(k) for f in args)
def mul(z,f):return lambda k:z*f(k)
def T(F):
    out={}
    out[0,0]=add(*(apply(F[i,j],st[i]^st[j],i,j) for i,j in pairs if i and j))
    for i in (1,2,3):
        out[0,i]=out[i,0]=add(*(apply(F[i,j],st[i]^st[j],j,0) for j in (1,2,3)))
        for j in (1,2,3):
            out[i,j]=apply(F[i,j],st[i]^st[j],0,0)
    return out
def div(H,nu):
    return add(*(mul(s[i],apply(H[i,nu],st[i]^st[nu],i)) for i in range(4)))
def lap(f,q):
    return add(*(mul(s[i],apply(f,q,i,i)) for i in range(4)))
def trace(H):
    return add(*(mul(s[i],H[i,i]) for i in range(4)))
def Einstein2(H):
    h=trace(H)
    v={j:div(H,j) for j in range(4)}
    delta=add(*[mul(s[i],apply(v[i],st[i],i)) for i in range(4)],mul(-1,lap(h,0)))
    K={}
    for i,j in pairs:
        terms=[apply(v[j],st[j],i),apply(v[i],st[i],j),
               mul(-1,lap(H[i,j],st[i]^st[j])),mul(-1,apply(h,0,i,j))]
        if i==j:terms.append(mul(-s[i],delta))
        K[i,j]=add(*terms)
    return K
def electric2(H,i,j):
    return add(apply(H[0,j],st[j],i,0),apply(H[i,0],st[i],j,0),
               mul(-1,apply(H[i,j],st[i]^st[j],0,0)),mul(-1,apply(H[0,0],0,i,j)))
def makejets():
    arr=[fld() for _ in range(7)]
    return lambda k:arr[k]
def assert_zero(f):
    assert not f(0).any()
H={}
for i,j in pairs:
    if i<=j:H[i,j]=H[j,i]=makejets()
U=[makejets() for i in range(4)]
dH={(i,j):add(apply(U[j],st[j],i),apply(U[i],st[i],j)) for i,j in pairs}
Q=Einstein2(H)
QG=Einstein2(dH)
for i,j in pairs:assert_zero(QG[i,j])
for i in range(4):assert_zero(div(Q,i));assert_zero(div(T(H),i))
for i,j in pairs:
    if i and j:assert_zero(electric2(dH,i,j))
for q in range(8):
    for i,j in product((1,2,3),repeat=2):
        A=makejets();a=A(0)
        Aij=apply(A,q,i,j)(0);Aji=apply(A,q,j,i)(0)
        assert np.array_equal(Aij,Aji)
        x=apply(A,q,i,i)(0)
        if ORDER==1: assert np.array_equal(x,np.roll(a,1,i-1)+np.roll(a,-1,i-1)-2*a)
        b=fld()
        assert np.sum(b*D(a,i,q))==-np.sum(a*D(b,i,q^st[i]))

print(f"integer-exact on even 6^3, stencil order {2*ORDER}: commute, negative adjoints, Bianchi, stress conservation, gauge null, electric Riemann invariance")
