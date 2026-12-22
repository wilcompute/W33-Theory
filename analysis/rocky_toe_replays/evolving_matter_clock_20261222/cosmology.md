# Modulus reheating and nonthermal baryon regeneration

Current master checked at f3fd9e8e0cf7489d776cca692b3273ea30d5e118; this extends the previous conditional low-scale/axion/modulus thermal history. Under sudden decay of a dominant nonrelativistic modulus, visible entropy is s≈4(1−B_h)rho/(3T_R). The channel φ→N₁N₁ produces n_N≈2 B_N rho/mφ, giving

Y_B = (28/79) [3T_R/(2mφ)] [B_N/(1−B_h)] ε₁ × efficiency.

Here B_N includes the neutrino energy that ultimately thermalizes in the visible bath, N decays are prompt, and SM sphalerons equilibrate. Use hierarchical type-I, SM one-Higgs CP bound |ε₁|≤3 M₁(m₃−m₁)/(16πv²), v=174 GeV; factor two differs in SUSY. Original hierarchy bound: Davidson and Ibarra https://arxiv.org/abs/hep-ph/0202239 ; nonthermal two-body yield setup https://arxiv.org/pdf/1206.3420#page=15 . Take m₃−m₁=.05 eV, negligible washout, no flavored differential processing; then 2M₁<mφ and B_N≤1−B_h imply Y_B<2.62008e−17 T_R[GeV]. It does not help to raise the heavy-neutrino mass above the two-body threshold. The prior mφ=2m3/2 reheating T_R=899761 GeV bounds Y_B below 2.35745e−11, 3.648-fold short of 8.6e−11. At fixed gravitational width coefficient that requires T_R>3.28234e6 GeV, mφ>4.7395m3/2 even in the limiting ideal case. Effects of phase-space suppression, smaller N branching, imperfect CP saturation or washout only tighten this control; resonant, broader flavored or alternative sources are outside it.

A positive conditional comparator stays in the reported 2–10 gravitino-mass range, choosing mφ=10m3/2=2.2e11 GeV. T_R=1.00596e7 GeV and a quench Δφ/M=3.52e−5 for F=.001 retain the earlier dominance and axion/isocurvature hierarchy. For 2M₁/mφ=.75, B_N=.60, B_h=.01 and ε=.8 of the DI limit, Y_B=9.58439e−11. A seesaw effective mass .05 eV yields rest width 4.47e5 GeV, vastly faster than modulus decay, and M₁≫T_R suppresses thermal inverse decays during final reheating. This calculation supplies the branching, CP invariant and effective mass; it does not exhibit compatible Yukawa matrices, derive compactification couplings, model prethermal processing or prove the measured abundance. In particular the conditional positive estimate is approximate and can be reduced by phase-space effects on achievable branchings. Prior axion angles, low inflation, tuned residual, homogeneous quench and hidden sequestering remain supplied.

## Replay, standalone JS function body
```js
const M=2.435e18,m32=2.2e10,g=106.75, B_h=.01, v=174, dm=5e-11,target=8.6e-11,H=1e8,F=.001; 
const sph=28/79, tr=m=>(90/(Math.PI**2*g))**.25*Math.sqrt(M*m**3/(4*Math.PI*M**2))*(1-B_h)**.25; 
const K=sph*9*dm/(64*Math.PI*v*v), m0=2*m32, m1=10*m32, trMin=target/K;
const best=K*tr(m0), mMin=m0*(trMin/tr(m0))**(2/3);
const x=.75, BN=.60, saturation=.8, MN=x*m1/2, eps=saturation*3*MN*dm/(16*Math.PI*v*v);
const yieldPositive=sph*3*tr(m1)/(2*m1)*BN/(1-B_h)*eps;
const Nwidth=dm*MN**2/(8*Math.PI*v*v), disp=Math.sqrt(6*F)*H/m1;
if(!(best<target&&yieldPositive>target&&tr(m1)<MN&&Nwidth>m1**3/(4*Math.PI*M**2)))throw Error('benchmark');
return {TRbaseline:tr(m0),best,shortfall:target/best,trMin,mMin,mMinOverM32:mMin/m32,TRheavy:tr(m1),MN,Nwidth,eps,disp,yieldPositive};
```
