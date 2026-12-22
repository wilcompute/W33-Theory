// node gravity_scalar_stiffness.js
// x=a v. Integer versions of W, dW/dx share denominator (q+p)^2.
const assert = require('node:assert/strict');
const controls = [[1n,10n,100n,109n],[1n,5n,25n,29n],[1n,3n,9n,11n]];
for(const [p,q,n,d] of controls){
  const W=q*q-p*p, dW=-2n*q*q;
  const dressed=2n*q*W-p*dW;
  const relative=-q*dW;
  assert.equal(relative*d,n*dressed);
  // Universal quadratic W=(1-x)^2; denominator q^2.
  const U=(q-p)**2n, dU=-2n*q*(q-p);
  assert.equal(-q*dU,2n*q*U-p*dU);
}
console.log('Verified three exact universal controls and three Schwarzschild charge/energy mismatches.');
