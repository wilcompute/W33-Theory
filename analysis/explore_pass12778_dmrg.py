r"""Pass 12778 (5): is the vertex-lattice Z3 clock (3-state quantum Potts) transition first order?  iDMRG on infinite triangular cylinders.
H = -J sum_<ij> (Z_i Z_j^dag + h.c.) - g sum_i (X_i + X_i^dag) on the triangular lattice (the Pass 12774/12775 vertex lattice: bonds (1,0),
(0,1), (1,1)), Z3 symmetry conserved, circumference W = 3..6, bond dimension chi.  For each W, scan g/J and record the MPS correlation length
xi (transfer-matrix gap), entanglement entropy S and energy density e(g).  Continuous transition: xi_max grows ~ W and dE/dg stays smooth.
First order: xi_max saturates at the (finite) correlation length and de/dg jumps (latent heat), with the jump persisting in W.
usage: py -3 analysis/explore_pass12778_dmrg.py W chi   (writes data/explore_pass12778_dmrg_W{W}.json)"""
import json, os, sys, time, warnings, logging
import numpy as np
warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)
from tenpy.networks.site import ClockSite
from tenpy.models.lattice import Triangular
from tenpy.models.model import CouplingMPOModel
from tenpy.networks.mps import MPS
from tenpy.algorithms import dmrg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


class Clock3Tri(CouplingMPOModel):
    def init_sites(self, p):
        return ClockSite(q=3, conserve="Z")

    def init_lattice(self, p):
        W = p.get("W", 3)
        return Triangular(2, W, self.init_sites(p), bc=["periodic", "periodic"], bc_MPS="infinite")

    def init_terms(self, p):
        J, g = p.get("J", 1.0), p.get("g", 2.6)
        for u in range(len(self.lat.unit_cell)):
            self.add_onsite(-g, u, "Z")
            self.add_onsite(-g, u, "Zhc")
        for u1, u2, dx in self.lat.pairs["nearest_neighbors"]:
            self.add_coupling(-J, u1, "X", u2, "Xhc", dx, plus_hc=True)


def run(W, chi, g, psi=None):
    M = Clock3Tri(dict(W=W, J=1.0, g=g))
    if psi is None:
        psi = MPS.from_product_state(M.lat.mps_sites(), [0] * M.lat.N_sites, bc="infinite")
    p = dict(mixer=True, max_E_err=1e-9, max_S_err=1e-6, max_sweeps=60, min_sweeps=8,
             trunc_params=dict(chi_max=chi, svd_min=1e-10), chi_list={0: min(32, chi), 6: min(96, chi), 12: chi})
    info = dmrg.run(psi, M, p)
    return dict(g=g, E=float(info["E"]), xi=float(psi.correlation_length() / 2), S=float(np.mean(psi.entanglement_entropy())),
                chi_reached=int(max(psi.chi))), psi


if __name__ == "__main__":
    W = int(sys.argv[1]); chi = int(sys.argv[2])
    gs = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else list(np.round(np.arange(2.0, 3.41, 0.1), 3))
    rows = []; psi = None
    out_path = os.path.join(ROOT, "data", f"explore_pass12778_dmrg_W{W}.json")
    for g in gs:
        t0 = time.time()
        row, psi = run(W, chi, g, None)
        rows.append(row)
        print(f"W={W} chi={chi} g/J={g:.3f}: e={row['E']:.8f} xi={row['xi']:.3f} (lattice columns) S={row['S']:.4f} chi={row['chi_reached']} ({time.time()-t0:.0f}s)", flush=True)
        json.dump(dict(W=W, chi=chi, rows=rows), open(out_path, "w"), indent=1)
    e = np.array([r["E"] for r in rows]); gg = np.array([r["g"] for r in rows])
    de = np.gradient(e, gg); d2 = np.gradient(de, gg)
    k = int(np.argmax([r["xi"] for r in rows]))
    summ = dict(g_at_xi_max=float(gg[k]), xi_max=rows[k]["xi"], max_abs_d2e=float(np.abs(d2).max()), g_at_max_d2e=float(gg[int(np.argmax(np.abs(d2)))]))
    json.dump(dict(W=W, chi=chi, rows=rows, summary=summ), open(out_path, "w"), indent=1)
    print("summary:", summ, flush=True)
