# Dec 22 cosmology simultaneity tests

Repository pin 98eeca7e45c1e00469a620207557bed6fb3ae011, analysis/F1_MODEL.md and PASS13087_ROUND.md. Selected numbers f=4.3e15 GeV, θ_i=.007, m_{3/2}=2.2e10 GeV; m_a=1.3e−9 eV is a QCD axion, distinct from the separate essentially massless photophilic ALP. No claim these estimates coexist on a single resolved solution.

1. **Inflation/axion incompatibility control.** In light spectator, preinflationary PQ-breaking, no restoration, small-angle misalignment and uncorrelated axion isocurvature, P_S=(F_a H/(π f θ_i))². Planck 2018 X https://arxiv.org/abs/1807.06211 reports β_iso<.038; use A_s=2.1e−9. For F_a=1 this gives H<8.61252e8 GeV. Standard vacuum tensors imply r<1.20718e−11. Using the natural-branch in-repo illustrative V/(m_{3/2}² M_P²)=.2…8 gives H=5.68038e9…3.59258e10 GeV at selected m3/2, factors 6.60…41.71 above the bound. This is a conditional falsifier of *reusing that natural de Sitter vacuum as inflation* with that axion history, not a claim that the model supplies inflation or that the dark-energy solution is excluded. An inflationary axion mass, reduced axion fraction, a lower-scale separate inflaton, or alternate thermal history require separate checks. Frontier https://arxiv.org/abs/2612.30255 gives Λ/M_P²≈7e−35, hence H≈1.18e1 GeV with H²=Λ/3; it is a different vacuum and its longevity alone supplies neither reheating nor the clock model. The exchange model has no derived H(t), perturbation transfer functions or prediction of r. Freeze the conditional target before changing assumptions.

2. **Twenty-four hidden photons still fail equal-temperature thermalization control.** With N massless vectors sharing SM temperature at decoupling and no subsequent hidden entropy injection, ΔN_eff=(8/7)N (10.75/g_*S,dec)^(4/3). Even N=24, g_*S=106.75 gives 1.28506. Equal-temperature decoupling at that g cannot meet a predeclared budget .2; a colder initial hidden bath requires T_dark/T_SM<(.2/1.28506)^(1/4)≈.628. For prompt modulus reheating above electroweak with total hidden branching B and negligible other entropy sources, ΔN_eff=(43/7)(10.75/106.75)^(1/3) B/(1−B), so B<.065404 for .2. See https://arxiv.org/abs/1306.6518 for the decay expression. The .2 is a chosen readiness threshold, not a newly derived likelihood bound. Unknown higher-temperature content, reheating and late entropy can change these controls.

3. **No tree-level production claim from one diagonal entry.** Massless constant Abelian kinetic mixing may be removed against visible-only currents, but this does not dispose of scalar-dependent mixing or brane curve moduli decays. For a canonical modulus ϕ and gauge kinetic matrix K(ϕ), the physical derivative at vacuum is D=K_0^(-1/2)∂ϕK K_0^(-1/2). Orthogonal changes of the canonical gauge basis preserve the squared norm of hidden-hidden couplings ||P_h D P_h||² and mixed couplings ||P_h D P_vis||², defining P_vis by visible current directions. Thus frozen fibre τ is insufficient without the projected derivative of the full matrix including thresholds and normalized modulus eigenvectors, especially for the genus-24 base brane. This motivates a concrete quantity to compute alongside stabilization, not a lower bound on actual branching.

## Reproducible JS body

```js
const f=4.3e15,theta=.007,A=2.1e-9,b=.038,M=2.435e18,m=2.2e10,g=106.75;
const H=Math.PI*f*theta*Math.sqrt(A*b/(1-b));
const r=2*(H/M)**2/(Math.PI**2*A);
const dark=24*8/7*(10.75/g)**(4/3), conv=43/7*(10.75/g)**(1/3);
const vac=[.2,8].map(x=>m*Math.sqrt(x/3)); 
if(!(vac[0]>H && dark>.2)) throw new Error('benchmark changed');
return {H,r,vac,factors:vac.map(v=>v/H),dark,temperature:(.2/dark)**.25,branch:.2/(conv+.2)};
```
