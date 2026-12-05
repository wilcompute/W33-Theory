/* Instrument the pinned flux sampler; do not modify its transition kernel. */
const fs = require("fs"), vm = require("vm");
const [sampler, ...samplerArgs] = process.argv.slice(2);
if (!sampler) throw Error("usage: node regen_flux.js path/to/flux_block_replay.js L steps seed method");
let src = fs.readFileSync(sampler, "utf8");
function patch(from,to){
  if(src.split(from).length!==2) throw Error("unexpected sampler source");
  src=src.replace(from,to);
}
patch("let dir=1;let burn=Math.floor(steps/10);",`
let dir=1;let burn=Math.floor(steps/10);
let hit=-1,last=-1,burnCPU=null,H=new Int32Array(15),ds=[0,1,2,3,4].map(k=>Math.floor(k*nmax/4)),cycles=[];
`);
patch("if(i<burn)continue;if(n===nmax)wide=true;",`
if(w===0&&n===0&&dir===1)reset(); // Canonicalize Fenwick and flux state at the atom.
if(i<burn)continue;
if(!burnCPU)burnCPU=process.cpuUsage();
if(hit<0){
  if(w===0&&n===0&&dir===1)hit=last=i;
}else{
  const ix=ds.indexOf(n); if(ix>=0)H[3*ix+w]++;
  if(w===0&&n===0&&dir===1){
    cycles.push([i-last,...H]);
    H.fill(0);
    last=i;
  }
}
if(n===nmax)wide=true;
`);
patch("return {L,nmax,steps,lambda:lam,",`
return {cycles, hit, last, burnCPU:process.cpuUsage(burnCPU), seedIndex:SEED_FROM_ARGS, L,nmax,steps,lambda:lam,
`);
src=src.replace("SEED_FROM_ARGS",Number(samplerArgs[2]));
vm.runInNewContext(src,{console,process:{
  argv:["node",sampler,...samplerArgs],
  cpuUsage:process.cpuUsage.bind(process)
}});
