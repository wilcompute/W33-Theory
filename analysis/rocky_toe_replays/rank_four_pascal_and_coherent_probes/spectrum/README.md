# Soft transverse narrowing versus ultraviolet sidebands

Follow-on to the dressed Maxwell/plaquette-spin control. Use the dressed Hamiltonian $H(h)=H_0+hV$, where $H_0=(E^2+B^2)/2+\Delta\sum_p n_p$, and the rotated Pauli potential is $V=-\sum_p[Z_p\cos(2gB_p)\pm X_p\sin(2gB_p)]$. The sign is a dressing convention. The physical link potentials are real and $B$ is their lattice curl. Let $q_k$ be a transverse complex Fourier coordinate, at $k=(2\pi/L,0,0)$ polarized along $y$, with a free one-photon squared amplitude $1/(2\omega)$, where $\omega=2\sin(\pi/L)$. Its magnetic partner multiplies the coordinate by $\omega$ up to phase, giving the same normalized spectral variance.

Write $\epsilon_j=E_j-E_0$, $\sigma^2=(3L^3)^{-1}\sum_{k\ne0}\omega_k$, and $d=\exp(-2g^2\sigma^2)$. For an energy interval $I$ consider the weighted squared-frequency spread about the first-order center,
$$
R_I(h)=2\sum_{\epsilon_j\in I}\epsilon_j|\langle j|q_k|0\rangle|^2
    \left[\epsilon_j^2/\omega^2-(1+4hg^2d)\right]^2.
$$
The free energy weight summed over the spectrum, including the factor 2, is one. Replacing 2 by the inverse filtered energy weight leaves the leading coefficient unchanged when the window includes the free line.

The double commutator is $[H,[H,q_k]]=\omega^2q_k+hW_k$, where $W_k$ is the derivative of $V$ with respect to the conjugate Fourier coordinate. The order-$h^2$ coefficient is thus
$$
R_{I,2}=\frac{2}{\omega^4}\sum_{\epsilon_j\in I}\epsilon_j
  |\langle j|W_k-4g^2d\omega^2q_k|0\rangle_0|^2,
$$
evaluated in the free theory. The finite-volume soft-window boundaries avoid eigenvalues with spectral support; no error bound uniform in volume is asserted.

## What narrows and what doesn't

Take $I=(0,3.2\omega]$, $L\ge8$, and $\Delta>3.2\omega$. Spin flips cannot contribute. The spin-vacuum derivative contains $2g\sum_p(\partial_kB_p)\sin(2gB_p)$. Wick normal ordering gives a factor $d$, and the linear term equals the subtracted stiffness. Only three-photon states remain: each photon must have frequency at most $1.2\omega$, hence one of the six unit lattice momenta. The selected magnetic polarization is $z$. Momentum conservation and nonzero $z$ amplitudes leave $(x,x,-x)$ and $(x,y,-y)$, with inverse multiplicity factorials $1/2$ and $1$. The one-face magnetic creation coefficient has magnitude $\sqrt{\omega/(2L^3)}$ and the Fourier gradient has magnitude $\omega/\sqrt{L^3}$. Including the spatial sum and three-photon energy gives
$$
R_{(0,3.2\omega],2}=\tfrac98(2g)^8d^2\,\omega^2/L^6=O(L^{-8}).
$$
Without the filter, the one-spin states are orthogonal across faces, cost at least $\Delta$, and are unaffected by subtracting $q_k$. Using $\sum_p|\partial_kB_p|^2=\omega^2$ and the vacuum Gaussian expectation of $\cos^2(2gB_p)$ gives
$$
R_{(0,\infty),2}\ge 4g^2\Delta(1+e^{-8g^2\sigma^2})/\omega^2=\Omega(L^2)
$$
for nonzero $g$ and fixed positive $\Delta$. A gapped sideband can therefore dominate the unfiltered moment even when the low-energy coefficient narrows. The result does not establish a sharp pole at fixed nonzero detuning.

Run `python verify_soft_photon_narrowing.py` (NumPy) to reproduce `results.json`. The script enumerates momentum/polarization triples and verifies the scaling trends for $L=8$ through 64, not the finite-detuning dynamics.
