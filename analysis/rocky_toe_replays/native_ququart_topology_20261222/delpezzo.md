# A sharp degree-one del Pezzo selection for three-family SU(5) spectral data

The Pass 13091 potential withdrawal does not touch this index question. Work over a smooth complex del Pezzo base B, with standard sectioned FMW SU(n) data, n odd, λ∈Z+1/2, and smooth irreducible nonempty matter curve D=η−n c1. Let h=c1·D≥1 by ampleness. Adjunction gives D²=2g−2+h, so |N|=|2λ|[(n+1)h/2−1+g] for n≥3. For SU(5) the bracket is at least 2. Thus |N|=3 forces |2λ|=1, h=1,g=1. Then D²=1, and Hodge index gives 1≥deg(B)≥1 with equality forcing D≡c1. On a del Pezzo, Pic^0=0 and Pic is torsion-free, so D∼c1. This selects exactly degree-one del Pezzo (dP8), D∈|-K|, η=6c1, λ=±1/2 within the stated class. Unlike Pass 13091's rational-curve obstruction this is the complete smooth irreducible all-genus alternative. Generic anticanonical member on smooth dP8 is a smooth elliptic curve; |6c1| is base-point free (degree-one del Pezzo |-2K| free); D effective. These data pass the standard sufficient spectral-cover irreducibility conditions and integral FMW line class (n odd half-integer λ). This is a standard FMW candidate; no claim of constructing the resolved hexagonal torsion bundle/metric, calculating all cohomologies, or moduli stabilization.

Chern numbers under standard smooth Weierstrass formulas: c2(V)=6σ c1−5F, c2(TX)=12σ c1+(c2(B)+11 c1²)F=12σ c1+22F. The correction proportional to λ²−1/4 is zero, and c3(V)=±6. With a trivial hidden bundle residual Bianchi class is 6σ c1+27F, effective. Negative vertical coefficient alone is not a negative volume c2; e.g. on pullback ample cone the horizontal term is positive. The visible gauge commutant is SU(5) at Lie algebra level. The free-quotient obstruction remains: for freely acting finite Γ preserving equivariant bundle data, twisted chiral index downstairs is 3/|Γ| in magnitude for each Wilson character (equivariant Lefschetz vanishes on nonidentity), so a nontrivial free quotient compatible with this exact cover index can retain one family, not three. Indexed matter is not a viable SM spectrum, and hypercharge breaking/moduli dynamics remain separate.

Other odd ranks give independent controls: n≥9 impossible for three on a del Pezzo because bracket ≥4. n=7 forces g=0,h=1,D²=−1 and λ=±1/2, so an exceptional curve supplies the necessary index data (not a claim about physics of that embedding).

Sources: [FMW](https://arxiv.org/abs/hep-th/9701162), [standard irreducibility conditions](https://arxiv.org/abs/1308.0186), [Chern formulas](https://scoap3-prod-backend.s3.cern.ch/media/files/53592/10.1016/j.nuclphysb.2020.115003.pdf#page=41). Primary repo: analysis/PASS13091_ROUND.md. Algebraic proof does not depend on bounded census; integer replay below is a check of necessary tuples and Chern arithmetic.

```js
const out=[];for(const n of [3,5,7,9])for(let d=1;d<=9;d++)for(let h=1;h<=12;h++)for(let g=0;g<=12;g++)for(const l2 of [1,3,5,7,9]){
 const sq=2*g-2+h;
 if(d*sq>h*h)continue;
 if(l2*((n+1)*h/2-1+g)===3)out.push({n,d,h,g,l2,sq});
}
const su5=out.filter(x=>x.n===5);if(su5.length!==1||su5[0].d!==1||su5[0].g!==1)throw Error('classification');
const visibleVertical=-(5**3-5)/24,txVertical=11+11,brane=[12-6,txVertical-visibleVertical];
if(brane.join()!=='6,27')throw Error('Bianchi');
return {su5,visibleVertical,txVertical,brane,su7Necessary:out.filter(x=>x.n===7),su9:out.filter(x=>x.n===9)};
```

## Isotrivial hexagonal geometry versus global ternary translations
For B=dP8 choose generic g∈H⁰(B,−6K), f=0 in the Weierstrass equation y²=x³+g. All smooth fibers have j=0, and g=0 is smooth by base-point freedom and Bertini. Generic vanishing order one gives type II fibers and the total space is smooth at cusps because dg≠0. This is a direct smooth hexagonal background for the above standard spectral data, not the torsion specialization. The 3-division polynomial is 3x(x³+4g). A global point with x=0 needs g=y²; the other possibility x³=−4g requires y²=−3g, again g a square over the complex base function field. Hence nontrivial global 3-torsion exists exactly when g is a square in the function field after a rational trivialization of −K. Generic simple zeros forbid it. The square specialization has discriminant vanishing order at least four along the zero curve (generic type IV) and needs a new resolution/cover/Chern computation. A locally hexagonal shape alone does not imply global ternary translations.
