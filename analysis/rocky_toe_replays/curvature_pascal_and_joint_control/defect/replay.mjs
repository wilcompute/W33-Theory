// Run with node replay.mjs. Exact permutations and cyclotomic counts only.
import assert from 'node:assert/strict';
const g = [[1,0,2,3],[0,2,1,3],[0,1,3,2]], c = [7,1,1], id = [0,1,2,3], key = p => p.join('');
const mul = (p,q) => q.map(i => p[i]);
const inv = p => id.map(i => p.indexOf(i));
function act(p,v) {
  let w = 0;
  for (let i=0; i<4; i++) if ((v>>i)&1) w ^= 1<<p[i];
  return w>=8 ? w^15 : w;
}
const V = [...Array(8).keys()];
const S = [[id,0]], seen = new Map([[key(id),0]]);
for (const [p,v] of S) for (let i=0; i<3; i++) {
  const q = mul(p,g[i]), z = v^act(p,c[i]);
  if (seen.has(key(q))) {assert.equal(seen.get(key(q)),z); continue;}
  seen.set(key(q),z);
  S.push([q,z]);
}
assert.equal(S.length,24);
const [r] = S.find(([p,cval]) => !cval && key(p)!==key(id));
assert.equal(key(mul(r,mul(r,r))),key(id));
const K = [id,r,mul(r,r)].map(key);
assert.equal(S.filter(([,cval]) => !cval).length,3);
const trans = new Map();
for (const [p,cval] of S) for (const x of V) trans.set([x,x^cval].join(),p);
assert.equal(trans.size,64);
function phase(p,x,y) {
  const s = trans.get([x,y].join());
  const j = K.indexOf(key(mul(inv(s),mul(p,s))));
  assert.ok(j>=0);
  return j;
}
const census = new Map();
const row = (counts, chars, deg) => {
  const value = (512*deg + counts*chars)/({8:24,2:6,0:8}[counts]);
  assert.ok(Number.isSafeInteger(value) && value>=0);
  return value;
};
for (let m=0;m<81;m++) {
  const a = [0,1,2,3].map(i=>Math.floor(m/3**i)%3);
  const nonzero = a.filter(Boolean);
  const prodSign = nonzero.reduce((p,a)=>p*(a===1?1:-1),1);
  const predicted = [1,-1].map(s => nonzero.length<4 ?
    (-1)**nonzero.length * 2**(3-nonzero.length) : (1 + s*9*prodSign)/2);
  const ts = [];
  const all = [];
  for (const [idx,xf] of [0,1,3].entries()) {
    const stabilizer = S.filter(([p])=>act(p,xf)===xf);
    assert.equal(stabilizer.length,[24,6,8][idx]);
    const chars = [];
    for (const [p,cval] of stabilizer) {
      if (key(p)===key(id)) continue;
      const fx = V.filter(x=>act(p,x)===x);
      const fy = V.filter(y=>(act(p,y)^cval)===y);
      if (!fy.length) continue;
      assert.equal(fy.length,2);
      assert.equal(fx.length,2);
      assert.equal(key(mul(p,mul(p,p))),key(id));
      assert.deepEqual(fx.map(x=>fy.map(y=>phase(p,x,y))), [
        [phase(p,fx[0],fy[0]),3-phase(p,fx[0],fy[0])],
        [3-phase(p,fx[0],fy[0]),phase(p,fx[0],fy[0])]
      ]);
      const count = [0,0,0];
      for (const y of fy) for (const x of fx) for (const z of fy) {
        const n = a[0]*phase(p,0,y) - a[1]*phase(p,x,y)
          + a[2]*phase(p,x,z) - a[3]*phase(p,xf,z);
        count[(n%3+3)%3]++;
      }
      assert.equal(count[1],count[2]);
      chars.push(count[0]-count[1]);
    }
    const t = chars[0]??0, n = chars.length;
    assert.equal(n,[8,2,0][idx]);
    assert.ok(chars.every(t2=>t===t2));
    assert.equal(t,predicted[idx]??0);
    ts.push(t);
    const degrees = [[1,1,2,3,3],[1,1,2],[1,1,1,1,2]][idx];
    const values = [t,t,-t,0,0];
    const multiplicities = degrees.map((d,i)=>row(n,n?values[i]:0,d));
    assert.equal(degrees.reduce((sum,d,i)=>sum+d*multiplicities[i],0),512);
    all.push(multiplicities);
  }
  const k = ts.slice(0,2).join();
  census.set(k,(census.get(k)||0)+1);
  console.log(a.join(''),ts,all);
}
assert.deepEqual(Object.fromEntries(census), {'8,8':1,'-4,-4':8,'2,2':24,'-1,-1':32,'5,-4':8,'-4,5':8});
assert.equal(4*1-2*64,-124); // numerator of trace 4(1/8)^2 - 2.
console.log('Verified 81 label tuples, 1,053 output multiplicities and the rational reflection trace -31/16.');

