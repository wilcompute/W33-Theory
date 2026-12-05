// Fixed pilot depth/sector umbrella; same conditional path target.
const fs=require('fs'),vm=require('vm');
const [sampler,instrument,L,steps,seed,N,source,strength,bonus]=process.argv.slice(2);
let src=fs.readFileSync(sampler,'utf8');
function patch(from,to){if(src.split(from).length!==2)throw Error('bad source patch '+from);src=src.replace(from,to);}
const frozen=[
 [[0,0,0],[3.83502341,3.52363139,3.00685079],[3.74386572,3.60736365,3.38819657],[3.07175083,3.3198561,3.35019644],[2.61123063,2.77162301,3.34844103]],
 [[0,0,0],[3.83502341-.075,3.52363139+.171,3.00685079+.294],[3.74386572-.095,3.60736365+.270,3.38819657+.237],[3.07175083-.238,3.3198561+.405,3.35019644+.062],[2.61123063-.221,2.77162301+.405,3.34844103+.062]]
];
const arr=frozen[+(source==='bend')];
if(![0,1,2].includes(+bonus)||![1].includes(+strength)||!((+L===5&&+N===1422)||(+L===2&&+N===64)))throw Error('invalid experimental setting');
patch('function tag(){',`
const fit=${JSON.stringify(arr)}, biasStrength=${+strength},lateTilt=${+bonus};
function bias(d,w){
 const A=[0,1,2,3,4].map(k=>Math.floor(k*nmax/4));
 let i=0;while(i<3&&d>A[i+1])i++;
 let p=(d-A[i])/(A[i+1]-A[i]);
 if(i===0)p=(1-Math.exp(-3*p))/(1-Math.exp(-3));
 let h=Math.min(1,Math.max(0,4*d/nmax-2));
 return -biasStrength*(fit[i][w]+p*(fit[i+1][w]-fit[i][w]))+lateTilt*h;
}
function tag(){`);
patch('n*Math.log(lam[old]/lam[dest]);','n*Math.log(lam[old]/lam[dest])+bias(n,dest)-bias(n,old);');
patch('if(Math.log(U())<A){n+=k;', 'if(Math.log(U())<A+bias(n+k,w)-bias(n,w)){n+=k;');
patch('if(Math.log(U())<A){n-=k;', 'if(Math.log(U())<A+bias(n-k,w)-bias(n,w)){n-=k;');
patch('return {L,nmax,steps,lambda:lam,','return {L,nmax,steps,lambda:lam,fit, biases:[0,1,2,3,4].map(i=>[0,1,2].map(w=>bias(Math.floor(i*nmax/4),w))),');
if(source==='bend'){
 patch('let dir=1;','reset();let dir=1;');
 patch('e=w*L;}','e=w*L;act(2+(w?1:0));}');
 patch('(e-w*L)-(oldE-old*L)','(e-w*L-(w?2:4))-(oldE-old*L-(old?2:4))');
}
const proc={argv:['node',instrument,sampler,L,steps,seed,'anchor16','lift',N],cpuUsage:process.cpuUsage.bind(process)};
const inject=id=>id==='fs'?{readFileSync:f=>{if(f!==sampler)throw Error('unexpected source');return src}}:require(id);
vm.runInNewContext(fs.readFileSync(instrument,'utf8'),{console,process:proc,require:inject});
