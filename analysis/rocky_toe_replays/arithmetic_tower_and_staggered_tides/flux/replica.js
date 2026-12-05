// Fixed pilot depth/sector umbrella; same conditional path target.
const fs=require('fs'),vm=require('vm');
const [sampler,L,steps,seed,N,source,mode,spanArg]=process.argv.slice(2);
const span=+spanArg||64;
let src=fs.readFileSync(sampler,'utf8');
function patch(from,to){if(src.split(from).length!==2)throw Error('bad source patch '+from);src=src.replace(from,to);}
const frozen=[
 [[0,0,0],[3.83502341,3.52363139,3.00685079],[3.74386572,3.60736365,3.38819657],[3.07175083,3.3198561,3.35019644],[2.61123063,2.77162301,3.34844103]],
 [[0,0,0],[3.83502341-.075,3.52363139+.171,3.00685079+.294],[3.74386572-.095,3.60736365+.270,3.38819657+.237],[3.07175083-.238,3.3198561+.405,3.35019644+.062],[2.61123063-.221,2.77162301+.405,3.34844103+.062]]
];
const arr=frozen[+(source==='bend')];
if(!['swap','none','fixed','gibbs'].includes(mode)||!((+L===5&&+N===1422)||(+L===2&&+N===64)))throw Error('invalid experimental setting');
patch('function tag(){',`
const fit=${JSON.stringify(arr)}; let biasStrength=1;
function unit(d,w){
 const A=[0,1,2,3,4].map(k=>Math.floor(k*nmax/4));
 let i=0;while(i<3&&d>A[i+1])i++;
 let p=(d-A[i])/(A[i+1]-A[i]);
 if(i===0)p=(1-Math.exp(-3*p))/(1-Math.exp(-3));
 return -(fit[i][w]+p*(fit[i+1][w]-fit[i][w]));
}
function bias(d,w){return biasStrength*unit(d,w);}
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

patch('function run(L,nmax,steps,seed,','function* run(L,nmax,steps,seed,');
patch('for(let i=0;i<steps;i++){',`
const ds=[0,1,2,3,4].map(k=>Math.floor(k*nmax/4));
const anchorUnits=ds.flatMap(d=>[0,1,2].map(w=>unit(d,w)));
let C=new Int32Array(15), localEnd=0, wasAtEnd=false;
for(let i=0;i<steps;i++){
 if(i%SPAN===0){
   const report={n,w,unit:unit(n,w),anchorUnits,lam,C,localEnd};
   biasStrength=yield report;
   C=new Int32Array(15);localEnd=0;
 }
`);
patch('if(i<burn)continue;if(n===nmax)wide=true;',`
 if(w===0&&n===0&&dir===1)reset();
 if(i<burn)continue;
 const j=ds.indexOf(n); if(j>=0)C[3*j+w]++;
 if(n===nmax&&!wasAtEnd)localEnd++;
 wasAtEnd=n===nmax;
 if(n===nmax)wide=true;
`);
patch('return {L,nmax,steps,lambda:lam,fit, biases:', 'return {C,localEnd,L,nmax,steps,lambda:lam,fit, biases:');
src=src.slice(0,src.indexOf("const [L,steps,seed,method,lift,customN,impl]="))+"\nrun;";
const run=vm.runInNewContext(src,{process,SPAN:span});
const lam=+L===2?[1.83,1.795,1.70]:[1.75,1.748,1.743];
const strengths=mode==='fixed'?[1,1,1]:[0,.75,1.5];
let prng=(+seed+817465)|0;function U(){prng^=prng<<13;prng^=prng>>>17;prng^=prng<<5;return(prng>>>0)/4294967296;}
const x=strengths.map((_,j)=>run(+L,+N,+steps,+seed+91763*j,+L===2?.075:.227,.02,lam,true,true,'anchor16',true));
const T=Array.from({length:3},()=>Array(15).fill(0)); const ends=[0,0,0],trials=[0,0],wins=[0,0],deepWins=[0,0];const start=process.cpuUsage();const labels=[0,1,2];
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
let prev=x.map(t=>t.next().value);const anchorUnits=prev[0].anchorUnits;
for(let i=0;i<Math.ceil(+steps/span);i++){
 const result=x.map((t,j)=>t.next(strengths[labels[j]]));
 result.forEach((q,j)=>{const v=q.value,k=labels[j]; for(let p=0;p<15;p++)T[k][p]+=v.C[p];ends[k]+=v.localEnd;});
 if(mode==='gibbs'&&!result[0].done){
  const u=result.map(x=>x.value.unit);
  const l=perms.map(p=>p.reduce((k,j,i)=>k+strengths[j]*u[i],0));
  const m=Math.max(...l), p=l.map(v=>Math.exp(v-m));
  let r=U()*p.reduce((a,b)=>a+b,0), j=0;
  while(j<5&&r>=p[j])r-=p[j++];
  for(let k=0;k<2;k++){
   const a=labels.indexOf(k),b=perms[j].indexOf(k); trials[k]++;
   if(a!==b){wins[k]++; if(Math.abs(result[a].value.n-result[b].value.n)>=+N/2)deepWins[k]++;}
  }
  labels.splice(0,3,...perms[j]);
 }
 if(mode==='swap'&&!result[0].done){
  const k=i%2, a=labels.indexOf(k),b=labels.indexOf(k+1), u=result[a].value,v=result[b].value;
  trials[k]++;
  if(Math.log(U())<(strengths[k]-strengths[k+1])*(v.unit-u.unit)){
   wins[k]++; if(Math.abs(u.n-v.n)>=+N/2)deepWins[k]++;
   labels[a]=k+1; labels[b]=k;
  }
 }
}
console.log(JSON.stringify({L:+L,N:+N,steps:+steps,seed:+seed,source,mode,span,lam,strengths,anchorUnits,T,ends,trials,wins,deepWins,cpu:Object.values(process.cpuUsage(start)).reduce((a,b)=>a+b)*1e-6}));
