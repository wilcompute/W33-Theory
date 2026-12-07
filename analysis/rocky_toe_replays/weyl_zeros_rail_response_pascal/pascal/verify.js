// Run with node. Output includes exact incidence and orientation checks.
const assert = (condition, message) => { if (!condition) throw Error(message); };
const mod = (value, n) => (value % n + n) % n;
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}
function replay(fieldPolynomial, degree) {
  const q = 1 << degree;
  const n = q - 1;
  const exponents = [];
  const logs = new Map();
  let power = 1;
  for (let exponent = 0; exponent < n; exponent++) {
    assert(!logs.has(power), "x is not primitive");
    exponents.push(power);
    logs.set(power, exponent);
    power <<= 1;
    if (power & q) power ^= fieldPolynomial;
  }
  assert(power === 1, "generator loop does not close");
  const used = new Set();
  const layers = [];
  const short = [];
  const directions = (a, b) => new Set([a, b, a - b, -a, -b, b - a].map(d => mod(d, n)));
  for (let a = 1; a < n; a++) {
    if (used.has(a)) continue;
    const b = logs.get(exponents[a] ^ 1);
    const steps = directions(a,b);
    assert(steps.size === 6 || steps.size === 2, "bad direction orbit");
    for (const d of steps) {
      assert(!used.has(d) && d, "direction overlap");
      used.add(d);
      const dPartner = logs.get(exponents[d] ^ 1);
      assert([...directions(d,dPartner)].every(step => steps.has(step)), "bad field assignment");
    }
    if (steps.size === 2) {
      short.push([a,b]);
      continue;
    }
    const edgeCensus = new Map();
    const faceCensus = new Set();
    const linkAtZero = new Map([...steps].map(d => [d,[]]));
    for (const sign of [1,-1]) {
      for (let i = 0; i < n; i++) {
        const f = [i,mod(i+sign*a,n),mod(i+sign*b,n)];
        const faceId = [...f].sort((x,y)=>x-y).join(",");
        assert(!faceCensus.has(faceId), "duplicate face");
        const values = f.map(j => exponents[mod(sign*j,n)]);
        assert((values[0]^values[1]^values[2]) === 0, "face does not satisfy field rule");
        faceCensus.add(faceId);
        for (let j=0; j<3; j++) {
          const u=f[j], v=f[(j+1)%3];
          const key=Math.min(u,v)*n+Math.max(u,v);
          const [orientation, count]=edgeCensus.get(key) ?? [0,0];
          edgeCensus.set(key,[orientation+(u<v?1:-1),count+1]);
        }
        if (f.includes(0)) {
          const [u,v]=f.filter(x=>x);
          linkAtZero.get(u).push(v);
          linkAtZero.get(v).push(u);
        }
      }
    }
    assert(edgeCensus.size === 3*n && faceCensus.size === 2*n, "wrong cell count");
    assert([...edgeCensus.values()].every(([orientation,count]) => orientation===0 && count===2), "bad edge incidence");
    assert([...linkAtZero.values()].every(neighbors=>neighbors.length===2), "bad link degree");
    const visited = new Set([a]);
    for (const u of visited) for (const v of linkAtZero.get(u)) visited.add(v);
    assert(visited.size === 6, "link must be one hexagon");
    layers.push({a,b,components:gcd(n,gcd(a,b))});
  }
  assert(used.size===n-1 && short.length===Number(degree%2===0), "bad direction coverage");
  const normalizedTori = layers.reduce((sum, layer)=>sum+layer.components,0);
  const extraCycles = n*(layers.length-1)-normalizedTori+1;
  const homology = short.length ? null : {b1:2*normalizedTori+extraCycles,b2:normalizedTori,extraCycles};
  let fourierResidual=0;
  for (let k=1;k<n;k++) {
    let eigenvalue=0;
    for (const {a,b} of layers) {
      for (const d of [a,b,a-b]) eigenvalue+=2-2*Math.cos(2*Math.PI*mod(k*d,n)/n);
    }
    for (const [a] of short) eigenvalue+=2-2*Math.cos(2*Math.PI*mod(k*a,n)/n);
    fourierResidual=Math.max(fourierResidual,Math.abs(eigenvalue-n));
  }
  const verticesByTorusCount={};
  for (const {components} of layers) {
    const size=n/components;
    verticesByTorusCount[size]=(verticesByTorusCount[size]??0)+components;
  }
  return {degree,n,layers:layers.length,verticesByTorusCount, shortTriangles:short.length*n/3,homology,fourierResidual,directions:degree===5?layers:undefined};
}
const geometry = [[3,0b1011],[4,0b10011],[5,0b100101],[7,0b10000011],[9,0b1000010001]]
  .map(([degree,polynomial])=>replay(polynomial,degree));
