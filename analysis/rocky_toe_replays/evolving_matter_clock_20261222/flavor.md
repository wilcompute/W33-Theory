# Stable cross-coupled hexagonal scalar alignment

Checked current master f3fd9e8e0 and the Pass 13042 overlap inputs. This extends the normalized hexagonal one-shell comparator, not the resolved F1 vacuum. Write x,y for canonical constant and first odd mode amplitudes. Take V=−μ²(x²+r y²)/2+g(x⁴+2t x² y²+b y⁴)/4, r=1−λ1/μ²≤1 and g>0. Translation and the order-three rotation preserve these modes; inversion sends y to −y, so the cross coupling is invariant. x→−x is imposed as a separate symmetry if needed. Coexistence at an interior minimum requires b−t²>0 because the Hessian there is 2g diag(x,y) [[1,t],[t,b]] diag(x,y). The squared VEV ratio is (r−t)/(b−rt), for positive squared amplitudes.

1. **Stable cross-coupling no-go.** For the same microscopic self quartic, normalized mode geometry fixes b=5/2. In any coexistence solution with |t|<√b, the ratio increases with r wherever b−rt>0, as its derivative is (b−t²)/(b−rt)². For fixed t its maximal r≤1 gives (1−t)/(b−t) (when coexistence possible). This expression decreases with t, so the supremum at t→−√b is 1/√b. Thus even arbitrary attractive cross coupling yields absolute inverse-seesaw D/Delta below 0.249802, not 3. A literal shared local scalar term ∫(x+y fhat)^4 gives t=3, so interior coexistence is unstable because 5/2−9<0. More strongly, untruncated shared scalar with standard gradient and uniform local double-well has only constant global minima (gradient nonnegative, local potential ≥ its pointwise minimum); this does not rule out metastable states or distinct scalar fields.

2. **Calibrated positive control.** Permit an independent effective odd quartic b, but let a single tachyonic scale source both masses, set λ1/μ²=1/2, and include nonzero repulsive t=1/20. Let w=|Yodd|²=.8887883055798841²/6. Choosing b=rt+(r−t)w≈.08424585 gives exactly y²/x²=1/w. The squared amplitudes are determined by convex minimization in x²,y², not assigned independently. At μ²=g=1 the Hessian is positive and all four sign-related minima are global. Equal microscopic vertices now give |D/Delta|=3. But this calibrated value of b is not protected by inversion or rotation: at fixed t,r the fractional ratio sensitivity to b is −b/(b−rt)≈−1.42. A physical selection mechanism must explain b and why r stays fixed, not add a VEV by hand. With r=1/2, the requisite underlying odd self quartic is b/(5/2) of the even one if the only spatial reduction is the local quartic moment. This is a small effective coupling; no claim symmetry enforces it.

Related coupled-order-parameter benchmark: https://arxiv.org/abs/2203.01168. Replay body:
```js
const w=.8887883055798841**2/6, R=1/w, r=.5,t=.05,b=r*t+(r-t)/R;
const det=b-t*t, x=(b-t*r)/det,y=(r-t)/det;
const tr=2*x+2*b*y, delta=4*x*y*det;
const ev=[(tr-Math.sqrt(tr*tr-4*delta))/2,(tr+Math.sqrt(tr*tr-4*delta))/2];
let max=0;for(let j=0;j<100;j++){const t=(2*j/100-1)*Math.sqrt(2.5)*.999;for(let i=0;i<=100;i++){const r=i/100,det=2.5-t*t,x=(2.5-t*r)/det,y=(r-t)/det;if(x>0&&y>0)max=Math.max(max,3*w*y/x);}}
if(det<=0||ev[0]<=0||Math.abs(3*w*y/x-3)>1e-12||max>=3*w/Math.sqrt(2.5))throw Error('control');
return {noGoSup:3*w/Math.sqrt(2.5),sampleMax:max,positive:{b,det,xSquared:x,ySquared:y,ratio:3*w*y/x,hessian:ev,bLogSensitivity:-b/(b-r*t)}};
```