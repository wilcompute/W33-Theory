function clock(){
 const ck=(x,m)=>{if(!x)throw Error(m)},overlap=(d,t)=>{let x=0,y=0;for(let k=0;k<d;k++){x+=Math.cos(k*t)/d;y+=Math.sin(k*t)/d;}return x*x+y*y;},rows=[];
 for(let d of [2,3,5,8,13,21,34]){let mean=(d-1)/2,varE=(d*d-1)/12,F=4*varE,max=0;for(let j=1;j<d;j++)max=Math.max(max,overlap(d,2*Math.PI*j/d));ck(max<1e-27,"orthogonal clock ticks");
 let h=1e-4/d,estimated=4*(1-overlap(d,h))/h**2;ck(Math.abs(estimated/F-1)<1e-5,"QFI");
 let outcome=[];for(let t of [0,.1,.5,1]){let p=Array.from({length:d},(_,j)=>overlap(d,t-2*Math.PI*j/d));ck(Math.abs(p.reduce((s,x)=>s+x,0)-1)<1e-12,"clock normalization");outcome.push({relativePhase:t,probabilities:p});}
 rows.push({d,mean,varE,relativeQFI:F,localClockQFI:0,localSystemQFI:0,commonGeneratorQFI:0,orthogonalityResidual:max,estimated,cramerRaoSingleTrial:1/Math.sqrt(F),tick:2*Math.PI/d,outcome});}
 // Dephase correlated energy state, or retain one pair: relative QFI for block pure superpositions.
 let dephasing=[];for(let d of [4,8,16])for(let block of [1,2,4,8,16].filter(x=>x<=d)){let F=0;for(let j=0;j<d;j+=block){let n=Math.min(block,d-j);F+=n/d*(n*n-1)/3;}ck(Math.abs(F-(block*block-1)/3)<1e-12,"block");dephasing.push({d,block,relativeQFI:F,retainedFraction:F/((d*d-1)/3)});}
 return {rows,dephasing,scope:"stationary entangled energy-matched state, phase shift on one factor; relative QFI assumes allowed joint measurements in fixed total-energy sector. No physical tick scale, metric or gravitational clock coupling derived."};
}
function gaugeMemory(){
 // Exact observability closure for all binary linear reversible updates on 3 bits and one initial readout.
 const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},dot=(a,b)=>pop(a&b)%2,apply=(M,x)=>M.reduce((s,r,i)=>s|(dot(r,x)<<i),0),trans=(M,x)=>M.reduce((s,r,i)=>s^((x>>i&1)?r:0),0),hist={};let count=0;
 for(let a=1;a<8;a++)for(let b=1;b<8;b++)for(let c=1;c<8;c++){let M=[a,b,c];if(new Set(Array.from({length:8},(_,i)=>apply(M,i))).size!==8)continue;count++;let v=1,obs=new Set();while(!obs.has(v)){obs.add(v);v=trans(M,v);}let states=new Set(Array.from({length:8},(_,x)=>[...obs].map(r=>dot(r,x)).join(""))).size;hist[states]=(hist[states]||0)+1;}
 ck(count===168,"GL3");return {reversibleLinearUpdates:count,initialObservableBits:1,distinguishableHistoryStates:hist,scope:"fixed deterministic linear update and one readout, no interventions; exact observable orbit rank over F2"};
}
console.log(JSON.stringify({clock:clock(),gaugeMemory:gaugeMemory()},null,2));
