import fs from 'node:fs';
const out={shell:[],lifts:[],coherent:[]};
function comb(m){let c=[1n];for(let j=1;j<=m;j++)c.push(c[j-1]*BigInt(m-j+1)/BigInt(j));return c}
function logBig(a){if(!a)return -Infinity;let s=a.toString();return Math.log(Number(s.slice(0,15)))+(s.length-Math.min(15,s.length))*Math.log(10)}
function mass(m,C,p){let z=0;for(let j=0;j<=m;j++){let n=comb(m)[j],a=n<C?n:C;if(a>0n){z+=Math.exp(logBig(a)+(m-j)*Math.log(1-p)+j*Math.log(p));C-=a}if(C===0n)break}if(C)throw Error('packing');return z}
for(let m of [4,8,16,32,64,128,512])for(let k of [...new Set([1,Math.max(1,Math.round(.2*m)),Math.max(1,Math.round(.4*m)),Math.max(1,Math.round(.6*m))])]){
 let d=1n<<BigInt(k),C=(1n<<BigInt(m-k)),S=comb(m).reduce((a,c)=>a+c/d,0n);
 if(S>C||C-S>BigInt(m+1))throw Error('shell count');
 for(let p of [.1,.25]){let opt=mass(m,C,p),shell=mass(m,S,p);if(opt-shell>(m+1)*(1-p)**m+1e-11)throw Error('absolute gap');
 out.shell.push({m,k,p,optimal:opt,shell,blocksLost:String(C-S),gapUpper:Math.min(1,(m+1)*(1-p)**m)})}
}
const pop=x=>x.toString(2).split('1').length-1;
function check(m,k,mode){
 const d=2**k,D=2**m, A=d*D, N=2*m+3, sorted=Array.from({length:D},(_,i)=>i).sort((a,b)=>pop(a)-pop(b)||a-b);
 const groups=[];
 if(mode==='shell'){for(let w=0;w<=m;w++){let x=sorted.filter(z=>pop(z)===w);for(let a=0;a+d<=x.length;a+=d)groups.push(x.slice(a,a+d))}}
 else for(let i=0;i<D/d;i++)groups.push(sorted.slice(i*d,(i+1)*d));
 let perm=Array(A).fill(-1),used=new Set();
 groups.forEach((g,i)=>{for(let a=0;a<d;a++){let x=a*D+sorted[i],y=g[a];perm[x]=y;used.add(y)}});
 let rem=Array.from({length:A},(_,x)=>x).filter(x=>!used.has(x)),r=0;
 for(let x=0;x<A;x++)if(perm[x]===-1)perm[x]=rem[r++];
 if(new Set(perm).size!==A)throw Error('data permutation');
 const E=x=>pop(x%D),id=(x,n)=>x*N+n, all=A*N, lift=Array(all).fill(-1),taken=new Set(),sin=new Map(),sout=new Map();
 // On three populated middle battery levels all logical shifts are safe.
 for(let x=0;x<A;x++)for(let n=m;n<m+3;n++){let y=perm[x],b=n+E(x)-E(y),p=id(x,n),q=id(y,b);
  if(b<0||b>=N||taken.has(q))throw Error('partial lift');lift[p]=q;taken.add(q)}
 for(let z=0;z<all;z++){let e=E(Math.floor(z/N))+z%N;if(lift[z]<0){if(!sin.has(e))sin.set(e,[]);sin.get(e).push(z)}if(!taken.has(z)){if(!sout.has(e))sout.set(e,[]);sout.get(e).push(z)}}
 for(let [e,s] of sin){let t=sout.get(e)||[];if(t.length!==s.length)throw Error('sector extension');s.forEach((a,j)=>lift[a]=t[j])}
 if(new Set(lift).size!==all||lift.some((z,i)=>E(Math.floor(z/N))+z%N!==E(Math.floor(i/N))+i%N))throw Error('energy unitary');
 let maxWorkSpread=0;
 groups.forEach((g,i)=>{let b=sorted[i],w=g.map(x=>pop(b)-pop(x));maxWorkSpread=Math.max(maxWorkSpread,Math.max(...w)-Math.min(...w));
  if(mode==='shell'&&new Set(w).size!==1)throw Error('logical work label');
  for(let a=0;a<d;a++)for(let c=0;c<d;c++){let q=lift[id(a*D+b,m)],s=lift[id(c*D+b,m)];
   if(Math.floor(q/N)!==g[a]||Math.floor(s/N)!==g[c])throw Error('invalid conditioned coherence');
   if(mode==='shell'&&q%N!==s%N)throw Error('which path leaking to battery')}
 });
 out.lifts.push({m,k,mode,batteryLevels:N,unitaryPermutationSize:all,successBathLabels:groups.length,maxWorkSpread});
}
for(let m=2;m<=7;m++)for(let k=1;k<=Math.min(m,3);k++)for(let mode of ['all','shell'])check(m,k,mode);
for(let m of [4,16,64])for(let W of [m,10*m,100*m,1000*m]){
 let overlap=(W-m)/W,t=Math.sqrt(1-overlap**2);if(t>Math.sqrt(2*m/W)+1e-12)throw Error('coherent bound');
 out.coherent.push({m,W,minOverlap:overlap,maxTraceDistance:t,entanglementFidelityLower:overlap})
}
console.log(JSON.stringify(out,null,2));
if(process.argv.includes('--write'))fs.writeFileSync(new URL('./dec29n_quiet.json',import.meta.url),JSON.stringify(out,null,2)+'\n')

