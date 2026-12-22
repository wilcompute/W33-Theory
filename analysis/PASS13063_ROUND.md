# Pass 13063: both U(1) factors are anomalous and must be massive (Stueckelberg)

Claude track, 21 December 2026. Follows [Pass 13062](PASS13062_ROUND.md). Script: `analysis/toe_pass13063.py`, data `data/toe_pass13063.json`.

With T = 1 (odd lattice, a = (3,1)), the abelian conditions a.b = -(1/6) sum q^2 and b.b = (1/3) sum q^4 have no integer solution for either factor:

| factor | a.b | b.b | integer b |
|---|---|---|---|
| U(1)' (nine 27s, charge +-1) | -40.5 | 81 | none |
| U(1)'' (six singlets, charge 2) | -4 | 32 | none |

**Both U(1)s are anomalous and must become massive through Green-Schwarz axions (Stueckelberg).** This is standard for heterotic line bundles.

Consequence for Pass 13050, where the partner 10s come from the U(1)' flux: the flux sits on a massive U(1). That is common in magnetised compactifications, and the 6D index counting of zero modes is unchanged. The flux-induced Stueckelberg mass and the mixed anomalies with E6 and E7 (which fix the axion couplings) are not computed here.

Not done this pass (context limit): lattice gravity with the lapse, the draft read-through, a native hexagonal de Sitter construction, the calibration rerun.

This is not a theory of everything.
