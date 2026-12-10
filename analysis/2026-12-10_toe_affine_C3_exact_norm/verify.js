"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a,frac=(n,d=1n)=>{let g=gcd(n,d);return [n/g,d/g]},add=(a,b)=>frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>frac(a[0]*b[0],a[1]*b[1]),pow=e=>e>=0?[3n**BigInt(e),1n]:[1n,3n**BigInt(-e)],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(b=>[x,...b])):[[]],orbit=a=>[...new Set(perm(a).flatMap(p=>Array.from({length:8},(_,m)=>p.map((v,i)=>(m>>i&1)?-v:v).join(","))))].map(s=>s.split(",").map(Number)),x=[5,3,1],W=orbit(x),fl=v=>Math.floor(v/12);
function counts(t,w){let y=t.map((v,i)=>12*v+w[i]),c=[0,0,0];for(let i=0;i<3;i++){c[0]+=Math.abs(fl(y[i]-6)-fl(x[i]-6));c[2]+=Math.abs(fl(y[i])-fl(x[i]));for(let j=i+1;j<3;j++)for(let s of [-1,1])c[1]+=Math.abs(fl(y[i]+s*y[j])-fl(x[i]+s*x[j]))}return c}
const tuple=d=>[d[0]+d[1]+d[2],d[1]+d[2],d[2]],rates=[4,6,6],signs=[[-1,-1,1],[1,-1,-1]],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let total=[[0n,1n],[0n,1n]],rows=[],checks=0;
for(let mask=0;mask<8;mask++){let d=Array.from({length:3},(_,i)=>mask>>i&1),t0=tuple(d),or=orbit(t0),raw=[[0n,1n],[0n,1n]],factor=[1n,1n];for(let i=0;i<3;i++)if(d[i])factor=mul(factor,frac(3n**BigInt(rates[i]),3n**BigInt(rates[i])-1n));
for(let t of or)for(let w of W){let n=counts(t,w);for(let k=0;k<2;k++)raw[k]=add(raw[k],pow(dot(n,signs[k])));
 // transfer same signed permutation from representative to incremented ordered abs values
 let p=Array.from({length:3},(_,i)=>i),used=new Set();for(let i=0;i<3;i++){let j=t0.findIndex((v,j)=>v===Math.abs(t[i])&&!used.has(j));p[i]=j;used.add(j)}
 for(let i=0;i<3;i++)if(d[i]){let dd=d.slice();dd[i]+=3;let v=tuple(dd),tt=p.map((j,l)=>Math.sign(t[l])*v[j]),nn=counts(tt,w);for(let k=0;k<2;k++){ck(dot(nn,signs[k])-dot(n,signs[k])===-3*rates[i],"geometric ray");checks++}}
}
for(let k=0;k<2;k++)total[k]=add(total[k],mul(raw[k],factor));rows.push({mask,orbit:or.length,raw:raw.map(a=>a.map(String)),factor:factor.map(String),contribution:raw.map(a=>mul(a,factor).map(String))})}
ck(total.every(a=>a[0]===112n&&a[1]===3n),"exact norm");
return {checks,rows,total:total.map(a=>a.map(String)),baseChamberProbability:"3/112"};
}
console.log(JSON.stringify(verify(),null,2));
