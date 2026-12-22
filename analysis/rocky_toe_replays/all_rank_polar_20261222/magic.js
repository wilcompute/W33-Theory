const assert=require('node:assert/strict');
const mod=(x,n)=>((x%n)+n)%n;
const f=[0,1,-1];
const xy=n=>[mod((n%3)-Math.floor(n/3),3),Math.floor(n/3)];
const rook=(u,v)=>u[0]===v[0]&&u[1]!==v[1]||u[1]===v[1]&&u[0]!==v[0];
const verts=Array.from({length:9},(_,n)=>xy(n));
assert.equal(new Set(verts.map(z=>z.join(','))).size,9);
for(let n=0;n<9;n++)assert(rook(verts[n],verts[(n+1)%9]));
const E=Array.from({length:9},(_,k)=>2*Math.cos(2*Math.PI*k/9));
assert(E[4]<E[3] && E[5]<E[6]);const gap=E[3]-E[4];
for(let k=0;k<9;k++)assert([4,5].includes(k)||E[k]>=E[3]-1e-12);
// Exact modulo-nine phases for every n and every Fourier eigenstate.
let phases=0;
for(let k=0;k<9;k++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){
 const n=a+3*b;
 assert.equal(mod(-k*n,9),mod(-k*a-3*k*b,9));phases++;
}
const corr={4:[0,0,3],5:[0,6,0]};
for(let k of [4,5])for(let a=0;a<3;a++){
 const pre=k===4?mod(-a,3):a;
 assert.equal(mod(-k*pre+corr[k][a],9),mod(f[a],9));phases++;
}
assert.notEqual(mod(4,3),mod(5,3));
// Count all unoriented Hamiltonian cycles of the labelled rook graph.
const cycles=[];function rec(path,mask){
 if(path.length===9){if(rook(verts[path[8]],verts[0])&&path[1]<path[8])cycles.push(path);return;}
 for(let v=1;v<9;v++)if(!(mask>>v&1)&&rook(verts[path.at(-1)],verts[v]))rec(path.concat(v),mask|(1<<v));
}rec([0],1);
const edges={};for(let p of cycles)for(let i=0;i<9;i++){let u=p[i],v=p[(i+1)%9],key=[Math.min(u,v),Math.max(u,v)].join(',');edges[key]=(edges[key]||0)+1;}
assert.equal(Object.keys(edges).length,18);
assert.equal(new Set(Object.values(edges)).size,1);
// Ground-space spectral filtering via polynomial in H (not a free stabilizer map).
const ev=[E[0],E[1],E[2],E[3],E[4]];
const filter=x=>ev.slice(0,4).reduce((a,y)=>a*(x-y)/(ev[4]-y),1);
for(let k=0;k<9;k++)assert(Math.abs(filter(E[k])-([4,5].includes(k)?1:0))<1e-12);
// Relative phase sentinels on affine outer 8-code (exact 27 source checks).
let accepted=[],rejected=0;
for(let e=0;e<3;e++)for(let r=0;r<3;r++)for(let s=0;s<3;s++){
 const flag=[mod(r-e,3),mod(s-e,3)];
 if(flag.every(v=>v===0))accepted.push([e,r,s]);else rejected++;
}
assert.deepEqual(accepted,[[0,0,0],[1,1,1],[2,2,2]]);
const mediator=[];
for(let Delta of [0.1,1,10])for(let h of [.01,.25,1,5]){
 const L=E.map(v=>2-v);
 const low=L.map(l=>(Delta-Math.sqrt(Delta*Delta+4*h*h*l))/2);
 assert(Math.abs(low[4]-low[5])<1e-12);
 for(let k=0;k<9;k++)if(![4,5].includes(k))assert(low[k]>low[4]);
 let prob=(1+Delta/Math.sqrt(Delta*Delta+4*h*h*L[4]))/2;
 assert(prob>.5&&prob<1);
 // Direct eigenvector on the two-dimensional singular-value block.
 const g=h*Math.sqrt(L[4]),v=Math.sqrt(prob),e=-Math.sqrt(1-prob);
 assert(Math.abs(g*e-low[4]*v)<2e-10);
 assert(Math.abs(g*v+Delta*e-low[4]*e)<2e-10);
 mediator.push({Delta,h,gap:low[3]-low[4],vertexSuccess:prob});
}
console.log(JSON.stringify({mediator,cycle:verts,spectrum:E,ground:[4,5],gap,phaseChecks:phases,unorientedCycles:cycles.length,uniformEdgeMultiplicity:Object.values(edges)[0],accepted,rejected},null,2));
