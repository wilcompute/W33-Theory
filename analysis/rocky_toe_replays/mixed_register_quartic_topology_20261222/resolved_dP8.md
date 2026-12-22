# Resolved dP8 torsion locus: topology and the nonfinite-cover obstruction

Prior anchors: F1_MODEL.md, Passes 13081/13091, and the independent dP8 index-three candidate η=6c1, λ=±1/2 on the ordinary sectioned Weierstrass model. Consider the special exact j=0 3-torsion model y²+a3 y=x³ on dP8 with a3 generic in |3c1| and no other discriminant components (Δ=−27a3⁴). The gauge curve D is smooth genus four by adjunction, with D²=9 and c1·D=3. Generic exact-j=0 model with MW rank zero beyond torsion is assumed for the Shioda–Tate count; the Chern and cover obstruction need no rank assumption.

In local functions u=y+a3, v=y and a3=u−v, the total space near D is transverse surface A2, uv=x³, times D. Blow up (x,u,v); x-chart yields u/x·v/x=x and two exceptional lines, and the u and v charts are smooth. Since the split components remain distinguished, both exceptional surfaces E± are P1 bundles over D, with no matter enhancements at generic smooth a3. Consequently E±³=K_E²=8(1−g)=−24 by adjunction, e(E±)=4(1−g)=−12, c2(X)·E±=e(E±)−E±³=12. The zero section away from the A2 locus has c2·σ=c2(B)−c1²=10. Generic vertical surface over a transverse smooth curve H has c2·π*H=12 c1·H from 4 euler units per IV fiber and D=3c1; extend linearly. These are tangent Chern pairings, not visible bundle Chern classes.

The total Euler characteristic is 4e(D)=−24 because smooth torus fibers have euler number zero. Shioda–Tate with zero MW free rank gives h11=9+1+2=12, hence h21=24. Independent 6D F-theory bookkeeping (not a statement about heterotic matter): T=8,V=8,H=49; four adjoints have six nonzero weights each, so h21+1=49−24. Tate family count: 2 a1 coefficients + 7 a3 coefficients + 8 base deformations −1 scaling=16, with eight additional genus-related Cartan modes gives the same number; a1=0 specializes two of the Tate directions.

**Naive cover fails finiteness.** The untwisted conventional SU5 spectral equation affine near the singular point is a0+a2 x+a3^(V) y+a4 x²+a5 xy=0 in local trivializations (shifts of y vanish on D). Its value at x=y=0 on D is exactly a0. Coefficient a0 is a section of η=6c1; its restriction to D has degree 18, so either it vanishes identically (cover hits the singular locus over all D), or it has 18 zeros counting multiplicities. For generic transverse zeros, at each point both exceptional P1 components lie in the strict transform, because pullback equation vanishes on the entire contracted fiber and neither horizontal exceptional surface is a divisor component (a0 is not identically zero on D). Thus 36 rational curves are contracted by the projection of the cover to the base. The usual finite smooth spectral-cover hypothesis fails. One needs resolution-aware sheaves and fibral corrections before transplanting the smooth model's index, anomaly class, or normalized Yukawa calculation. This does not prohibit a modified spectral cover with appropriate fibral intersection data.

Primary sources: [Mordell–Weil 3-torsion resolution](https://arxiv.org/abs/2008.09117); [resolved spectral cover framework](https://doi.org/10.1016/j.nuclphysb.2020.115003); [resolved fibral Chern methods](https://arxiv.org/abs/2004.06104). Exact numerical replay body:
```js
const d=1,c2B=11,rankB=9,k=3,eta=6,degD=k*k*d,genus=1+(degD-k*d)/2;
const eD=2-2*genus,eX=4*eD,T=rankB-1,V=8,H=273-29*T+V;
const h11=rankB+1+2,h21=H-6*genus-1;
const h0=m=>1+m*(m+1)*d/2;
const deformations=h0(1)+h0(3)+8-1+2*genus;
const f=[4-4*genus,8-8*genus];
if(h21!==deformations||2*(h11-h21)!==eX)throw Error('Hodge crosscheck');
return {genus,eX,h11,h21,h21AtJZeroModuli:h21-h0(1),cartanC2:f[0]-f[1],cartanCube:f[1],c2Section:c2B-d,transverseCrossings:eta*k*d,exceptionalCoverCurves:2*eta*k*d};
```
