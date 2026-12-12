"""Exact Feshbach sixth/eighth order formula replay and PH degree filter.
Full exceptional result here is structural, not evaluation of its sixth coefficients."""
import json
from fractions import Fraction as F
from itertools import permutations,product
import numpy as np
import sympy as sp
from toe_20261212_quartet_finite_hopping import setup,exact,gaps
def run():
    U,W,T=setup();R=np.diag([16 if (m>>4).bit_count()%2 else 14 if (m>>4).bit_count()==2 else 0 for m in range(256)])+7*(W@W.T)
    def Wd(word):
        # A† word(B,R) A; insert T for B, identity for R.
        X=R@T@U
        for c in reversed(word):X=R@(T@X if c=='B' else X)
        Y=U.T@T@X
        return sp.Matrix(Y.tolist())/ (2*16**(len(word)+1))
    def sym(word):return sum((Wd(''.join(w)) for w in set(permutations(word))),sp.zeros(16))
    I=sp.eye(16);s=Wd('')[0,0];r=Wd('R')[0,0]
    assert Wd('')==s*I and Wd('R')==r*I
    H4=s*r*I-Wd('BB')
    K6=-Wd('BBBB')+s*sym('BBR')-s*s*Wd('RR')
    H6=K6-r*H4
    C=2*s*Wd('RR')-sym('BBR')
    D=s**3*Wd('RRR')-s*s*sym('BBRR')+s*sym('BBBBR')-Wd('BBBBBB')
    H8=D-r*H6+(C*H4+H4*C)/2
    rows=exact()
    for n,H in [(4,H4),(6,H6),(8,H8)]:
        assert H==H.T
        assert [str(v) for v in gaps(np.array(H.tolist(),object))]==rows[n-1]['gaps']
    # Particle-hole maps a normal-ordered p-creator,q-annihilator
    # monomial to its adjoint, at top degree, with sign
    # (-1)^(p*q+p(p-1)/2+q(q-1)/2) = (-1)^((p+q)/2).
    # For a real Hermitian coefficient matrix, PH-even removes top degree
    # 2 mod 4. Z4 requires (p-q) divisible by4.
    filters=[]
    for n in (2,4,6,8):
        cases=[]
        for p in range(n+1):
            q=n-p
            if (p-q)%4:continue
            sg=(-1)**(p*q+p*(p-1)//2+q*(q-1)//2)
            assert sg==(-1)**(n//2)
            cases.append([p,q,sg])
        filters.append(dict(degree=n,charge_allowed=cases,real_PH_even_top_degree_survives=bool(n%4==0)))
    # q^4 is an independent eighth-degree invariant: on singlet rungs
    # C=144, S²=0, quartet offdiagonal, so diagonal span only {1,q²}.
    q=list(range(-8,9,2));M=sp.Matrix([[1,k*k,k**4] for k in q]);assert M.rank()==3
    return dict(s=str(s),r=str(r),H4_gaps=rows[3]['gaps'],H6_gaps=rows[5]['gaps'],H8_gaps=rows[7]['gaps'],
        filters=filters,q4_singlet_rank=M.rank(),scope='exact four-flavor replay; any real Hermitian PH-even effective Hamiltonian with CAR degree<=6 and Z4 has no genuine degree6 term, hence previous Spin10 quartic invariant closure through sixth order; degree8 allows new q^4, not proof it is generated')
if __name__=='__main__':print(json.dumps(run(),indent=2))
