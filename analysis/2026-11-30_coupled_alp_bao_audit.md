# Radiation-era background audit of the coupled ALP distance fit

The published DESI covariance and a radiation-era integration both preserve the preferred distance-fit region of the coupled ALP model on the previously sampled grid. This is a fixed-acoustic-angle background test. Later parallel [Pass 12745](PASS12745_ROUND.md) has already combined the published covariance with supernovae, and [Pass 12748](PASS12748_ROUND.md) reports the wider joint fit. The additional control here changes the background treatment used in those passes.

## Re-score and re-solve independently

- Re-scoring the saved predictions from Pass 12744 changes the fixed-anchor ΛCDM score from \(28.529\) to \(25.620\). The same best grid point \((\lambda,\beta,f)=(0.9,0.10,0.5)\) changes from \(9.179\) to \(8.731\). The official order lists the radial Lyα datum before the transverse datum. Matching by observable and redshift reproduces the parallel re-score. [DESI DR2 measurement paper](https://arxiv.org/abs/2503.14738) · [Published compressed likelihood files](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2)
- Integrate the coupled scalar and cold matter from \(N=\log a=-19\) with radiation and the relativistic-to-massive neutrino background included in both Friedmann and Raychaudhuri. Obtain those uncoupled components once from CAMB. For \(\phi\) in reduced Planck units the interacting comoving mass scales as \(e^{\beta\phi}\) and the potential as \(e^{-\lambda\phi}\). Use the model background to integrate distances and sound horizons at fixed CAMB recombination and drag redshifts. Calibrate the small integration offset by ratios to the fiducial CAMB solution. The uncoupled control reproduces the acoustic and distance integrals to fractional errors of \(1.85\times10^{-6}\) and \(1.72\times10^{-10}\) respectively. [CAMB background interface](https://camb.readthedocs.io/en/latest/results.html) · [Coupled scalar background](https://arxiv.org/abs/astro-ph/9908023)

## Results and boundary

With primordial bare \(\omega_c=0.1200\), the revised ΛCDM score is \(28.784\) and \(h=0.6740\). The best sampled coupled row has \((\lambda,\beta,f)=(0.9,0.06,0.8)\), \(h=0.67699\), and \(\chi^2=8.734\). It has \(\omega_c(z_\ast)=0.119457\) and a present coupled fraction \(0.79691\). Moving the radiation-era start to \(N=-22\) or \(N=-15\) changes its score by less than \(0.02\).

As a control, instead fix the comoving cold density at last scattering to \(0.1200\) and fit the bare coefficient with the acoustic angle. That same row gives \(8.889\). The \((0.9,0.10,0.5)\) row gives \(8.705\), so the ordering within the leading pair changes with the acoustic-density anchor. Their BAO preference survives both. These score differences compare fixed background calibrations, without parameter-volume penalties. A coupled Boltzmann calculation with recombination, perturbations, lensing, and the CMB likelihood is still required for inference. The output contains all sampled predictions and the two anchor controls.

Replay with python analysis/toe_20261130_coupled_alp_bao_audit.py.
