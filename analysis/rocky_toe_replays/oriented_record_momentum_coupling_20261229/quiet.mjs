import fs from 'node:fs';
const out={gates:[],sine:[],variance:[],random:[]};
/* Explicit energy-conserving local decode, no floating matrices. Each basis gate is a permutation. */
for(let m=1;m<=8;m++)for(let N of [m+1,2*m+1,4*m+1]){
 for(let n=0;n<N-m;n++)for(let branch of [0,1]){
  let bits=Array(m).fill(branch),C=bits[0],b=n,E=bits.reduce((s,x)=>s+x,0)+b;
  for(let j=0;j<m;j++){if(C&&bits[j]&&b<N-1){bits[j]=0;b++}else if(C&&!bits[j]&&b>0){bits[j]=1;b--}
   if(bits.reduce((s,x)=>s+x,0)+b!==E)throw Error('energy')
  }
  if(bits.some(Boolean)||C!==branch||b!==n+m*branch)throw Error('bad decoded branch')
 }
 // local controlled pair transposition complete permutation on (C, bit, ladder).
 const vals=new Set();
 for(let c=0;c<2;c++)for(let q=0;q<2;q++)for(let n=0;n<N;n++){let Q=q,B=n;
  if(c&&q&&n<N-1){Q=0;B=n+1}else if(c&&!q&&n>0){Q=1;B=n-1}
  if(Q+B!==q+n)throw Error('bad gate energy');vals.add(c+','+Q+','+B)
 }
 if(vals.size!==4*N)throw Error('nonunitary gate');out.gates.push({m,N,exactBasisCases:2*(N-m),localPermutationSize:4*N})
}
function variance(p){let a=0,b=0;p.forEach((q,i)=>{a+=q*i;b+=q*i*i});return b-a*a}
function norm(a){let s=a.reduce((s,x)=>s+x,0);return a.map(x=>x/s)}
function metrics(p,m,coh=1){let sum=0;for(let e=m;e<p.length;e++)if(p[e]+p[e-m]>0)sum+=2*p[e]*p[e-m]/(p[e]+p[e-m])*coh**2;
 let v=variance(p),bound=v/(v+m*m/4);if(sum>bound+1e-10)throw Error('MMSE bound');
 return {qfiFraction:sum,variance:v,varianceBound:bound}
}
for(let m of [2,8,32])for(let n of [m+1,2*m+1,4*m+1,8*m+1,16*m+1,32*m+1]){
 let L=Math.floor((n-1)/m),a=Array(n).fill(0);
 for(let j=0;j<L;j++)a[j*m]=Math.sqrt(2/(L+1))*Math.sin(Math.PI*(j+1)/(L+1));
 let overlap=0;for(let e=m;e<n;e++)overlap+=a[e]*a[e-m];
 if(Math.abs(overlap-Math.cos(Math.PI/(L+1)))>1e-12)throw Error('sine optimum');
 let p=a.map(x=>x*x);
 out.sine.push({m,n,L,overlap,degenerateLocalQfiFraction:overlap**2,accessible:metrics(p,m)})
}
for(let m of [4,16,64])for(let ratio of [.25,.5,1,2,4,8]){
 const sd=m*ratio,N=2*Math.ceil(8*sd)+1,mid=(N-1)/2,p=norm(Array.from({length:N},(_,i)=>Math.exp(-(((i-mid)/sd)**2)/2)));
 out.variance.push({m,sd,N,...metrics(p,m),incoherent:metrics(p,m,0).qfiFraction})
}
let seed=13943;const rnd=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/2**32}
for(let j=0;j<100;j++){let m=1+Math.floor(rnd()*12),N=m+1+Math.floor(rnd()*100),p=norm(Array.from({length:N},()=>rnd()**3));out.random.push({m,N,...metrics(p,m,.75)})}
console.log(JSON.stringify(out,null,2));if(process.argv.includes('--write'))fs.writeFileSync(new URL('./dec29o_quiet.json',import.meta.url),JSON.stringify(out,null,2)+'\n')

