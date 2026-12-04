/* Conditional-tag martingale increments on regenerative excursions. */
const fs=require('fs'),vm=require('vm');
const [src, size, steps, seed, m, enabled='1']=process.argv.slice(2)
let js=fs.readFileSync(src,'utf8')
function patch(a,b){if(js.split(a).length!==2)throw Error('unexpected source '+a);js=js.replace(a,b)}
patch('function tag(){','let active=false;const C=new Float64Array(6); function tag(){')
patch('if(valid&&Math.log(U())<logA){',`
const accepted=valid && Math.log(U())<logA;
if(active) {
 const e=+accepted-(valid?Math.exp(Math.min(0,logA)):0);
 const k=(n===nmax?0:3);
 if(n>=nmax/2){C[k+old]-=e;C[k+dest]+=e;}
}
if(accepted){`)
patch('let dir=1;let burn=Math.floor(steps/10);',`
let dir=1;let burn=Math.floor(steps/10);let hit=-1,last=-1,burnCPU=null;
let H=new Int32Array(3),cycles=[];`)
patch('let u=U();',`
active=${+enabled!==0} && hit>=0;
let u=U();`)
patch('if(i<burn)continue;if(n===nmax)wide=true;',`
if(w===0&&n===0&&dir===1)reset();
if(i<burn)continue;if(!burnCPU)burnCPU=process.cpuUsage();
if(hit<0){if(w===0&&n===0&&dir===1)hit=last=i;}
else {
 if(n===nmax)H[w]++;
 if(w===0&&n===0&&dir===1){
  cycles.push([i-last,...H,...C]);H.fill(0);C.fill(0);last=i;
 }
}
if(n===nmax)wide=true;`)
patch('return {L,nmax,steps,lambda:lam,','return {cycles,hit,last,burnCPU:process.cpuUsage(burnCPU),L,nmax,steps,lambda:lam,')
vm.runInNewContext(js,{console,process:{argv:['node',src,size,steps,seed,m],cpuUsage:process.cpuUsage.bind(process)}})
