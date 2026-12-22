# Physical scalar normalization and a quartic vacuum control

Checked master through 80f322587 (Pass 13090) and pinned [Pass 13042](https://github.com/wilcompute/W33-Theory/blob/2bbe89cb/analysis/toe_pass13042.py). In a canonical scalar kinetic control on that same flat hexagonal torus, normalize the constant to unit norm with probability measure dxdy; both channels share the area factor. For the first odd orbit, there are six distinct unit-magnitude Fourier coefficients, so ||f||²=6. For the fixed-point sourced profile with cutoff N=6, Parseval gives exactly Σ_{|a|,|b|≤6, a−b≠0 mod 3} 3/(a²+ab+b²)²=20.38636937265. This follows because the difference of the two fixed-point phases has squared modulus 0 or 3 according to a−b mod 3. These are normalized shapes, not a claim of canonically normalized F1 fields.

The repo's unnormalized within-channel singular values 1, .88878830558 and 1.53942652171 become 1, .36284631 and .34094964 (see replay for precise values). Equal canonically normalized VEVs and equal microscopic vertices then give −3 times the overlap square, or −.3949723261 and −.3487380179 for D/Delta. To obtain −3 needs odd/constant VEV ratios about 2.756 and 2.933, respectively. This does not exclude a nontrivial source or real field metric. The sourced profile has finite L2 limit on cutoff removal but a logarithmically divergent gradient norm: weighting the summands by the Laplacian gives Σ3/(a²+ab+b²), positive on two-thirds of the lattice classes. Thus the point-source continuum needs a core and renormalization to be interpreted as a finite-energy scalar background.

For an area A hexagonal torus the neutral first parity-odd, order-three invariant shell at integer frequencies 3 times the unit reciprocal lattice has λ1=72π²/(√3 A). Multiply the imaginary odd profile by −i before interpreting it as a real mode. Its exact quartic norm is 90/6²=5/2; integrate termwise and retain only zero-sum Fourier quadruples. In an independent equal-coupling potential (−μ² f²/2 + g f⁴/4, g>0) for both channels, restrict Delta to its constant mode and D to this first odd mode. The constant minimum has vDelta²=μ²/g; the odd minimum requires μ²>λ1 and then vD²=(μ²−λ1)/[(5/2)g]. Hence the normalized absolute Schur ratio is less than (2/5)×.39497233=.15798893, never 3 even as A grows. Below threshold the odd VEV is zero. This is a no-go for the equal-potential one-mode ansatz, not for the full odd sector or compactification; nonlinear higher harmonics, different scalar potentials or explicit localized sources could evade it. Magnetized overlap method: https://arxiv.org/abs/hep-th/0404229.

Exact six-mode Fourier/quartic and numeric benchmark replay:
```js
let l2=0,h1=0;
for(let a=-6;a<=6;a++)for(let b=-6;b<=6;b++)if((a-b)%3){const Q=a*a+a*b+b*b;l2+=3/Q**2;h1+=3/Q;}
const orbit=[[1,0,1],[0,-1,1],[-1,1,1],[-1,0,-1],[0,1,-1],[1,-1,-1]];
let fourth=0;for(const A of orbit)for(const B of orbit)for(const C of orbit)for(const D of orbit)
 if(A[0]+B[0]+C[0]+D[0]===0&&A[1]+B[1]+C[1]+D[1]===0)fourth+=A[2]*B[2]*C[2]*D[2];
const s=[.8887883055798841/Math.sqrt(6),1.5394265217099148/Math.sqrt(l2)];
if(fourth!==90||Math.abs(l2-20.38636937265176)>1e-12)throw Error('Parseval or quartic');
return {firstNormSquared:6,sourcedNormSquared:l2,rawFourth:fourth,normalizedFourth:fourth/36,sourcedGradientScaled:h1,canonicalOverlaps:s,schur:s.map(x=>-3*x*x),neededVEV:s.map(x=>1/x),equalQuarticUpper:3*s[0]**2/(fourth/36)};
```
