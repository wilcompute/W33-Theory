import fs from 'node:fs';
const out={finite:[],energy:[],reference:[]};
const H=p=>-p*Math.log(p)-(1-p)*Math.log(1-p);
function comb(m){let c=[1n];for(let j=1;j<=m;j++)c.push(c[j-1]*BigInt(m-j+1)/BigInt(j));return c}
function logBig(a){if(a===0n)return -Infinity;let s=a.toString(),h=Number(s.slice(0,15));return Math.log(h)+(s.length-Math.min(15,s.length))*Math.log(10)}
function prob(m,k,p){
 let rest=1n<<BigInt(m-k),v=0,last=-1;
 for(let j=0;j<=m;j++){let c=comb(m)[j],take=c<rest?c:rest;
  if(take>0n){v+=Math.exp(logBig(take)+(m-j)*Math.log(1-p)+j*Math.log(p));last=j;rest-=take}
  if(!rest)break
 }
 if(rest)throw Error('packing');
 return {m,k,p,capacity:1-H(p)/Math.log(2),success:v,last}
}
for(let p of [.1,.25])for(let m of [20,64,128,256,512])for(let frac of (p===.1?[.4,.5,.6,.7]:[.1,.2,.3]))out.finite.push(prob(m,Math.round(frac*m),p));
// Rearrangement optimum work at maximum success: sort top D input masses into A=0
// by ascending bath energies, remainder into A!=0 likewise.
function work(m,k,p){
 let d=1n<<BigInt(k),D=1n<<BigInt(m),c=comb(m);
 let input=c.map((x,j)=>({count:x*d,logp:(m-j)*Math.log(1-p)+j*Math.log(p)-k*Math.log(2)}));
 let i=0,left=input[0].count,energy=0,success=0,total=0;
 for(let f=0;f<2;f++)for(let j=0;j<=m;j++){
  let count=c[j]*(f===0?1n:d-1n);
  while(count>0n){let a=count<left?count:left,q=Math.exp(logBig(a)+input[i].logp);energy+=j*q;total+=q;if(!f)success+=q;
   count-=a;left-=a;if(left===0n){i++;if(i<input.length)left=input[i].count}
  }
 }
 if(Math.abs(total-1)>1e-11||Math.abs(success-prob(m,k,p).success)>1e-11)throw Error('work matching');
 let eps=Math.max(0,1-success),betaGap=Math.log((1-p)/p),betaW=betaGap*(energy-m*p),marginalBound=k*Math.log(2)-(eps>0&&eps<1?H(eps):0)-eps*Math.log(Number(d)-1);
 if(betaW+1e-10<marginalBound)throw Error('work lower bound');
 return {m,k,p,success,betaW,bound:marginalBound,meanBathExcitations:energy}
}
for(let p of [.1,.25])for(let [m,k] of [[4,1],[8,1],[8,3],[16,3],[32,4],[64,8]])out.energy.push(work(m,k,p));
// Exact reversible permutation and conditional reference-transfer matrix for small registers.
function small(m,k){
 let d=2**k,D=2**m,K=D/d,pop=n=>n.toString(2).split('1').length-1,sorted=Array.from({length:D},(_,i)=>i).sort((a,b)=>pop(a)-pop(b)||a-b);
 let map=new Map(),seen=new Set();
 // lex packed output; this is a reference witness, not necessarily energy optimum.
 for(let i=0;i<D;i++)for(let a=0;a<d;a++){
   let q=i*d+a,A=Math.floor(q/D),B=q%D;map.set(a+','+sorted[i],[A,B]);seen.add(A+','+B)
 }
 if(seen.size!==D*d)throw Error('not bijective');
 let good=0n,total=0n;
 // bath p=1/4: probabilities weights 3^(m-wt) /4^m. For maxim. entangled A,R, preserve ALL reference coherences.
 let blocks=new Set();
 for(let j=0;j<D;j++){
  let b=sorted[j],w=3n**BigInt(m-pop(b));total+=w;
  for(let a=0;a<d;a++)for(let c=0;c<d;c++){
    let [A,B]=map.get(a+','+b),[C,E]=map.get(c+','+b);
    if(j<K&&(A!==0||C!==0||B!==j*d+a||E!==j*d+c))throw Error('coherence lost');
    if(j>=K&&(A===0||C===0))throw Error('bad failure')
  }
  if(j<K){good+=w;for(let a=0;a<d;a++)blocks.add(j*d+a)}
 }
 if(total!==4n**BigInt(m)||blocks.size!==D||Math.abs(Number(good)/Number(total)-prob(m,k,.25).success)>1e-12)throw Error('exact probability');
 out.reference.push({m,k,permutationSize:D*d,exactSuccessFraction:[String(good),String(total)],referenceCoherences:true});
}
for(let m=1;m<=7;m++)for(let k=1;k<=m;k++)small(m,k);
console.log(JSON.stringify(out,null,2));
if(process.argv.includes('--write'))fs.writeFileSync(new URL('./dec29m_quiet.json',import.meta.url),JSON.stringify(out,null,2)+'\n')

