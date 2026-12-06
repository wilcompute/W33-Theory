function replay() {
  const parity = x => x.toString(2).replaceAll("0","").length % 2;
  const pop = x => x.toString(2).replaceAll("0","").length;
  const key = s => s.join(",");
  const ordered = s => s.sort((a,b)=>a-b);
  function extend(spaces, singular) {
    const next = new Map();
    for (const space of spaces.values()) {
      for (const vector of singular) {
        if (space.includes(vector)) continue;
        const coset = space.map(v=>v^vector);
        if (coset.every(v=>singular.has(v))) {
          const larger = ordered(space.concat(coset));
          next.set(key(larger),larger);
        }
      }
    }
    return next;
  }
  function check(condition, message) { if (!condition) throw Error(message); }
  const rows=[];
  for (const m of [2,3,4]) {
    const half=2**m, ambient=half**2;
    const u = Array.from({length:half},(_,i)=>i);
    const singular = new Set(Array.from({length:ambient},(_,i)=>i).filter(v=>!parity((v&(half-1))&(v>>m))));
    let spaces=new Map([["0",[0]]]);
    for(let j=0;j<m-1;j++) spaces=extend(spaces,singular);
    const support=extend(spaces,singular);
    const sign = space => (-1)**(m-Math.log2(space.filter(v=>v<half).length));
    const size = u.reduce((p,i)=> i<m?p*(1+2**i):p,1);
    check(support.size===size,"support count");
    const boundary=new Map();
    for (const s of support.values()) {
      const basis=[];
      let span=[0];
      for(const v of s) if(!span.includes(v)){
        basis.push(v);
        span=span.concat(span.map(x=>x^v));
      }
      for(let a=1;a<half;a++){
        const f=key(ordered(span.filter((v,i)=>!parity(i&a))));
        if(!boundary.has(f))boundary.set(f,[]);
        boundary.get(f).push(sign(s));
      }
    }
    check(boundary.size===spaces.size && [...boundary.values()].every(coeffs=>coeffs.length===2&&coeffs[0]+coeffs[1]===0),"boundary");
    let seed=657+m;
    const rng = () => {seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/2**32;};
    for(let trial=1;trial<1000;trial++){
      const moves=[];
      for(let i=0;i<12*m;i++){
        const from=Math.floor(rng()*2*m);
        const to=Math.floor(rng()*(from<m?m:2*m));
        if(from!==to)moves.push([from,to]);
      }
      const map = x => {
        for(const [from,to] of moves)x^=((x>>from)&1)<<to;
        return x;
      };
      const shared=[];
      for(const s of support.values()){
        const image=ordered(s.map(map));
        if(support.has(key(image)))shared.push([key(image),sign(s)*sign(image)]);
      }
      if(shared.length===1){
        check(shared[0][0]===key(u)&&shared[0][1]===1,"pairing");
        rows.push({m,size,faces:boundary.size,trial,columns:Array.from({length:2*m},(_,i)=>map(1<<i)),pairing:1,
          lower:Math.ceil((4*(half-1)+2)/3)});
        break;
      }
    }
  }
  check(rows.length===3,"witnesses");
  const r=2**(-13/2), eta=.2, g=.15;
  const modes=Array.from({length:88},(_,i)=>[2**(-1-i),(1-r*r)**2 * (r*r)**(1+i)]);
  const phases=Array.from({length:2048},(_,i)=>Math.cos(2*Math.PI*i/2048));
  function traces(x) {
    let scale=0, add=0;
    for(const [weight,lam] of modes){
      let integral=0;
      for(const cos of phases)integral+=x/(x+lam*(1+2*eta*cos)**2);
      scale+=weight*integral/phases.length;
      add+=weight*(x/Math.sqrt(x+lam)/Math.sqrt(x+lam+4*g*g));
    }
    return [scale,add];
  }
  const slopes=[2,4,8,12].map(depth=>{
    const x=.37*modes[depth-1][1];
    const old=traces(x), next=traces(x*r*r);
    return [depth,...next.map((v,i)=>Math.log(v/old[i])/Math.log(r*r))];
  });
  check(Math.abs(slopes[3][1]-1/13)<1e-10&&Math.abs(slopes[3][2]-15/26)<1e-10,"exponent");
  return {rows,slopes};
}
console.log(JSON.stringify(replay(),null,2));

