# Interacting compensator: RG matching and a mixed-threshold blind spot

This extends the preceding affine-compensator check in [forward_link_clock_and_scale/scalar](../../forward_link_clock_and_scale/scalar/README.md). A source derivative of a mass is a point-probe scalar charge; a derivative of a fixed-unit dimensionless ratio diagnoses nonuniversal scaling. Neither is a graviton derivation.

## A one-loop matched charge, not a choice of scale

Take SU(3) with two massive Dirac fundamentals and pure Yang–Mills below both physical mass thresholds. Use a slowly varying positive compensator chi and s = ln chi. To one-loop leading-log order, beta(g) = -b g^3/(16 pi^2) with b_UV = 29/3 and b_IR = 11. Continuity of the inverse coupling at each threshold gives

    Lambda_IR^11 = Lambda_UV^(29/3) (m1 m2)^(2/3),
    d_s ln Lambda_IR = [(29/3) d_s ln Lambda_UV + (2/3) d_s ln(m1 m2)]/11.

This is the beta-function contribution to the soft response, including operator mixing across the mass thresholds: in inverse-coupling normalization a unit compensator shift produces the change of b across the threshold. In particular a truly co-moving boundary with fixed g(z chi; chi) gives d_s ln Lambda_UV = 1, whereas fixing g at an absolute reference scale gives zero. With m_i proportional to chi, the two prescribed theories give respectively 1 and 4/33 for the low-energy charge. Compared with an external reference point mass proportional to chi, the relative charges are 0 and -29/33. Re-evaluating the *same* fixed-boundary running coupling at z chi leaves Lambda_UV unchanged, so is not a repair. A pure-glue mass proportional to Lambda_IR inherits the leading result in the decoupling limit, with omitted higher-loop matching and inverse-heavy-mass effects.

## Exact one-loop blind spot in the marginal test

Compare the homogeneous mass matrix diag(chi, 2 chi) with the mixed matrix
[[chi, mu], [0, 2 chi]], mu > 0 an explicitly fixed Dirac mass. The two heavy fields have identical gauge charges, so biunitary diagonalization preserves their vector currents and physical masses are the singular values. Both determinants are 2 chi^2. Thus the entire one-loop marginal threshold and its derivative, not just its value at a point, are blind to the fixed off-diagonal deformation. This is a failure of inferring the **whole quantum scale identity** from matched zero-momentum gauge coupling, not a contradiction of the leading pure-glue scalar charge above.

Couple an external Abelian vector source identically to both fields. The one-loop vacuum polarization slope at zero momentum, after subtracting the constant term, is proportional to Tr[(M†M)^(-1)] (common charge, color multiplicity and Feynman-parameter integral 1/30). The trace is 5/(4 chi^2) in the homogeneous case and 5/(4 chi^2) + mu^2/(4 chi^4) in the mixed case. The ratio of slopes is 1 + mu^2/(5 chi^2); its logarithmic derivative is -2 mu^2/(5 chi^2 + mu^2), e.g. -2/21 at chi = 2 mu. Equivalently the dimensionless slope measured in compensator units chi^2 retains chi dependence. Specify no independent higher-derivative source contact at UV matching, or read the same result from the heavy contribution to the dispersive moment in the weakly coupled regime. The external source avoids inferring that an on-shell pure-gauge equation-of-motion-redundant operator alone measures the slope. Gauge corrections beyond the heavy one-loop determinant, derivative-dependent compensator backgrounds and fully dynamical quantum gravity are not included.

The practical gate is to match an independent inverse-mass moment alongside the logarithmic determinant. For two positive masses, the product and sum of inverse squares recover their unordered pair; requiring both to scale homogeneously in an interval enforces homogeneous singular values there, though it does not constrain all interaction matrices or derivative couplings. Evidence: run python replay.py (SymPy). Primary context: [Nitti–Piazza](https://arxiv.org/abs/1202.2105), especially the heavy-threshold trace-anomaly analysis, and [Ghilencea](https://arxiv.org/abs/1508.00595) on the distinct dilaton-dependent subtraction prescription.
