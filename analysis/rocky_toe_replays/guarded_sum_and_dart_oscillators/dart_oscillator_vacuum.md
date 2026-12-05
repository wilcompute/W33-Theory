# Local dart oscillators select a flat, zero-face-flux Heawood vacuum

The [parallel geometry and facial-vacuum result](https://github.com/wilcompute/W33-Theory/commit/d0eb252478ecc79d588fd8f7771b8927eb35e405) inserts a six-vertex projector that recognizes a facial cycle. This note obtains static vacuum selection without a primitive facial projector. It is a fixed-Heawood, chosen local scattering Hamiltonian, not gravity or a derivation of the scattering rule from W33. For broader context on using loop energies to select geometry, see [Konopka, Markopoulou and Severini](https://doi.org/10.1103/PhysRevD.77.104029); the construction below does not assume their dynamics.

## Turn locally, pay the ground energy globally

Put one complex oscillator (two real coordinates) on each of the 42 directed edges, or darts. For a fixed 14-bit rotation system, U takes a dart u→v across its edge and selects the next dart at v by the chosen cyclic rotation, multiplying by the oriented link phase omega^(a_e), with omega a primitive cubic root. This is the unitary face permutation with gauge parallel transport: under a vertex shift of link angles it is conjugated by the phase at each dart's tail. U is a one-link/one-vertex turn rule, not an inserted cycle test. Let the oscillator stiffness be K=I−epsilon(U+U†), with p² kinetic energy and 0<epsilon<1/2. K is positive and gauge covariant. The static vacuum energy of its complex oscillators, in these units, is Tr sqrt(K).

A face of length l and accumulated flux phi has exactly l eigenphases (2 pi j+phi)/l under U, so contributes
    E(l,phi) = sum_(j=0)^(l−1) sqrt(1−2 epsilon cos((2 pi j+phi)/l)).
Every face length is even and at least six: facial walks do not immediately backtrack, and Heawood is bipartite with girth six. Expanding sqrt gives no orientation- or flux-dependent term below order six. The sixth-order term is exactly
    −(63/256) epsilon^6 sum_(hexagonal faces c) cos(phi_c),
up to an orientation-independent scalar. In particular there is no genus coupling or six-vertex projection in the input Hamiltonian.

## An exact selection theorem beyond small epsilon

Write f(theta)=sqrt(1−2 epsilon cos theta), with Fourier coefficients fhat_j. For j>0 one has fhat_j=−a_j<0, and a_j is a positive mixture of powers r^j, 0<r<1. Indeed use
    sqrt(x) = (1/pi) integral_0^infty x/(x+s) s^(−1/2) ds.
For nonzero Fourier index the constant part of x/(x+s)=1−s/(x+s) drops out. In the resolvent of 1+s−2epsilon cos(theta), the j-th Fourier coefficient is r(s)^j / sqrt((1+s)^2−4epsilon²), with r(s)=(1+s−sqrt((1+s)^2−4epsilon²))/(2epsilon). This gives the positive mixture and strict inequality.

The face vacuum is minimized at zero face flux: E(l,phi)=l[fhat_0−2 sum_(r>=1) a_(rl) cos(r phi)]. At phi=0 define the energy saving w(l)=2l sum_r a_(rl). It is strictly decreasing and convex in l>0: it is a positive mixture of l/(exp(c l)−1), c>0. For x>0 the latter (up to scale) is decreasing, and its second derivative has positive numerator exp(x)[(x−2)exp(x)+x+2]; the bracket and its first derivative vanish at zero and its second derivative is x exp(x)>0. In particular twelve darts save more as two zero-flux hexagons than as one longer face. With 42 darts total, the unique minimizing face-length profile is seven hexagons. The exact rotation census gives all 16 such orientations.

The lowest nonflat static profile is exactly (6,6,6,6,18). Any nonflat system has at most five faces. Among partitions of 42 into five lengths each at least six, this most unequal partition maximizes the sum of convex w; it is attained. Any admissible partition into one or three faces can be improved by splitting long lengths (increase w because it is positive and decreasing), until there are five. Flux cannot improve it.

For a flat orientation, nonzero face flux requires at least two nonzero faces because the total signed flux vanishes. The cheapest pair is +2pi/3, -2pi/3 and is attained by shifting a link shared by two distinct hexagons. The spectra of a flux-zero hexagon and these two twisted hexagons together are exactly that of a single length-18 untwisted cycle: their 18 phases are its full momentum grid. Thus the lowest nonflat vacuum and the cheapest flat two-flux excitation have **the same exact static cost**, all the way across 0<epsilon<1/2:
    Delta_static = E(18,0) − 3 E(6,0) >= (189/256) epsilon^6 > 0.
For the last bound use 18 long-face darts and a_6−a_8 >= (21/1024) epsilon^6: the binomial expansion has negative coefficients at positive powers, and at each even power the binomial coefficient for mode six is at least that for eight (with equality excluded at power six). In each flux-free flat sector the oscillator spectrum is identical, by rephasing the separate facial cycles. The prior rank-six face and rank-thirteen vertex counts leave nine gauge-inequivalent zero-face-flux records per flat orientation, hence 144 exactly selected static sectors. This is a sector gap; oscillator excitations also have their own frequency floor sqrt(1−2epsilon).

## What it does not generate

If geometry flips are bare X on the rotation bits, independent of link angles and oscillator coordinates, the Born–Oppenheimer projected hopping at each fixed link configuration is −t times the overlap of two centered Gaussian ground states. In the real oscillator coordinates these states can be chosen strictly positive. For Gaussian precision matrices A and B, the overlap is 2^(D/2)(det A det B)^(1/4)/sqrt(det(A+B)), strictly positive. This mechanism supplies real scalar hopping weights and does not transfer the link flux or implement the guarded SUM. A shared interaction must still supply nontrivial coherent transport. A bounded geometry hopping of norm at most 14|t| leaves an isolated band of rank 144 for 28|t|<min(Delta_static,sqrt(1−2epsilon)) in the gauge-reduced model; it need not preserve equality of energies within that band.

## Replay

The JavaScript enumerates all 16,384 rotation systems and checks face parity, minimum length and signed incidence. It restores flux phases in each cycle's finite spectrum. At four couplings, the closest nonflat zero-flux comparison and the cheapest one-link deformation of the flat map agree to roundoff. The theorem above, not that floating-point check, establishes the exact gap.

```js

function facialOscillator(){
const n=14,mod=x=>(x%3+3)%3,edges=[];
for(let m=0;m<7;m++)for(let d=0;d<3;d++)edges.push([m,7+(m+[0,6,4][d])%7]);
const darts=edges.flatMap(([u,v],i)=>[[u,v,i,1],[v,u,i,-1]]);
const stars=Array.from({length:n},(_,v)=>darts.flatMap(([u,w,e,s],i)=>u===v?[i]:[]));
function cycles(mask){
 const p=darts.map(([u,v,e,s],i)=>{const a=stars[v],j=a.indexOf(i^1);return a[(j+((mask>>v&1)?2:1))%3]});
 let seen=new Set(),out=[];
 for(let j=0;j<42;j++)if(!seen.has(j)){
  const row=[];let i=j;
  while(!seen.has(i)){seen.add(i);row.push(i);i=p[i]}
  out.push(row);
 }
 return out;
}
function energy(faceLists,a,z){
 let E=0;
 for(let f of faceLists){
  const r=mod(f.reduce((s,i)=>s+darts[i][3]*a[darts[i][2]],0));
  for(let k=0;k<f.length;k++)E+=Math.sqrt(1-2*z*Math.cos(2*Math.PI*(k+r/3)/f.length));
 }
 return E;
}
const stats={},best={},flat=[];
for(let mask=0;mask<1<<14;mask++){
 const F=cycles(mask),g=(9-F.length)/2,n6=F.filter(x=>x.length===6).length;
 if(F.some(x=>x.length<6||x.length%2))throw Error("face girth");
 best[g]=Math.max(best[g]??0,n6);stats[g+":"+n6]=(stats[g+":"+n6]??0)+1;
 if(g===1){if(n6!==7)throw Error("flat");flat.push(F)}
 // Each oriented link counts once with each sign, enforcing zero total face flux.
 const cnt=Array(21).fill(0);
 for(const f of F)for(let i of f)cnt[darts[i][2]]+=darts[i][3];
 if(cnt.some(Boolean))throw Error("global flux");
}

const zero=Array(21).fill(0);
const comparisons=[];
for(const z of [1/32,.15,.35,.49]){
 const base=energy(flat[0],zero,z);
 let min=1,minBad=1;
 for(let mask=0;mask<1<<14;mask++){
  const F=cycles(mask);if(F.length===7)continue;
  min=Math.min(min,energy(F,zero,z)-base);
 }
 for(let e=0;e<21;e++){
  const a=zero.slice();a[e]=1;const G=energy(flat[0],a,z)-base;
  if(!(G>0))throw Error("flat flux gap");
  minBad=Math.min(minBad,G);
 }
 const bound=189/256*z**6;
 if(!(min>bound&&minBad>bound))throw Error("vacuum bound");
 comparisons.push({eps:z,numeric_min_nonflat_zero_flux:min,numeric_min_flat_one_edge_shift:minBad,certified_gap:bound});
}
return {max_hexagons_by_genus:best,faceProfile:stats,flatOrientations:flat.length,comparisons};
}

console.log(JSON.stringify(facialOscillator(),null,2));
```

```json
{
  "max_hexagons_by_genus": {
    "1": 7,
    "2": 4,
    "3": 2,
    "4": 0
  },
  "faceProfile": {
    "1:7": 16,
    "2:4": 224,
    "3:2": 2352,
    "3:1": 6496,
    "4:0": 4480,
    "3:0": 2032,
    "2:3": 672,
    "2:1": 112
  },
  "flatOrientations": 16,
  "comparisons": [
    {
      "eps": 0.03125,
      "numeric_min_nonflat_zero_flux": 6.91009915954055e-10,
      "numeric_min_flat_one_edge_shift": 6.91009915954055e-10,
      "certified_gap": 6.875779945403337e-10
    },
    {
      "eps": 0.15,
      "numeric_min_nonflat_zero_flux": 0.000009470332123839853,
      "numeric_min_flat_one_edge_shift": 0.000009470332116734426,
      "certified_gap": 0.000008409484863281248
    },
    {
      "eps": 0.35,
      "numeric_min_nonflat_zero_flux": 0.0029592307823236297,
      "numeric_min_flat_one_edge_shift": 0.0029592307823236297,
      "certified_gap": 0.0013571570434570308
    },
    {
      "eps": 0.49,
      "numeric_min_nonflat_zero_flux": 0.128380064889825,
      "numeric_min_flat_one_edge_shift": 0.1283800648898179,
      "certified_gap": 0.01021876281636328
    }
  ]
}
```
