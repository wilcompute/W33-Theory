# Minimum two-port support and erasure census

The minimum region that retains a conjugate logical pair is exactly 64 sites: both individual Pauli representatives have previous restricted lower bound 64, and a common signed support attains it. The new full census shows exactly nine normalized minimum-weight representatives, identical for X and Z. They all occupy 32 sites in each exclusive portion of the two balls and none of the 27 shared sites. Three use exactly two original propagation sites and six use three. Neither actual port center is needed for these shortest supports.

With all 161 exterior sites retained, no choice of zero or one of the ten propagation sites preserves a logical pair. Nine two-site choices do; they form a triangular prism on six active sites. Exactly the three matching edges of that prism admit a 64-site pair union; the six other edges need 84 or 90 sites. The full 1,024-mask access census finds 15 inclusion-minimal sets (nine pairs and six triples), all avoiding both original centers. Any three propagation-site erasures retain the pair, while exactly two choices of four erasures destroy it under the fixed-exterior condition. These are fixed-region facts, not an ambient decoding threshold.

From this directory use `PYTHONPATH=../../two_port_pascal_interface python -B two_site.py | cmp - two_site.txt`, and the same for `all_min.py` and `all_min.txt`.
