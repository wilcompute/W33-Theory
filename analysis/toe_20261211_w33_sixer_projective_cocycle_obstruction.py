"""Projective cocycle restriction obstruction and induced opposite
central-character control for native W33 sixer stabilizer."""
import itertools as it,numpy as np
from collections import Counter
from toe_20261211_w33_native_sixer_marking_obstruction import C,Cs,P
n=27;I=tuple(range(n));mul=lambda a,b:tuple(a[b[i]] for i in range(n));inv=lambda a:tuple(a.index(i) for i in range(n))
A=set(Cs);a=next(p for p in Cs if p!=I);b=next(p for p in Cs if p not in (I,a,mul(a,a)))
coords={mul([I,a,mul(a,a)][i],[I,b,mul(b,b)][j]):(i,j) for i,j in it.product(range(3),repeat=2)}
assert len(coords)==9
norm=[q for q in C if {mul(mul(q,p),inv(q)) for p in A}==A]
actions=[]
for q in norm:
 u,v=[coords[mul(mul(q,p),inv(q))] for p in [a,b]]
 actions.append((u[0]*v[1]-u[1]*v[0])%3)
assert len(norm)==54 and Counter(actions)=={1:27,2:27}
# Any projective representation of full native group restricts
# to A with alternating commutator bicharacter B. Conjugation by
# its normalizer preserves B, but det=-1 sends B to B^-1.
# B^3=1, B=B^-1 => B=1. Stronger than linear rep no-go.
for k in range(3):assert ((k-2*k)%3==0)==(k==0)
print('normalizer order54, determinant +1/-1 counts',dict(Counter(actions)))
# Opposite central charges can be paired as a representation of
# H27 with outer automorphism sending z->z^-1. This is NOT a
# projective representation of A with scalar cocycle across both.
w=np.exp(2j*np.pi/3);Z=np.diag([1,w,w*w]);X=np.roll(np.eye(3),1,axis=0)
ZZ=np.block([[Z,np.zeros((3,3))],[np.zeros((3,3)),Z.conj()]])
XX=np.kron(np.eye(2),X);R=np.kron(np.array([[0,1],[1,0]]),np.eye(3));K=np.diag([w]*3+[w.conjugate()]*3)
assert np.allclose(ZZ@XX,K@XX@ZZ)
assert np.allclose(R@ZZ@R,ZZ.conj()) and np.allclose(R@XX@R,XX)
assert np.allclose(R@K@R,K.conj())
print('6D doubled control restores determinant-reversal automorphism by exchanging central characters; not scalar-projective A or full W33 action')
print('PASS native projective restriction obstruction, opposite-character representation control')
