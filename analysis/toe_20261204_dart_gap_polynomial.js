const fs=require('fs');
function proof(D){
 const R=n=>Array.from({length:n},(_,i)=>i),mul=(a,b)=>{let c=R(a.length+b.length-1).map(()=>0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c},fac=(m,s)=>{let a=R(2*m+1).map(()=>0n);a[0]=a[2*m]=1n;a[m]=BigInt((m%2?1:-1)*(s===0?2:-1));return a},product=(ms,ss)=>ms.reduce((p,m,i)=>mul(p,fac(m,ss[i])),[1n]),target=product([3,3,3,3,9],[0,0,0,0,0]);
 function C(n,k){let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
 let out={cases:0,equal:0,positive:0,failed:[],minCoefficient:null};for(let p of D.partitions){let ms=p.lengths.map(l=>l/2),F=ms.length;for(let k=0;k<3**(F-1);k++){let ss=R(F-1).map(i=>Math.floor(k/3**i)%3);ss.push((3-ss.reduce((a,b)=>a+b,0)%3)%3);if(F===7&&ss.every(x=>!x))continue;
 let b=product(ms,ss),diff=target.map((x,i)=>x-b[i]);out.cases++;
 if(diff.every(x=>x===0n)){out.equal++;continue}
 let tr=R(43).map(j=>R(j+1).reduce((s,i)=>s+diff[i]*C(42-i,j-i),0n));if(tr.some(x=>x<0n))out.failed.push({ms,ss});else {out.positive++;let v=tr.filter(x=>x>0n).reduce((a,b)=>a<b?a:b);if(out.minCoefficient===null||v<BigInt(out.minCoefficient))out.minCoefficient=String(v)}
 }}
 return out
}
console.log(JSON.stringify(proof(JSON.parse(fs.readFileSync(0,'utf8'))),null,2));
