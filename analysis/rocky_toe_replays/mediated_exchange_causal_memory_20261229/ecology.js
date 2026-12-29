function run(){
const n=8,N=96,T=200,p=1/(1+Math.exp(1)),G=3;
const rng=s=>()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/2**32};
function contact(x,L,R,k,b,i,j,mode,inverse){
let g=x[i];if(!g)return;let key=g===1?0:(mode==='same'?0:k[j]+g-2);const decode=()=>((R[j]-key)%n+n)%n;
function copy(){if(x[j]===0&&L[j]===1){x[j]=g;L[j]=0;}else if(x[j]===g&&L[j]===0){x[j]=0;L[j]=1;}}
function pump(rev){if(x[j]!==0)return;let r=decode();for(let z=0;z<n;z++){let a=rev?n-1-z:z;if(L[j]===0&&r===0&&b[j][a]===1){L[j]=1;r=a;b[j][a]=0;}else if(L[j]===1&&r===a&&b[j][a]===0){L[j]=0;r=0;b[j][a]=1;}}R[j]=(r+key)%n;}
if(inverse){copy();pump(true);}else{pump(false);copy();}}
function mutate(x,i,v){let a=1+v%G,b=1+Math.floor(v/G);if(x[i]===a)x[i]=b;else if(x[i]===b)x[i]=a;}
const out={};let raw={};
for(let mode of ['aligned','shifted','mixed','same','alignedMutation']){
 let all=[];
 for(let seed=1;seed<=64;seed++){
 let r=rng(seed),k=Array.from({length:N},()=>Math.floor(r()*n)),noise=Array.from({length:N},()=>Math.floor(r()*n));
 let R=k.map((a,i)=>mode==='mixed'?noise[i]:(a+(mode==='shifted'?1:0))%n),
 b=Array.from({length:N},()=>Array.from({length:n},()=>+(r()<p))),x=Array(N).fill(0),L=Array(N).fill(0);
 let order=Array.from({length:N},(_,i)=>i);for(let i=N-1;i>0;i--){let j=Math.floor(r()*(i+1));[order[i],order[j]]=[order[j],order[i]];}for(let i=0;i<12;i++)x[order[i]]=1+Math.floor(i/4);
 let serial=()=>JSON.stringify([x,L,R,k,b]),ini=serial(),energy=()=>x.filter(Boolean).length+L.reduce((s,a)=>s+a,0)+b.flat().reduce((s,a)=>s+a,0),en=energy(),ops=[],rows=[];
 function summary(){let a=Array(3).fill(0);for(let v of x)if(v)a[v-1]++;return [...a,L.reduce((s,a)=>s+a,0),b.flat().reduce((s,a)=>s+a,0),R.filter((a,i)=>a===k[i]).length];}
 for(let t=0;t<=T;t++){if(energy()!==en)throw Error('energy');if([0,1,4,16,64,200].includes(t))rows.push(summary());if(t===T)break;
 for(let z=0;z<N;z++){let i=Math.floor(r()*N),j=(i+(r()<.5?1:-1)+N)%N,s=r(),v=Math.floor(r()*G*G),m=mode==='alignedMutation'&&s<.02;ops.push([i,j,v,m]);if(m)mutate(x,i,v);else contact(x,L,R,k,b,i,j,mode,false);}}
 for(let [i,j,v,m] of ops.reverse()){if(m)mutate(x,i,v);else contact(x,L,R,k,b,i,j,mode,true);}if(serial()!==ini)throw Error('reverse');all.push(rows);
 }raw[mode]=all;out[mode]=[0,1,4,16,64,200].map((t,i)=>({t,mean:Array.from({length:6},(_,g)=>all.reduce((s,r)=>s+r[i][g],0)/all.length)}));}
return {out,raw,p};
}
function onePatch(n=8){let p=1/(1+Math.exp(1)),res={};for(let mode of ['aligned','shifted','mixed','same']){let a=[0,0,0],cases=0;for(let k=0;k<n;k++)for(let z=0;z<(mode==='mixed'?n:1);z++)for(let mask=0;mask<2**n;mask++){let b=Array.from({length:n},(_,i)=>(mask>>i)&1),m=b.reduce((s,x)=>s+x,0),prob=p**m*(1-p)**(n-m)/(n*(mode==='mixed'?n:1)),R=mode==='mixed'?z:(k+(mode==='shifted'?1:0))%n;for(let g=0;g<3;g++){let key=(g===0||mode==='same')?0:k+g-1,r=(R-key+n)%n,L=0,x=b.slice();for(let i=0;i<n;i++){if(L===0&&r===0&&x[i]===1){L=1;r=i;x[i]=0;}else if(L===1&&r===i&&x[i]===0){L=0;r=0;x[i]=1;}}a[g]+=L*prob;cases++;}}res[mode]={a,cases};}return res;}
console.log(JSON.stringify({population:run(),single:onePatch()},null,2));
