# A matched real-time pulse for the Euclidean ambiguity

This design comparison evaluates the three previously published compatible
positive spectra (see [archived witness table](../../interacting_clock_and_causal_tides/photon/README.md)).
It is **not** a measurement of real-time propagation. Use the normalized EE
measure at the first Euclidean lag, so the implicit initial state is electric
and Euclidean-filtered, including the common bin filter. Carrying out the
physical test would require preparing or calibrating that source and evolving
it at the same q.

For duration u=qT and carrier speed v0, m normalized equal-duration box
pulses convolved into one duration T produce squared filter transfer
sinc[u(v-v0)/(2m)]^(2m), with sinc(x)=sin(x)/x. An exactly resonant atom
of electric weight f gives return at least f. A spectrum detuned by at
least δ gives return at most (2m/(uδ))^(2m). If the continuous part has a
bounded density ρ, Parseval bounds its return by
2π m ρ p_(2m)(m)/u, where p_(2m) is the Irwin–Hall density of the sum of
2m independent Uniform[0,1] variables. The verifier uses the exact rational
center coefficient. At v0=1.4 and u=128:

| Euclidean-compatible input | Rectangle m=1 | Triangle m=2 | Six-box envelope m=6 |
|---|---:|---:|---:|
| Continuous, entirely outside [1.15,1.65] | 0.00066334 | 0.00015784 | 1.26e-9 |
| Continuous, entirely inside [1.15,1.65] | 0.207186 | 0.265049 | 0.350752 |
| Pole plus continuous | 0.984241 | 0.984238 | 0.984238 |

The rectangle gives the cleanest in-band separation among these tested
examples. Convolving windows trades nearby-continuum resolution for
out-of-band suppression, with cap 0.0039031 for a rectangle versus
7.70e-6 for six boxes on the specified detuning gap. If the candidate
carrier is unknown within the band, a spacing 1/u ensures that the nearest
rectangle is detuned by at most 1/(2u) and retains at least sinc(1/4)^2 of
that line. Even a successful return would establish a frequency feature
only at finite L and q; one must scale volume, q, duration and residue to
separate a thermodynamic pole from finite-volume levels. See also the
primary discussion of [time-window spectral filtering](https://arxiv.org/abs/1605.02747).
