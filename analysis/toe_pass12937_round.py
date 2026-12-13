"""Pass 12937 (Claude track): string realisation of the quartic-zero completions with M_SS = mu0.
 (1) Green-Schwarz (GS) route for completion A's axion: an anomalous U(1)_A made massive by GS (Stueckelberg) eats mostly the closed-string axion
     when M_s >> v, leaving the open-string phase of phi as the QCD axion with f_a ~ v; anomalies are cancelled by GS, so no N_DW >= 11 floor
     (N_DW = 5 for A's (3,1,-1/3) + 2 (3,2,1/6) content). If the FI term is ~0, v ~ m_soft/(g_A q); PQ violation enters only through e^(-S) phi^k
     with S = 2 pi/alpha_A: need e^(-S) M_s^4 < 1e-10 chi_QCD.
 (2) LVS relations at m_soft = mu0: unsequestered m_3/2 ~ m_soft, M_s = sqrt(M_P m_3/2/W0); sequestered m_soft ~ m_3/2/sqrt(V).
 (4) Volume modulus: m_V ~ m_3/2/sqrt(V); width Gamma ~ m_V^3/(48 pi M_P^2) (Planck-suppressed, O(1) coefficient); decay temperature.
     Dark radiation from the shift-symmetric Higgs sector (the tan beta = 1 Kahler): 1208.3562 (1.56-1.74 sequestered), 1511.05447 (down to 0.14),
     JHEP09(2022)198 (no matter domination if decay to Higgses is fast); Planck Delta N_eff <~ 0.2-0.4.
 (3) A-row quality charge (resolves the Pass 12936 flag). (5) String-scale proton decay: tau ~ 1e35-1e36 yr (M/1e16)^4 for unsuppressed dim-6.
usage: py -3 analysis/toe_pass12937_round.py"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; mu0 = 3.33e10; chi = 0.0755 ** 4

# ---- (1) GS route
gs = {}
for gA in (0.5, 1.0):
    for q in (1, 3):
        fa = mu0 / (gA * q); gs[f"g_A {gA}, q {q}"] = dict(f_a=fa, m_a_ueV=5.69e12 / fa)
res["GS_axion"] = gs
for Ms in (2.8e14, 5.8e15):
    S = math.log(Ms ** 4 / (1e-10 * chi))
    res[f"GS_quality_Ms_{Ms:.0e}"] = dict(S_min=S, alpha_A_inv_min=S / (2 * math.pi))
    print(f"(1) GS quality at M_s = {Ms:.1e}: need instanton action S >= {S:.0f}, i.e. alpha_A^-1 >= {S / (2 * math.pi):.1f}")
print("(1) GS axion f_a = mu0/(g_A q):", {k: f"{v['f_a']:.1e} ({v['m_a_ueV']:.0f} ueV)" for k, v in gs.items()}, "; N_DW = 5 for A's content")

# ---- (2)/(4) LVS + moduli
lvs = {}
for W0 in (0.1, 1.0, 10.0):
    # unsequestered: m_3/2 = mu0
    V = W0 * MP / mu0; Ms = MP / math.sqrt(V); mV = mu0 / math.sqrt(V)
    G = mV ** 3 / (48 * math.pi * MP ** 2); Td = (90 / (math.pi ** 2 * 10.75)) ** 0.25 * math.sqrt(G * MP)
    # sequestered: m_soft = m_3/2/sqrt(V) = mu0
    Vs = (W0 * MP / mu0) ** (2 / 3); m32s = W0 * MP / Vs; Mss = MP / math.sqrt(Vs); mVs = m32s / math.sqrt(Vs)
    Gs = mVs ** 3 / (48 * math.pi * MP ** 2); Tds = (90 / (math.pi ** 2 * 106.75)) ** 0.25 * math.sqrt(Gs * MP)
    lvs[str(W0)] = dict(unseq=dict(V=V, M_s=Ms, m32=mu0, m_V=mV, T_decay=Td), seq=dict(V=Vs, M_s=Mss, m32=m32s, m_V=mVs, T_decay=Tds))
    print(f"(2/4) W0 {W0}: unsequestered M_s {Ms:.1e} (= sqrt(M_P mu0/W0) {math.sqrt(MP * mu0 / W0):.1e}), m_V {mV:.1e}, modulus decays at T ~ {Td:.2f} GeV; "
          f"sequestered M_s {Mss:.1e}, m_3/2 {m32s:.1e}, m_V {mVs:.1e}, T_decay ~ {Tds:.1e} GeV")
res["lvs"] = lvs
res["dark_radiation"] = dict(shift_symmetric_Higgs_sequestered="1.56-1.74 (1208.3562)", extended_Higgs="down to ~0.14 (1511.05447)",
                             fast_Higgs_decay="no modulus domination (JHEP09(2022)198)", planck_bound="0.2-0.4")

# ---- (5) proton decay at the string scale
need = [1e16 * (2.4e34 / 1e35) ** 0.25, 1e16 * (2.4e34 / 1e36) ** 0.25]
res["proton"] = dict(M_s_min_unsuppressed=need)
print(f"(5) unsuppressed string-scale dim-6 proton decay needs M_s >= {need[1]:.1e}-{need[0]:.1e} GeV (Super-K 2.4e34 yr)")

# ---- (3) A-row quality charge: GS available in a string completion only if FI ~ 0 and alpha_A^-1 >~ 25-30; otherwise the N_DW >= 11 floor
#      conflicts with A's three-multiplet unification content. Factor range (0.3, 1.0).
res["A_quality_factor"] = [0.3, 1.0]
print("(3) A quality factor applied to the ledger: 0.3-1.0 (GS route with FI ~ 0 and alpha_A^-1 >~ 27; else the floor breaks A's unification content)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12937_round.json"), "w"), indent=1)
print("wrote data/toe_pass12937_round.json")
