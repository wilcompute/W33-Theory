/* Change only the deterministic list of allowed transfer depths. */
const fs=require("fs"),vm=require("vm");
const [sampler,instrument,L,steps,seed,method,N,guide]=process.argv.slice(2);
const source=fs.readFileSync(sampler,"utf8");
const insertion=`
if(jump){
 anchors.clear();
 for(let q=0;q<=4;q++)anchors.add(Math.floor(nmax*q/4));
 const grids={
  anchor101:[8,8,24,24], anchor102:[24,24,8,8],
  anchor103:[24,8,8,24], anchor104:[8,24,24,8],
  anchor105:[12,12,12,12],anchor106:[20,20,20,20],
 };
 const s=grids[method]??[jump,jump,jump,jump];
 for(let q=0;q<4;q++){
  const lo=Math.floor(nmax*q/4),hi=Math.floor(nmax*(q+1)/4);
  const num=Math.ceil((hi-lo)/s[q]);
  for(let k=1;k<num;k++)anchors.add(lo+Math.floor(k*(hi-lo)/num));
 }
 if(!(method in grids)) {
  anchors.clear(); for(let q=0;q<=4;q++)anchors.add(Math.floor(nmax*q/4));
  for(let i=0;i<nmax;i+=jump)anchors.add(i);
 }
}`;
const search='if(jump){for(let i=0;i<nmax;i+=jump)anchors.add(i);}';
if(source.split(search).length!==2)throw Error("source mismatch");
const patched=source.replace(search,insertion).replace('let dir=1;','reset();let dir=1;').replace('e=w*L;}','e=w*L;act(2+(w?1:0));}').replace('(e-w*L)-(oldE-old*L)','(e-w*L-(w?2:4))-(oldE-old*L-(old?2:4))').replace("a,.02,lam,true", (guide??"a")+",.02,lam,true");
const proc={argv:["node",instrument,sampler,L,steps,seed,method,"lift",N],cpuUsage:process.cpuUsage.bind(process)};
const inject=id=>id==="fs"?{readFileSync:f=>{if(f!==sampler)throw Error("unexpected source");return patched}}:require(id);
vm.runInNewContext(fs.readFileSync(instrument,"utf8"),{console,process:proc,require:inject});
