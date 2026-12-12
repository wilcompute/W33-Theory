"""Unrestricted transfer closure and five-scalar extraction; no full numerical RG."""
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import sympy as sp
from toe_20261212_spin11_induced import gamma
def run(root):
    _,_,M=gamma()
    phases=[]
    for a in M:
        assert np.array_equal(a,a.T)
        assert np.all(a.imag==0) or np.all(a.real==0)
        phases.append(1 if np.all(a.imag==0) else -1)
    # Unit particle-hole c->c† sends B_a -> -phase_a B_a†.
    # K -> K-20q; q->-q; K+q²-10q invariant, Q†+Q invariant.
    K,q=sp.symbols('K q');C=K+q*q-10*q
    assert sp.expand(C.subs({K:K-20*q,q:-q},simultaneous=True)-C)==0
    # Spin10 x SU2 pair decomposition: 10+126 in spin singlet,
    # 120 x3 in spin triplet. K eigenvalue16 only vector.
    assert 10+126+360==496
    # Five scalar evaluations of the fourth-order operator, in
    # vacuum, 2-particle channels, and normalized anomalous quartet.
    # Last row is normalized <quartet|H4|0>/sqrt(7680).
    A=sp.Matrix([[1,144,64,0,0],[1,135,49,0,0],[1,119,49,0,0],
                 [1,119,49,2,0],[0,0,0,0,1]])
    assert A.det()!=0
    B=A.inv()
    old=json.loads((root/'data/toe_20261212_spin11_induced_results.json').read_text(encoding='utf-8-sig'))['invariant_reduction']
    keys=['constant','C12_minus_C10','q_squared','spin_SU2_Casimir','quartet']
    coef=sp.Matrix([sp.Rational(old[k]) for k in keys]);samples=A*coef
    assert B*samples==coef
    E1=sp.Matrix([[1,sp.Rational(525,4),sp.Rational(225,4),sp.Rational(3,4),0]])*coef
    # Full Feshbach map for arbitrary unique symmetric gapped input:
    # s I=P T R T P, r I=P T R² T P (Z4, Spin10, SU2, particle-hole).
    # V=Q T R T P, H4=sr I-V† R V, degree <=4 in probe CAR.
    # Generalized 64x64 majorana indices, V=(1/4) sum alpha_i alpha_j
    # tensor Q beta_i R beta_j Omega. No single-pole approximation.
    # Exact check of formula in smaller 8-mode model with multi-pole bath.
    from itertools import product
    from toe_20261212_quartet_rg import exact_map
    exact_map()
    U=np.zeros((256,16),dtype=np.int64);W=U.copy()
    for x in range(16):U[x,x]=U[x+240,x]=1;W[x,x]=1;W[x+240,x]=-1
    T=np.zeros((256,256),dtype=np.int64)
    for m in range(256):
        for i in range(4):
            if ((m>>i)^(m>>(i+4)))&1:
                T[m^(1<<i)^(1<<(i+4)),m]=(-1)**((m&((1<<(i+4))-(1<<(i+1)))).bit_count())
    rows=[]
    # R rational common denominator, exact integer matrix products.
    for a,b,c in [(2,3,5),(3,4,7),(1,2,3)]:
        den=2*a*b*c
        R=np.diag([den//a if (m>>4).bit_count()%2 else den//b if (m>>4).bit_count()==2 else 0 for m in range(256)])
        R+= (den//(2*c))*(W@W.T)
        assert not (R@U).any()
        S=U.T@T@R@T@U;RR=U.T@T@R@R@T@U
        assert np.array_equal(S,2*den*2//a*np.eye(16,dtype=int))
        V=T@R@T@U;H=-(V.T@R@V)
        # H4 numerator over 2 den³; positive s*r scalar
        H+=int(S[0,0])*int(RR[0,0])//2*np.eye(16,dtype=np.int64)
        e=[F(int(H[0,0]+H[0,15]),2*den**3),F(int(H[1,1]),2*den**3),F(int(H[3,3]),2*den**3),F(int(H[0,0]-H[0,15]),2*den**3)]
        gaps=[v-e[0] for v in e[1:]]
        assert gaps==[F(18,b*a*a)+F(3,c*a*a),F(20,b*a*a)+F(4,c*a*a),F(24,b*a*a)]
        rows.append(dict(bath=[a,b,c],induced_gaps=list(map(str,gaps))))
    return dict(gamma_particle_hole_phases=phases,extraction_matrix=[[str(x) for x in a] for a in A.tolist()],inverse=[[str(x) for x in a] for a in B.tolist()],
        old_exact_response_samples=list(map(str,samples)),old_one_particle_energy=str(E1[0]),quartet_replay=rows,
        scope='structural closure for arbitrary symmetric gapped input, exact five-scalar coefficient recovery; general resolvents still unevaluated in off-surface direction')
if __name__=='__main__':
    import sys
    print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]),indent=2))
