r"""Pass 12793 (3): colour holonomies as spin-1 rotations, and disclinations under colour-space locking.
If the three colours are the helicity states m = +1, 0, -1 of a colour spin-1 (code basis = spherical basis), a rotation by theta about the
quantisation axis is U = diag(e^{i theta}, 1, e^{-i theta}), diagonal in the code basis, and the Pass 12792 closed form gives
C_J(theta) = |A0 + A1 (1 + 2 cos 2 theta)|: theta = 60, 120 deg filter (tr U^2 = 0), theta = 90 deg cages (C_J = 1/120), theta = 0, 180 deg do nothing.
Real rotations in the code's Cartesian colour basis instead preserve sum_a q_a q_a (U^T U = 1) and never filter.  Checked against the exact class sum.
usage: py -3 analysis/explore_pass12793_rotation.py"""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12792_torus.py"), encoding="utf-8").read().split("zd = np.array")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12792_torus.py"), "__name__": "t"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
CJ, core = G["CJ_terms"], G["core"]; A0, A1 = 247 / 240, 245 / 240
rows = []
for deg in range(0, 181, 15):
    th = np.radians(deg); U = np.exp(1j * np.array([th, 0.0, -th]))
    exact = abs(CJ(U)); rows.append(dict(theta_deg=deg, C_J=exact, closed=abs(A0 + A1 * (1 + 2 * np.cos(2 * th))), trU=float(1 + 2 * np.cos(th)), trU2=float(1 + 2 * np.cos(2 * th))))
    print(f"theta {deg:3d} deg: C_J = {exact:.6f}  (closed form {rows[-1]['closed']:.6f})  tr U = {rows[-1]['trU']:+.3f}  tr U^2 = {rows[-1]['trU2']:+.3f}")
# disclination Frank angles of common lattices: lattice -> rotation of the minimal disclination
lat = {"triangular / hexagonal (C6)": 60, "triangular (C3)": 120, "square / cubic (C4)": 90, "C2": 180}
discl = {k: dict(theta_deg=v, C_J=abs(A0 + A1 * (1 + 2 * np.cos(2 * np.radians(v))))) for k, v in lat.items()}
print(discl)
json.dump(dict(rows=rows, disclinations=discl, max_closed_form_err=max(abs(r["C_J"] - r["closed"]) for r in rows)),
          open(os.path.join(ROOT, "data", "explore_pass12793_rotation.json"), "w"), indent=1)
# Phases of SU(3) + adjoint fermions on R^3 x S^1 (Cossu, Hatanaka, Hosotani, Noaki, PRD 89, 094509 (2014), Table I): static Wilson-line
# eigenvalue phases at the effective-potential minimum -> class sum.  Confined X: Haar (annealed -> neutral core, Pass 12792).
ph = {"A1 deconfined (0,0,0)": (0, 0, 0), "A2 deconfined (2pi/3)x3": (2 * np.pi / 3,) * 3, "B1 split (0,pi,pi)": (0, np.pi, np.pi),
      "B2 split (2pi/3,-pi/3,-pi/3)": (2 * np.pi / 3, -np.pi / 3, -np.pi / 3), "C reconfined (0,2pi/3,-2pi/3)": (0, 2 * np.pi / 3, -2 * np.pi / 3)}
phases = {k: dict(trU=complex(np.round(np.exp(1j * np.array(v)).sum(), 9)).__repr__(), trU2=complex(np.round(np.exp(2j * np.array(v)).sum(), 9)).__repr__(),
                  C_J=float(abs(CJ(np.exp(1j * np.array(v)))))) for k, v in ph.items()}
for k, v in phases.items(): print(k, v)
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12793_rotation.json"))); d["adjoint_QCD_R3xS1_phases"] = phases
json.dump(d, open(os.path.join(ROOT, "data", "explore_pass12793_rotation.json"), "w"), indent=1)
