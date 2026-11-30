# Pass 12743 (Claude track): structure growth rules out the A+B′ axion merger; B′ survives with a geometric ultralight ALP

Script: `analysis/explore_pass12743_round.py` → `data/explore_pass12743_round.json`; tests: `tests/test_toe_pass12743.py` (4 pass).

## Budget (new input)
- **2025 string-spectrum simulations** (Kaltschmidt–Redondo–Saikawa–Vaquero 2502.02398) put 100% axion dark matter at 95–450 μeV. With Ω ∝ m^−1.17, A's 230 μeV axion is then **36%–219%** of the dark matter. The older 19% is superseded, and the top of the range would overclose.
- **Closure:** with B-mesogenesis at 20–50%, the merged model needs the axion at 50–80%. That corresponds to 100%-mass values of 127–190 μeV, which lie inside the simulated range.

## 1. Growth test (CMB-normalised; DESI CPL χ², 7 RSD fσ8 points, KiDS-Legacy S8)

| model | f | β | fβ | DESI χ² | S8 | Δχ² RSD | Δχ² KiDS | total vs ΛCDM |
|---|---|---|---|---|---|---|---|---|
| merger (best case: k = 3, p = 1/2) | 0.36 | 0.41 | 0.15 | 1.96 | 0.856 | +0.3 | +5.6 | **+1.5** |
| merger k = 7 | 0.36 | 0.53 | 0.19 | 1.90 | 0.863 | +0.4 | +8.0 | +4.0 |
| merger k = 7 | 0.50 | 0.53 | 0.27 | 2.11 | 0.898 | +4.3 | +25.8 | +25.9 |
| merger, any | 0.80 | ≥ 0.41 | ≥ 0.33 | — | ≥ 0.99 | — | — | ≥ +162 |
| B′ non-axion | 0.50 | 0.12 | 0.06 | 2.38 | 0.833 | −0.2 | +0.1 | **−4.1** |
| B′ non-axion | 0.50 | 0.20 | 0.10 | 1.81 | 0.843 | −0.2 | +1.9 | −2.8 |
| B′ non-axion | 0.80 | 0.12 | 0.10 | 1.80 | 0.843 | −0.2 | +1.9 | −2.8 |

- **Merger excluded:** a modulus coupling β = √(2/k)·p is 0.4–0.8. With the axion at ≥ 36%, fβ ≥ 0.15, which raises S8 by 3–10%. Every merger point is worse than ΛCDM overall. This reverses the Pass 12742 conclusion, which used the outdated 19%.
- **Window:** DESI wants fβ ≳ 0.06 and S8 wants fβ ≲ 0.12. B′ survives inside it.

## 2. Varying constants
- **Field motion (best merger point):** dφ/dN = 0.43 today, Δφ = 0.056 since z = 0.16 and Δφ = 0.10 since z = 2.
- **Bounds on d ln α/dφ:**
  - Yb⁺ clocks (2014): 7×10⁻⁷;
  - newest PTB Yb⁺ clock (unconfirmed): 8.5×10⁻⁹;
  - Oklo: 1.8×10⁻⁷;
  - quasars: 1×10⁻⁵.
- **KSVZ leak:** a field-theory KSVZ quark with M_Q = y f_a(φ) leaks 3–4×10⁻⁴ through its threshold, which is 3–4 orders of magnitude too much.
- **Consequence:** any φ-dependent decay constant must be geometric, with no KSVZ quarks and the modulus absent from every SM gauge kinetic function. That holds for B′'s ALP too.

## 3. Decay-constant drift
- **Size of the drift:** a coupled QCD axion's mass falls by a factor of 2–5 between the QCD epoch and today. This is because the coupling drives φ during matter domination.
- **Haloscope target:** if f_a = μ0 at the QCD epoch, the target today is 42–126 μeV (10–30 GHz).
- **Moot:** growth excludes the merger, so A's uncoupled axion stays at 230 μeV and 55.6 GHz.

## 4. B′'s coupled component, rebuilt (extra)
- **What it is:** an ultralight *geometric* ALP with f(φ) and a φ-independent confining scale.
- **Parameters:**

  | m | f needed for 50% of DM | Λ_h |
  |---|---|---|
  | 10⁻²⁰ eV | 2×10¹⁶ GeV | 0.5 keV |
  | 10⁻¹⁰ eV | 7×10¹³ GeV | 3 MeV |

  The f values are string-natural.
- **Naturalness:** there is no problem, because only f moves.
- **Coupling needed:** β = 0.12–0.20, i.e. p√(2/k) in that range (p ≈ 0.1–0.25 for k = 3).

## 5. Ternary per joule
- **Minimum Eb/N0 vs Shannon:**

  | R (bit/dim) | Shannon | PAM2 | PAM3 | PAM4 |
  |---|---|---|---|---|
  | 0.25 | −0.82 dB | −0.79 dB | −0.81 dB | −0.81 dB |
  | 0.5 | +0.00 dB | +0.19 dB | +0.08 dB | +0.06 dB |
  | 0.9 | +1.40 dB | +3.20 dB | +1.77 dB | +1.67 dB |
  | 1.0 | +1.76 dB | impossible | +2.25 dB | +2.11 dB |
  | 1.4 | +3.28 dB | impossible | +4.82 dB | +4.01 dB |
- **Power-limited links** (deep space, R ≤ 0.5): binary is within 0.2 dB of the limit, so ternary is pointless there.
- **Bandwidth-limited wires** (R ≈ 0.9–1.2): ternary saves 1.4+ dB over binary and is within 0.15–0.3 dB of PAM4. That is where PAM3 ships: GDDR7, 100BASE-T1/1000BASE-T1 automotive Ethernet and USB4 v2.

## Status
- **Completions:** A, with an uncoupled axion at 230 μeV now at 36–219% of the dark matter, and B′, with a geometric ultralight ALP and fβ ≈ 0.06–0.12.
- **Retired:** the merger and the hybrid.
- **Budget pressure on A:** completion A needs the axion fraction ≤ 100%. That needs the 100%-mass to lie in 95–230 μeV, roughly the lower half of the 2025 range.

Sources: 2502.02398; Hoof–Riess–Marsh 2108.09563; KiDS-Legacy 2503.19441; DES Y6 2602.10065; PTB Yb⁺ clocks (oar.ptb.de), Huntemann et al. 1407.0164; Rambus PAM3.
