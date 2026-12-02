r"""Pass 12780 (5): phenomenology of N-dressed triality RPV.  The SM code allows L Q d^c and L L e^c only with nu^c attached: L Q d^c N^2
(holomorphic, n = 2) or with N^1 for the conjugate structure (n = 1).  If nu^c gets a VEV, lambda'_eff ~ (v_N / M)^n.  The standard one-loop
lambda' neutrino mass (b-sbottom loop, order of magnitude) m_nu ~ (3 / 8 pi^2) lambda'^2 m_b^2 / m_susy.  Solve for v_N giving the
atmospheric scale m_nu = 0.05 eV for m_susy = 1-10 TeV and M = M_GUT, M_Pl(reduced); compare with the type-I seesaw scale
M_R = y^2 v^2 / m_nu (y = 1, v = 174 GeV).  Order-of-magnitude only.
usage: py -3 analysis/explore_pass12780_nudressed.py"""
import json, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
mnu = 0.05e-9; mb = 4.18; v = 174.0
MR = v ** 2 / mnu
rows = []
for msusy in (1e3, 3e3, 1e4):
    lam = math.sqrt(mnu * 8 * math.pi ** 2 * msusy / (3 * mb ** 2))
    for Mname, M in (("M_GUT", 2e16), ("M_Pl,red", 2.4e18)):
        for nN in (1, 2):
            vN = M * lam ** (1 / nN)
            rows.append(dict(m_susy=msusy, lambda_prime=lam, M=Mname, n_N=nN, v_N=vN, v_N_over_MR=vN / MR))
            print(f"m_susy {msusy:.0e}: lambda' {lam:.2e}; M={Mname}, N^{nN}: v_N ~ {vN:.1e} GeV  (v_N / M_R(seesaw, y=1) = {vN/MR:.2f})")
print(f"type-I seesaw scale for y = 1: M_R ~ {MR:.1e} GeV")
json.dump(dict(M_R_seesaw=MR, rows=rows), open(os.path.join(ROOT, "data", "explore_pass12780_nudressed.json"), "w"), indent=1)
