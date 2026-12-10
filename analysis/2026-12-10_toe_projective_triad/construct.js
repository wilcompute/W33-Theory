"use strict";
function construct(p,m){
const mod=x=>(x%p+p)%p,norm=a=>a.find(x=>x)>p/2?a.map(x=>mod(-x)):a,mul=(a,b)=>norm([mod(a[0]*b[0]+a[1]*b[2]),mod(a[0]*b[1]+a[1]*b[3]),mod(a[2]*b[0]+a[3]*b[2]),mod(a[2]*b[1]+a[3]*b[3])]),one=[1,0,0,1],key=a=>a.join(),ord=(a,b)=>{let x=mul(a,b),y=one;for(let i=1;i<=p+1;i++){y=mul(y,x);if(key(y)===key(one))return i}return 0},iv=[];
for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let c=0;c<p;c++)if(mod(-a*a-b*c)===1){let x=[a,b,c,mod(-a)];if(key(x)===key(norm(x)))iv.push(x)}
let O=iv.map(a=>iv.map(b=>ord(a,b))),j=0;
function closure(A){let G=[one],S=new Set([key(one)]);for(let a of G)for(let b of A){let c=mul(a,b),s=key(c);if(!S.has(s)){S.add(s);G.push(c)}}return {G,S}}
let R,stats=[0,0,0,0];
outer:for(let k=0;k<iv.length;k++)if(O[j][k]===m[1])for(let i=0;i<iv.length;i++)if(O[i][j]===m[0]&&O[i][k]===2){stats[0]++;let a=closure([iv[i],iv[j],iv[k]]);if(a.G.length!==60)continue;stats[1]++;for(let l=0;l<iv.length;l++)if(O[l][k]===m[2]&&O[l][j]===2&&O[l][i]===2){stats[2]++;let b=closure([iv[j],iv[k],iv[l]]);if(b.G.length!==60||a.G.filter(x=>b.S.has(key(x))).length!==2*m[1])continue;stats[3]++;let c=closure([iv[i],iv[j],iv[k],iv[l]]);if(c.G.length===p*(p*p-1)/2){R=[iv[i],iv[j],iv[k],iv[l]];break outer}}}
if(!R)throw Error(JSON.stringify({p,stats,iv:iv.length}));let G=closure(R).G,ix=new Map(G.map((x,i)=>[key(x),i])),r=R.map(a=>G.map(g=>ix.get(key(mul(g,a)))));return {p,m,R,r};
}
module.exports=construct;
