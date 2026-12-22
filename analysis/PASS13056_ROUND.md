# Pass 13056: a nucleophobic QCD axion is excluded by K → πa with the model's own flavour rotations, so the baryogenesis source must be a sub-meV ALP; the up-partner contact term is automatically aligned; zero-mode localisation cannot give κ < 1; the paper's de Sitter minimum does not survive an isotropic base

Claude track, 21 December 2026. Follows [Pass 13055](PASS13055_ROUND.md). Scripts: `analysis/toe_pass13056.py`,
`analysis/toe_pass13056_ds.py` (uses the authors' `check_minimum.py` from the arXiv:2612.30255 supplement, fetched to a scratch folder and
not committed); data `data/toe_pass13056*.json`. No new parallel commits.

## 1. The nucleophobic axion (full test)

Nucleophobia needs c_u = 2/3 and c_d = 1/3 (Di Luzio et al.), i.e. Peccei–Quinn charges on the first-family partners with X_u = 2X_d. In this
model a partner's PQ charge passes to the light quark through the seesaw. Family-dependent charges then induce
c_sd = c_d |(R†PR)₁₂|, with R the down-sector rotation of the fitted mass matrices (tree level, both chiralities).

| PQ charge on clock partner | \|c_sd\| | F_sd = 2f/\|c_sd\| at f = 1.08e8 GeV | NA62 (F_sd > 1.6e12 GeV) |
|---|---|---|---|
| 0 (first family; needed for nucleophobia) | 0.073 | 3.0e9 | **excluded, ×540** |
| 1 | 0.073 | 3.0e9 | excluded |
| 2 (third family) | 1.05e−4 | 2.1e12 | allowed, but not nucleophobic |

NA62 bound: [CERN record 2956235](https://cds.cern.ch/record/2956235), [arXiv:2503.05865](https://arxiv.org/abs/2503.05865).

**A nucleophobic QCD axion is excluded in this model.** With the O(1) kinetic-misalignment factor (ρ/s = C m_a Y, C = 1–2), a
dark-matter-saturating QCD axion would anyway sit at 53–105 meV, inside the supernova exclusion for ordinary couplings. **The
baryogenesis source must be an axion-like particle** (mass ≲ 1 meV at f = 8e8 GeV, ≲ 60 meV at f = 1e8 GeV). The draft is updated.

## 2. The contact term is automatically aligned (strong CP)

If the heaviest up partner is replaced by a contact term (Pass 13055), G162 acts irreducibly on the families. So the only invariant family
bilinear is the identity (Schur), and the contact term adds c/Λ · 𝟙 to the inverse partner masses. It is **real and diagonal in every
basis**, so it cannot spoil the alignment that keeps θ̄ ≈ 0. Its side effects on the other two entries are S₁/S₀ = 1.9e−3 and
S₂/S₀ = 4e−6, below their errors (the charm mass is known to 1.8%). **The M-theory route costs nothing in flavour or strong CP.**

## 3. Localisation by bulk masses cannot give the S hierarchy

Zero-mode overlaps f_q = √(2qa/(e^{2qa} − 1)) (flat for q = 0), with the first step fixed at 6.27:

| charges | 0,1,2 | 1,2,3 | 2,3,4 | 1,2,4 | 0,2,4 |
|---|---|---|---|---|---|
| κ | 1.16 | 1.023 | 1.009 | 2.06 | 1.16 |

Every integer charge set gives κ ≥ 1.009, against the data's 0.973 ± 0.007 (more than 5σ). The normalisation factors make later steps
**longer**, while the data need them **shorter**. With Passes 13047 (Gaussian overlaps) and 13052 (near-fixed-point), the
localisation-type mechanisms are excluded. κ < 1 is characteristic of a suppression that weakens toward lower scales, like a coupling that
grows in the infrared.

## 4. The paper's de Sitter minimum and an isotropic base

**Control:** the authors' potential reproduces their minimum (energy 1.00685e−3 D_ref against their 1.00684e−3; X/Y = 203.3; smallest Hessian
eigenvalue 0.016).

**Isotropic base (X = Y):** a hexagonal base needs X = Y at least. Imposing it in the same potential:
- with their fluxes, a stationary-point solve from five starts around their point **runs away to infinite volume**;
- a scan of 20 flux choices (n₁ = n₂ ∈ {2/3, 4/3, 2, 8/3}, g_eff ∈ {8e3 … 1.6e5}, three starts each) finds **no positive local minimum**.
  All run away.

Their mechanism relies on the anisotropic balance V₂ = V_wall + V₁ (their eq. 1.6), in which the wall's magnetic energy depends only on X.
**A hexagonal de Sitter version needs a rotation-symmetric wall field and flux set, i.e. a new construction, not a re-tuning.** Not built.

## Status

| item | verdict |
|---|---|
| nucleophobic axion | excluded (K → πa ×540); source must be an ALP |
| kinetic-misalignment factor | QCD-axion DM window 53–105 meV, SN-excluded either way |
| contact term | automatically aligned (Schur); M-theory route costs nothing in flavour or strong CP |
| S from localisation | excluded (κ ≥ 1.009) |
| hexagonal de Sitter | the paper's mechanism fails for X = Y (20 flux choices, runaway); needs a new symmetric wall/flux construction |

This is not a theory of everything.