const weights = [0.01,0.001,0.0001].map(frequency=>{
  const spectralWeight = (energySquared) => frequency**2/(frequency**2+energySquared);
  return {frequency,pole:0.75+0.25*spectralWeight(1.25**2),
    zero:0.75*spectralWeight(0.2**2)+0.25*spectralWeight(1.25**2+0.2**2)};
});
function codeReplay() {
  const n = 31;
  const edgeId=(u,v)=>Math.min(u,v)*n+Math.max(u,v);
  const edgeSign=(u,v)=>u<v?1:-1;
  const edges=[];
  for(let u=0;u<n;u++) for(let v=u+1;v<n;v++) edges.push(edgeId(u,v));
  const byEdge=new Map(edges.map(e=>[e,[]]));
  const edgeLayer=new Map();
  const faceRows=[];
  const faces=replay(0b100101,5).directions;
  for(let layer=0;layer<faces.length;layer++){
    const {a,b}=faces[layer];
    for(const sign of [1,-1]) for(let i=0;i<n;i++){
      const face=[i,mod(i+sign*a,n),mod(i+sign*b,n)];
      const row=new Map();
      for(let j=0;j<3;j++){
        const u=face[j],v=face[(j+1)%3],id=edgeId(u,v);
        row.set(id,edgeSign(u,v));
        byEdge.get(id).push(faceRows.length);
        assert(!edgeLayer.has(id)||edgeLayer.get(id)===layer,"edge has two layers");
        edgeLayer.set(id,layer);
      }
      faceRows.push(row);
    }
  }
  const dual=faceRows.map(()=>[]);
  for(const [a,b] of byEdge.values()){
    dual[a].push(b);
    dual[b].push(a);
  }
  let girth=Infinity;
  for(let root=0;root<dual.length;root++){
    const distance=new Map([[root,0]]);
    const parent=new Map();
    for(const [u,d] of distance) for(const v of dual[u]){
      if(!distance.has(v)){
        distance.set(v,d+1);
        parent.set(v,u);
      }else if(parent.get(u)!==v&&parent.get(v)!==u){
        girth=Math.min(girth,d+distance.get(v)+1);
      }
    }
  }
  const pivots=new Map();
  for(const row of faceRows){
    const work=new Map([...row].map(([e,s])=>[e,mod(s,3)]));
    while(work.size){
      const pivot=Math.min(...work.keys());
      const value=work.get(pivot);
      if(!pivots.has(pivot)){
        pivots.set(pivot,new Map([...work].map(([e,s])=>[e,mod(s*value,3)])));
        break;
      }
      for(const [e,s] of pivots.get(pivot)){
        const entry=mod((work.get(e)??0)-value*s,3);
        if(entry) work.set(e,entry); else work.delete(e);
      }
    }
  }
  const u=faces[0].a,v=faces[1].a;
  const triangle=[[0,u],[u,v],[v,0]];
  const splitStar=new Map(edges.filter(id=>id<n&&edgeLayer.get(id)===0).map(id=>[id,1]));
  const pairing=triangle.reduce((sum,[a,b])=>sum+edgeSign(a,b)*(splitStar.get(edgeId(a,b))??0),0);
  assert(girth===6&&pivots.size===305&&splitStar.size===6&&pairing===1,"bad CSS witness");
  assert(faceRows.every(row=>[...row].reduce((sum,[e,s])=>sum+s*(splitStar.get(e)??0),0)===0),"bad X checks");
  return {edgeCount:edges.length,vertexRank:n-1,faceRank:pivots.size,logical:edges.length-n+1-pivots.size,dualGirth:girth,triangle:[0,u,v],splitStar:[...splitStar.keys()],pairing};
}

const results = {geometry,weights,code:codeReplay()};

console.log(JSON.stringify(results, null, 2));

