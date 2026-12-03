# All weak first-Chern components of the repaired native toron family

Gap removal is not enough for a charge-preserving bulk bridge. Over the four-torus, a charge-resolved occupied bundle can carry six first-Chern components and additional degree-four data. The preceding repaired native kernel's z/time winding only tests one component.

For r=2, m=1.5, mask 7140 and amplitude .035, use charged primitive toron angles (u,v,z,t) and the numerical all-angle gap envelope in the companion result. A zero at t=0 can be studied with the spatial chiral block D; factoring out its constant interior Schur determinant preserves the winding. At t=π the spatial mass is strictly positive in the gamma-five rotated numerical range, so that half of the time clutching has trivial winding. In the time-strip clutching of the occupied subbundle, the first Chern number along (a,t) is thus the winding of D along a, up to the common orientation sign (here minus). Pullback from charged primitive angles to physical angles multiplies a two-torus Chern number by q².

To vary u or v, gauge the uniformly distributed transverse angle to the seam, giving a two-term Laurent pencil there. Independent generalized polynomial eigensolves give winding triples (u,v,z), in order q=1,−4,2,−3,6:

    (0,0,1), (0,0,−4), (0,0,2), (0,0,−3), (0,0,6).

The nearest normalized homogeneous root separation from the unit circle in these calculations exceeds .2329. Counts use numerical generalized eigenvalues, not directed-rounding algebra. The full positive gap ensures the Chern counts do not depend on the remaining fixed toron positions. In the three spatial-only directions, take t=0; the fixed onsite chiral involution exchanges occupied and unoccupied bundles and commutes with transition gauges. Thus their first Chern classes are equal and opposite; 2c1=0 implies c1=0 on each ordinary torus. This determines the native weak first-Chern data without diagonalizing a four-dimensional grid.

On the standard refined rectangular Wilson reference, x/time and y/time vanish by the same exchange symmetry on the z=0 slice (there is no z-axis Dirac sine at z=0, so its gamma matrix anticommutes with the other kinetic and Wilson matrices). Spatial-only components vanish as above, and prior matching directly measured identical z/time windings for all five charges. Therefore the two models match all **weak first-Chern** components charge by charge. This still does **not** equate the second Chern class or construct a local gapped four-toron interpolation. A full result should compute the degree-four invariant or construct a compatible bulk homotopy.

Reproduce with `OPENBLAS_NUM_THREADS=1 PYTHONPATH=../spin1_spectra_live_regge_native_winding python weak_chern_pencil.py`.

With c1 supported only in the z/time two-plane, c1²=0; hence degree-four ch₂=−c₂ here. Subject to rank matching, the next topological gate is one additional integer per charge. The time clutching also suggests computing the three-dimensional odd winding of the polar chiral block D(D†D)^(-1/2) at t=0 relative to the trivial t=π cap. For a true bulk comparison the relevant toron transition gauges, orientations, and quadrature error must be accounted for before assigning that integer.
