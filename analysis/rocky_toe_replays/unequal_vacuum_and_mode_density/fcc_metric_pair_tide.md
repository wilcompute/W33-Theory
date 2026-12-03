# FCC constrained axial branch: local energy/flux metric source and paired tides

Start with the positive Gauss-reduced FCC recoil model, set matter coupling to zero for the harmonic vacuum spectrum, and take only the link-longitudinal family for waves along a cubic axis. Its physical canonical pair is B_L,Π_L. A canonical interchange and rescale x=Π_L/√C, p=−√C B_L gives the exact axial-layer chain
H=Σ_n [p_n²+μ²x_n²+c²(Δx_n)²]/2,
μ²=Ce², c²=4C/M, Δx_n=x_(n+1)−x_n. This leaves no gauge degree of freedom in the oscillator. Metric source below is built from this physical Hamiltonian, not from the gauge-shift charge of the unconstrained displacement. Classical formula products involving p and x are symmetrized as operators.

Assign half of each bond energy to either endpoint:
ε_n=p_n²/2+μ²x_n²/2+c²[(Δx_n)²+(Δx_(n−1))²]/4,
j_n=−c²(p_n+p_(n+1))Δx_n/2,
τ_n=c²[p_n²−μ²x_n²+c²Δx_nΔx_(n−1)]/2.
Hamilton equations give exact, separate continuity equations dot ε_n+j_n−j_(n−1)=0 and dot j_n+τ_(n+1)−τ_n=0, with the second identity obtained by differentiating j, including both neighboring forces. This yields locally conserved symmetric axial linear metric source T₀₀=ε, T₀z=−j, T_zz=τ. In canonical form the linear perturbation is S_int=½∫dt Σ [h₀₀ ε+2h₀z j+h_zz τ], with node h₀₀,h_zz and link h₀z. Compatible linearized gauge variations have temporal ξ₀ on nodes and spatial ξ_z on links. Discrete integration by parts gives source variation proportional to minus the two displayed continuity equations, independently. This is an on-shell linear probe coupling with coefficients given by dynamics, not a proof of a first-class nonlinear lapse algebra. The free-chain heat current is not automatically the true laboratory momentum of the complete original interacting FCC candidate. Related lattice energy-current framework: https://doi.org/10.1103/PhysRevLett.123.060601 .

For centered s=2sin(q/2), the two Ward equations in matrix elements are ωε=sj and ωj=sτ. Use supplied linearized trace-reversed Einstein probe h=κ_g (T−η tr(T)/2)/(s²−ω²), mostly plus. T_xx=T_yy may be any common transverse pressure in this phase; it cancels out of h_xx. Therefore the gauge-invariant electric tide R₀x₀x=R₀y₀y=κ_g τ/4 = κ_g ω²ε/(4s²) at q≠0. At q=0 and nonzero pair ω, ε and j vanish and the τ result still holds directly; the pole at the metric light cone canceled in this source channel. This is a breathing tide, TT projection exactly zero. Use https://arxiv.org/abs/1604.05974 for standard weak-field conventions (normalization κ_g here is defined by the displayed metric formula). No full 3D transverse stress or native metric claimed.

## Quantum spectral replay

Let E_p=√(μ²+c²s_p²), b=(2√(E_p E_l))⁻¹, y_p=cos(p/2), and p+l=q+2πm. For the half-bond density, independent vacuum-pair form factors are
ε=b[μ²−E_p E_l−c² s_p s_l cos(q/2)(−1)^m],
j=−c² b[E_p y_p s_l+E_l y_l s_p](−1)^m,
τ=c² b[−E_p E_l−μ²−c² s_p s_l cos((p−l)/2)].
The normalized weight of each R matrix element is |R|²/N for distinct modes, |R|²/(2N) for identical. Every operator is quadratic, so no vacuum-to-one-oscillator line. Note the cos(q/2) factor differs from a previous energy convention with gradient energy placed entirely at the bond midpoint; the present source uses exact half-bond local continuity. On 96 layers, five external q and 49 pair states each, both Ward residuals are ≤1.12e−15 and direct curvature/root identity ≤3.71e−14. Gauge changes and TT test vanish in these components. At q=.1308996939 first tidal pair is 1.13620522487 and weight 4.30320771e−5, while canonical ε line weight is 1.20948158e−7. At q=0 total H is dark but the pressure/tide is not: first pair 1.13137084990 with weight 4.26666667e−5. Distinguish the gapped two-particle tides of this source from the earlier one-optical pole of the explicitly assigned material-shift probe.

## Exact interacting limit of the source Ward

Add an onsite quartic λx⁴/24 as an independent positive interaction test of the harmonic construction. Energy continuity and the same j remain exact. Extending the potential part of τ to −c²(μ²x²/2+λx⁴/24), direct differentiation gives
dot j_n+τ_(n+1)−τ_n = c² λ (x_n+x_(n+1))(Δx_n)³/24.
The telescoping remainder would vanish for any true local stress divergence on the ring, but x=(0,1,2,0) gives dot Σj=−c²λ/2 (−.96 at λ=3,c²=.64). Thus no spatial-stress contact or reassignment at fixed total microscopic energy current can repair that Ward for this interacting chain. This quartic is a robustness test, not the original recoil-scalar cubic entrainment vertex; the previous exact normal-collision defect is the analogous separate obstruction in the actual FCC scalar sector with its onsite quartic. A modified charge, another recoil field, or different metric/interaction dynamics is needed to discuss complete nonlinear covariance.

