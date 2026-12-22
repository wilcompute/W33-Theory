# Simultaneous low-scale inflation / modulus reheating control

Pinned master 80f3225877e3047ff9a8c60a8fb98a9f8583d8af. F1 inputs from Pass 13087/F1_MODEL: f_a=4.3e15 GeV, theta=.007, m_a=1.3 neV, m3/2=2.2e10 GeV, natural vacuum energy 0.2–8 m3/2² M_P². Earlier control ruled out identifying natural vacuum itself with light-axion inflation. Here construct instead a concrete simultaneous toy history and its hard costs.

Use separate low-scale inflation H_I≈H_end=1e8 GeV, with an already broken PQ symmetry, light spectator axion and no restoration. The uncorrelated isocurvature fraction from (H/(π f_a theta))² is 0.00053225, below Planck's 0.038 (https://arxiv.org/abs/1807.06211). Energy consistency alone forces any nonnegative underlying vacuum contribution V/(m3/2² M_P²)≤3(H/m3/2)²=6.20e−5, i.e. even the lowest natural V=.2 needs suppression ≥3226 at chosen H. This is only to allow this inflationary stage, not solve today's much stronger Λ problem.

Take modulus m=2m3/2=4.4e10 GeV. Since m≫H_I it does not naturally begin oscillating at H=m after inflation; supply a homogeneous minimum shift at exit, fast relative to m^-1 in this sudden-quench control, Δφ/M_P=sqrt(6F)H/m=1.76045e−4 for initial oscillation energy fraction F=.001. The promptly created visible bath is at 8.434e12 GeV; matter/radiation ratio grows to unity at T_dom≈8.442e9 GeV. Choose gravitational decay width Γ=m³/(4π M_P²)=1.1433e−6 GeV and hidden branching B=.01. In sudden-decay approximation, visible reheating occurs at 8.998e5 GeV, ΔN_eff=.028868 using the entropy-conversion expression in https://arxiv.org/abs/1306.6518. Even the upper estimate for axion oscillation temperature obtained by using its zero-temperature mass and only three relativistic degrees is 1.36 GeV, so decay finishes well before misalignment oscillations assuming its high-temperature mass never exceeds its vacuum mass. Axion abundance is inherited from the given theta benchmark, not independently calculated with QCD susceptibility. The pre-decay visible comoving entropy is increased by approximately (1−B)T_dom/T_R=9.29e3. An asymmetry generated before modulus decay must survive this dilution (e.g. pre-decay baryon/entropy ratio ≈8.0e−7 for observed order 8.6e−11), or baryogenesis must occur after. No production calculation is supplied.

Use as algebraic control only: independent inflaton, tuned vacuum energy, homogeneous quench without added isocurvature, Planck-suppressed width, absence of late PQ restoration, sequestered hidden sector and branching are assumptions. The computed temperature hierarchy and branching do not show that F1 supplies these assumptions. In particular a slow shift would maintain adiabatic tracking and erase the required initial modulus displacement. 

## Replay (JS function body)
```js
const M=2.435e18, H=1e8,m=4.4e10,F=.001,g=106.75,B=.01,f=4.3e15,theta=.007,A=2.1e-9,ma=1.3e-18;
const p=(90/(Math.PI**2*g))**.25,G=m**3/(4*Math.PI*M**2),Ti=p*Math.sqrt(M*H)*(1-F)**.25,R=F/(1-F),Td=Ti*R,Tr=p*Math.sqrt(M*G)*(1-B)**.25,delta=Math.sqrt(6*F)*H/m;
const iso=(H/(Math.PI*f*theta))**2,beta=iso/(A+iso),dN=43/7*(10.75/g)**(1/3)*B/(1-B),early=(90/(Math.PI**2*3))**.25*Math.sqrt(M*ma/3);
const dilution=(1-B)*Td/Tr,vr=3*H**2/m**2*4; // 3H^2 / m3/2^2
if(!(beta<.038&&dN<.2&&Td>Tr&&Tr>early&&vr<.2))throw Error('benchmark');
return {G,Ti,Td,Tr,delta,beta,dN,early,dilution,vr};
```
