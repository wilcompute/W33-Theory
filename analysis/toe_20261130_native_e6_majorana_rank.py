"""Audit the minimal sterile Majorana repair of the native E6 neutral block."""
from pathlib import Path
import json

import numpy as np
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8-sig"))


def check_native_cubic():
    fields = load("toe_20261129_native_E6_mass_derivation.json")["fields"]
    names = dict(zip((0, 4, 12, 20, 24), ("S", "nc", "Hd", "L", "Hu")))
    assert all(fields[i]["name"] == name for i, name in names.items())
    terms = load("toe_20261129_native_E6_cubic_tensor.json")["terms"]
    neutral = [term for term in terms if all(i in names for i in term[:3])]
    assert sorted(neutral) == [[0,12,24,-1],[4,20,24,-1]]
    # The cubic contraction maps Sym²(27) to the 27-dimensional summand.
    # All three sterile bilinears have zero image in the actual native tensor.
    assert not any(sum(i in (0,4) for i in term[:3]) >= 2 for term in terms)
    return neutral


def neutral_matrix(A, Y, u, scale):
    """Order (S,N,Hd,Hu,L), after aligning the large singlet VEV."""
    families = Y.rows
    O = sp.zeros(families)
    SS, SN, NN = A[:families,:families], A[:families,families:], A[families:,families:]
    U, V = u*Y, scale*Y
    blocks = [[SS,SN,U,O,O],[SN.T,NN,O,O,U],[U,O,O,V,O],
              [O,O,V,O,O],[O,U,O,O,O]]
    return sp.Matrix.vstack(*(sp.Matrix.hstack(*row) for row in blocks))


def build():
    neutral = check_native_cubic()
    Y = sp.Matrix([[2,1,0],[1,3,1],[0,1,4]])
    B = sp.Matrix([[2,1,0],[0,3,1],[1,0,2]])
    N = sp.Matrix([[7,1,1],[1,8,0],[1,0,9]])
    u = sp.Rational(1,100)
    rows = []
    for r in range(4):
        S = sp.diag(*[sp.Integer(i+1) if i<r else 0 for i in range(3)])
        A = sp.BlockMatrix([[S,B],[B.T,N]]).as_explicit()
        assert A.det()
        M = neutral_matrix(A,Y,u,11)
        heavy, mix = M[:12,:12], M[:12,12:]
        light = -mix.T*heavy.inv()*mix
        expected = -u**2*Y*(A.inv()[3:,3:])*Y.T
        assert light == expected and light.rank() == r and M.rank() == 12+r
        rows.append({"sterile_SS_rank":r,"heavy_rank":heavy.rank(),"light_rank":light.rank(),
                     "full_exact_nullity":15-M.rank()})
    # Exact aligned-family factorization. Signed eigenvalues are never used as masses.
    X = sp.Matrix([[7,2],[2,3]])
    A = sp.kronecker_product(X,Y)
    M = neutral_matrix(A,Y,u,11)
    light = -M[12:,:12]*M[:12,:12].inv()*M[:12,12:]
    assert light == -u**2*X.inv()[1,1]*Y
    scales = []
    one = sp.ones(1)
    for magnitude in (1,10,100):
        A1 = sp.Matrix([[2,1],[1,3]])*magnitude
        full = neutral_matrix(A1,one,u,10*magnitude)
        singular = np.linalg.svd(np.asarray(full,dtype=float),compute_uv=False)
        estimate = float(u*u*A1.inv()[1,1])
        error = abs(singular[-1]/estimate-1)
        assert error < 1e-3/magnitude**2
        scales.append({"heavy_scale":magnitude,"mass_smallest":float(singular[-1]),
                       "zero_energy_schur_magnitude":estimate,"relative_error":float(error)})
    return {"status":"PASS","neutral_native_terms":neutral,"sterile_bilinears_in_cubic_kernel":3,
            "exact_rank_cases":rows,"aligned_family_repair_light_matrix_proportional_to_Y":True,
            "takagi_numerical_controls":scales}


if __name__ == "__main__":
    print(json.dumps(build(),indent=2))
