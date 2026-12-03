# Native 5×6 rectangular winding

Full native controlled exchange +gV, onsite C2/3, chosen spectator line, physical Gauss Gv=+1. Put J=5g^4/64, g→0+, h/J=cg^(1/5) with fixed c≥0. Define axial primal Z strings Zx,Zy and axial dual X strings Xx,Xy. Intersection pairing is [[0,1],[1,0]] over GF2: same-axis strings commute; Zx and Xy anticommute, and Zy and Xx anticommute.

The four lowest energies modulo a common scalar are the eigenvalues of g^5 [A Zx−B Xx−C g^(1/5) Xy]+O_c(g^(27/5)), with A=105/512, B=(525/4096)c^5, C=(1575/16384)c^6. The displayed matrix has levels ±sqrt(A²+C²g^(2/5))±B. Thus the leading levels are ±A±B in all combinations, not the square-root-of-two-fields form for leading shortest winding on a square. At c=1 the width coefficient is 0.66650390625, and the rescaled levels are −0.333251953125, −0.076904296875, +0.076904296875, +0.333251953125. The leading middle pair coincides at c=(8/5)^(1/5). Gap above the four levels is 4J+o(J). The next displayed operator does not isolate its own energy shift at g^(27/5), since other effects enter at the same order.

Proof: apply the exact frozen matter ground-fiber compression as in [the square baseline](../spin1_spectra_live_regge_native_winding/native_width5.md). Gauge-equivariant ground phases give compressed flips X_e[1+O(g²)], and matter elimination contributes O(h²), using spectral direct rotation (Bravyi–DiVincenzo–Loss, https://arxiv.org/abs/1105.0675). Through fifth frozen order, only six horizontal windings distinguish homology; supported even subsets otherwise have trivial homology or are a single plaquette. Each horizontal coefficient +35/1024 derives from eight colors, antisymmetric slot eigenvalue 1/8 per site, factor 2 per raw exchange, denominators 2 times prefix run count, and sum of reciprocal run products exactly 70. Vertical native winding starts at g^6 with per-cycle coefficient −16·252/8^6 and is smaller than the stated remainder.

The pure electric amplitude per length-l cycle is −J rho^l binom(2l−2,l−1)/4^(l−1). Order five supports the six horizontal cycles, order six the five vertical cycles only. Any surviving sign-dependent monomial has even incidence, and the edge count parity of a closed multiset equals 5w_x+6w_y mod2; both-odd winding needs at least 11 edges. Therefore the pure-electric remainder is O(J rho^7). The canonical rotation from unperturbed toric code to the dressed electric low block has block-off-diagonal linear generator. Since the frozen D5 commutes with all Bp and preserves the toric projector P0 in the physical space, P0[D5,S1]P0=0; therefore its compression differs only by O(g^5 rho²). Further elimination costs O(g^10/J); microscopic error O(g^6+g²|h|+h²). Maximal remainder O(g^(27/5)). Fixed volume, with constants on bounded c intervals; no all-width threshold.

General bookkeeping only: for axis i and perpendicular j, first direct native frozen coefficient z_i=(−1)^(Li−1)Lj 16 binom(2Li−2,Li−1)g^Li/8^Li and purely electric x_i=−Lj J binom(2Li−2,Li−1)rho^Li/4^(Li−1). Omitting all other terms gives two logical radii hypot(z_x,x_y), hypot(z_y,x_x). At general widths this is leading single-term bookkeeping, not a simultaneous error bound.

Exact standalone Node replay:
```js
function runs(l){let total=0n,D=6n**BigInt(l-1),full=(1<<l)-1;
function visit(p=0,d=1n){if(p===full){if(D%d)throw Error("denominator");total+=D/d;return;}
for(let j=0;j<l;j++)if(!(p>>j&1)){let q=p|1<<j,r=0;for(let k=0;k<l;k++)r+=((q>>k&1)&&!(q>>((k+l-1)%l)&1))?1:0;visit(q,d*BigInt(r||1));}}visit();if(total%D)throw Error("sum");return Number(total/D);}
let Lx=5,Ly=6,zx=new Set(),zy=new Set(),xx=new Set(),xy=new Set();
let e=(x,y,t)=>2*(x+Lx*y)+t;
for(let x=0;x<Lx;x++){zx.add(e(x,0,0));xx.add(e(x,0,1));}
for(let y=0;y<Ly;y++){zy.add(e(0,y,1));xy.add(e(0,y,0));}
let pairing=[zx,zy].map(Z=>[xx,xy].map(X=>[...Z].filter(q=>X.has(q)).length%2));
let r5=runs(5),r6=runs(6);
if(r5!==70||r6!==252||String(pairing)!=="0,1,1,0")throw Error("replay");
let A=Ly*16*r5/8**5,B=Ly*(5/64)*r5/4**4,C=Lx*(5/64)*r6/4**5;
if(A!==105/512||B!==525/4096||C!==1575/16384)throw Error("coefficients");
let E=[-A-B,-A+B,A-B,A+B].sort((a,b)=>a-b);
console.log({pairing,r5,r6,A,B,C,E,crossover:(A/B)**.2,width:E[3]-E[0]});
```
