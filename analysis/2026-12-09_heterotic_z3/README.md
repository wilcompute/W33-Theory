# Pass 12812: exact Z3 E8 shift and Wilson-line root probe

This pass is an executable lattice certificate for the next heterotic
orbifold attack.  It does not claim a complete Standard-Model vacuum.

## Result

- The 240 roots of E8 are generated exactly.
- Shift `V = (0,0,0,0,0,1,1,2)/3` fixes 78 roots.
- The surviving root graph splits into components of sizes 72 and 6.
- Thus this shift gives an exact `E6 x A2` root commutant in E8.
- Enumeration of order-three candidates finds 1,120 shifts with the same
  `E6 x A2` component sizes.
- A finite pair search over two Wilson candidates leaves 24 residual roots
  for explicit candidate pairs.

## Reproduction

```bash
python analysis/explore_pass12812_heterotic_z3.py
python -m pytest tests/test_toe_pass12812.py -q
```

The output is written to
`data/explore_pass12812_heterotic_z3.json`.

## Explicit scope

This certificate establishes only a root-lattice commutant and exact
candidate pair counts.  It does not establish:

- a massless heterotic spectrum,
- three complete chiral generations,
- a hypercharge normalization,
- k2, k3, or kY Kac-Moody levels,
- chirality, Yukawas, or string thresholds.
