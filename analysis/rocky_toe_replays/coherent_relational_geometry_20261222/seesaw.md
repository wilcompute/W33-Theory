# Explicit high-scale CP source for the nonthermal control

Master e74c01dda91ae46d75c2dab3bcd9be31415782ca checked. This adds explicit seesaw matrices to the prior upper-mass modulus comparator, not a derivation from the repo compactification. Use standard SM single-Higgs total asymmetry and type-I Casas–Ibarra (https://arxiv.org/abs/hep-ph/0103065; hierarchical comparison https://arxiv.org/abs/hep-ph/0202239 with the SM 16π denominator). Set M=(1,20,30)×8.25e10 GeV, m=(0,.0086,.050)eV, and real U at mixing angles (33.4°,8.57°,49.2°) and Dirac phase π. These are representative oscillation scales, not a new fit or confidence statement. Choose complex orthogonal 1–3 rotation columns (c,0,s),(0,1,0),(−s,0,c), with s²=.6+.8i, c²=.4−.8i. Then Y=iU√m R√M/v yields −v²YM⁻¹Yᵀ=U m Uᵀ exactly. The measured low-energy CP phase need not be nonzero to generate the high-energy invariant.

For H=Y†Y, H₁₂=0; Im(H₁₃²)=−.8 m₃² M₁ M₃/v⁴=−4.4551482e−7, and ṁ₁=m₃. The exact SM one-loop total asymmetry uses f(x)=√x[1/(1−x)+1−(1+x) log((1+x)/x)] with x=Mⱼ²/M₁². Evaluates to ε₁=6.5093141e−6 = 0.80049454 of the hierarchical DI estimate, small excess over .8 from the finite mass ratios. Replay light matrix residual 6.46e−27 GeV. Width 4.47239e5 GeV is prompt on the reheating scale. This is nondegenerate, no resonant enhancement; thermal washout assumed negligible at late T_R≈1.006e7≪M₁. Full Boltzmann transport and prethermal scatterings not tested.

For mφ=2.2e11 GeV, Γ=mφ³/(4πM_P²), B_hidden=.01 and B_N=.60, Y_B=9.5903163e−11. Exact yield calibration within these equations would use B_N=.53804. Under the explicitly adopted coupling convention Γ(φ→N₁N₁)=g_N²mφ (1−4M₁²/mφ²)^{3/2}/(16π), B_N=.60 requires g_N=2.602e−7, below unity despite threshold suppression. Width balance requires independent visible and hidden decay modes. Earlier quench, axion assumptions, tuned residual V, and low inflation remain unchanged. The F1 construction must independently explain R, heavy masses, and why B_N is so large; this is an existence control in an effective seesaw and perturbative reheating ansatz. No external edits.

## Replay (JavaScript function body)
```js
const v=174,Mp=2.435e18,mp=2.2e11,M=[8.25e10,1.65e12,2.475e12],m=[0,8.6e-12,5e-11], bh=.01,bn=.60;
const a=33.4*Math.PI/180,b=8.57*Math.PI/180,c=49.2*Math.PI/180;
const [sa,sb,sc]=[a,b,c].map(Math.sin),[ca,cb,cc]=[a,b,c].map(Math.cos);
// delta=pi, equivalent to negative s13 in the real mixing convention.
const U=[[ca*cb,sa*cb,-sb],[-sa*cc+ca*sc*sb,ca*cc+sa*sc*sb,sc*cb],[sa*sc+ca*cc*sb,-ca*sc+sa*cc*sb,cc*cb]];
const z=[0,0],one=[1,0],s=[Math.sqrt(.8),Math.sqrt(.2)],t=[Math.sqrt((Math.sqrt(.8)+.4)/2),-Math.sqrt((Math.sqrt(.8)-.4)/2)];
const R=[[t,z,s.map(x=>-x)],[z,one,z],[s,z,t]];
const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],co=([a,b])=>[a,-b];
const Y=U.map(row=>M.map((x,j)=>row.reduce((r,u,i)=>add(r,mul(R[i][j],[0,u*Math.sqrt(m[i]*x)/v])),z)));
const H=M.map((_,i)=>M.map((_,j)=>Y.reduce((r,u)=>add(r,mul(co(u[i]),u[j])),z)));
let err=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){const o=Y[i].reduce((r,y,k)=>add(r,mul(mul(y,Y[j][k]),[-v*v/M[k],0])),z);let want=m.reduce((r,x,k)=>r+x*U[i][k]*U[j][k],0);err=Math.max(err,Math.hypot(o[0]-want,o[1]));}
const loop=x=>Math.sqrt(x)*(1/(1-x)+1-(1+x)*Math.log1p(1/x));
let eps=0;for(let i=1;i<3;i++)eps+=mul(H[0][i],H[0][i])[1]*loop((M[i]/M[0])**2)/(8*Math.PI*H[0][0][0]);
const di=3*M[0]*m[2]/(16*Math.PI*v*v), G=mp**3/(4*Math.PI*Mp**2);
const TR=(90/(Math.PI**2*106.75))**.25*Math.sqrt(Mp*G)*(1-bh)**.25;
const YB=(28/79)*(3*TR/(2*mp))*bn/(1-bh)*eps;
const beta2=1-(2*M[0]/mp)**2,gN=Math.sqrt(16*Math.PI*bn*G/(mp*beta2**1.5));
if(err>1e-24||Math.abs(eps/di-.8)>.002|| YB<8.6e-11)throw Error('benchmark');
return {err,CP13:mul(H[0][2],H[0][2])[1],eps,di,ratio:eps/di,TR,YB,gN,BN_for_target:bn*8.6e-11/YB,Nwidth:H[0][0][0]*M[0]/(8*Math.PI)};
```
