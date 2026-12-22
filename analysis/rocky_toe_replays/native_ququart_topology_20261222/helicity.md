# Hypermagnetic helicity: survival vs one-Hubble direct growth

Pass 13091 (https://github.com/wilcompute/W33-Theory/commit/91f6cfe7fb43e4c27b7dbeb17259a1029635cfb4) withdraws the old F1 dS point. None of its axion or modulus parameters is assumed here. This is a radiation-era discriminator relevant to the proposed helical hypercharge source, not a baryon prediction. Primary comparison: Kamada and Long https://arxiv.org/abs/1606.08891 includes crossover mixing and sphaleron washout absent here.

Set generation T_g=10^6 GeV, fixed g*=g*S=106.75, σ=cσ T with cσ=100 an input, and a maximally helical narrow band of comoving ratio κ=k_phys/T. Assume no flow, chiral feedback or cascade. Magnetic helicity per entropy obeys h/s∝exp(−D(T)κ²), D(T)=2 M_P/(cσ sqrt(π²g*/90))(1/T−1/T_g), from Ohmic decay −2k²/σ. Initial |h|/s=(3/2) f_B/κ. The absolute direct baryon anomaly coefficient is C=3g_Y²/(16π²), taking Y(Q)=1/6, g_Y=.35, with matched signs and ignoring competing processes. The coefficient follows by summing baryon-weighted right minus left hypercharge squares (=3/2 over all generations) and using d h/dt=−2<E⋅B>. B−L is unchanged. Baryon number and the primordial right-electron asymmetry are distinct; do not interpret C as a wash-in efficiency.

Assume optimistically that all anomaly generated between 160 and 130 GeV survives, that earlier generated baryon number is fully erased, and that processing then ceases. This compares histories within the stipulated window, not a model-independent SM upper bound. Yield per f_B is proportional to F(κ)=[exp(−aκ²)−exp(−bκ²)]/κ, a=D(160), b=D(130). The optimum solves (b−a)x+log(1+2ax)−log(1+2bx)=0 with x=κ²>0. Its derivative is (b−a)[1−2/((1+2ax)(1+2bx))], increasing from negative to positive, so the positive root is unique. At optimum κ=7.10549e−8, k/H_birth=5.05685e4, 63.822% retained to 160, and 6.284% of original helicity released in window. Requiring Y_B=8.6e−11 gives f_B=2.786e−14 in this optimistic model, or f_B divided by the retained efficiency if smaller. Causal-horizon generation at this fixed κ would require T_g below ≈5.06e10 GeV under constant g* (the optimal κ changes if T_g is near processing). Full SM weak mixing, chirality and washout may shift the available conversion substantially.

Direct production can still fail. With homogeneous rolling parity-odd source μ=g_a dot a and Ohmic linearized mode rate γ=(μk−k²)/σ, one Hubble time of constant parameters gives power gain exp(2γ/H). If seed power is 10 orders below target in this band, μ=k+σH log(1e10)/(2k)=2.277e4 GeV. With axion kinetic fraction at most 1%, require g_a≥2.717e−8 GeV^-1; even 100% would require ≥2.717e−9. At illustrative independent g_a=5e−11, one Hubble demands ρ_kin/ρ_rad≈2952, so fails; no withdrawn vacuum reused. One amplitude e-fold already requires μ≈1978 GeV. This is a frozen-temperature duration-H^-1 local gain estimate, not time-integrated expanding plasma; it does not constrain inflationary production, longer rolling with changing parameters, nonlinear inverse cascade, efficient seeds, or direct crossover conversion. Energy fraction small does not establish its dynamical generation at the required wavelength.

## Replay, JS body
```js
const M=2.435e18,g=106.75,c=100,Tg=1e6,Thi=160,Tlo=130,gy=.35,Y=8.6e-11;
const h=Math.sqrt(Math.PI**2*g/90),rho=Math.PI**2*g*Tg**4/30,H=h*Tg*Tg/M;
const d=T=>2*M/(c*h)*(1/T-1/Tg),a=d(Thi),b=d(Tlo);
const Z=k=>(Math.exp(-a*k*k)-Math.exp(-b*k*k))/k;
let l=1e-10,u=1e-6;for(let i=0;i<100;i++){let s=(2*l+u)/3,t=(l+2*u)/3;if(Z(s)>Z(t))u=t;else l=s;}
const kappa=(l+u)/2,k=kappa*Tg,an=3*gy*gy/(16*Math.PI**2),conversion=Z(kappa)*kappa, f=Y/(1.5*an*Z(kappa));
const eFolds=Math.log(1e10)/2, mu1=k+c*Tg*H/k,muSeed=k+eFolds*c*Tg*H/k;
const gThreshold=muSeed/Math.sqrt(2*.01*rho), gRef=5e-11;
return {kappa,kOverH:k/H,preRemain:Math.exp(-a*kappa*kappa),conversion,f,mu1,muSeed,gThreshold,neededKineticFraction:muSeed**2/(2*rho*gRef*gRef),horizonT:M*kappa/h};
```
