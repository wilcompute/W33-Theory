"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(b=>[x,...b])):[[]],x=[5,3,1],W=perm(x).flatMap(p=>Array.from({length:8},(_,m)=>p.map((v,i)=>(m>>i&1)?-v:v))),fl=(v)=>Math.floor(v/12);
function counts(y){let c=[0,0,0];for(let i=0;i<3;i++){c[0]+=Math.abs(fl(y[i]-6)-fl(x[i]-6));c[2]+=Math.abs(fl(y[i])-fl(x[i]));for(let j=i+1;j<3;j++)for(let s of [-1,1])c[1]+=Math.abs(fl(y[i]+s*y[j])-fl(x[i]+s*x[j]))}return c}
let checks=0;for(let a=-6;a<=6;a++)for(let b=-6;b<=6;b++)for(let c=-6;c<=6;c++){let t=[a,b,c],n=counts(x.map((v,i)=>v+12*t[i])),S=t.reduce((s,z)=>s+Math.abs(z),0),v=t.map(Math.abs).sort((a,b)=>b-a);ck(n[0]===S&&n[2]===S&&n[1]===4*v[0]+2*v[1],"translation count");ck(n[0]%2===((a+b+c)%2+2)%2,"parity");checks++}
let results=[];for(let R=0;R<=9;R++){let z=[0,0,0,0],overlap=0;for(let a=-R;a<=R;a++)for(let b=-R;b<=R;b++)for(let c=-R;c<=R;c++)for(let w of W){let n=counts([12*a+w[0],12*b+w[1],12*c+w[2]]),[u,m,v]=n;z[0]+=3**(-u-m+v);z[1]+=3**(u-m-v);z[2]+=3**(-u+m+v);z[3]+=3**(u+m-v);overlap+=(-1)**(u+v)*3**(-m)}results.push({R,decaying:z.slice(0,2),growing:z.slice(2),overlap})}
return {checks,finiteW:W.length,characters:8,nontrivialTranslationParity:4,squareSummableParityCharacters:2,results};
}
console.log(JSON.stringify(verify(),null,2));
