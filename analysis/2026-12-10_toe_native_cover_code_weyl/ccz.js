"use strict";
function factory(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},pc=x=>{let n=0;while(x){x&=x-1;n++}return n},par=x=>pc(x)%2;
const x=R(3).map(i=>R(8).reduce((s,v)=>s|((v>>i&1)<<v),0)),rm=[255,...x].reduce((a,b)=>a.concat(a.map(v=>v^b)),[0]);
ck(new Set(rm).size===16&&rm.every(a=>rm.every(b=>!par(a&b))),"self-dual RM");
let phases=[];for(let u=0;u<8;u++)for(let b=0;b<2;b++){let mask=b?255:0;for(let i=0;i<3;i++)if(u>>i&1)mask^=x[i];let weight=pc(mask),p=weight%8;let correction=(pc(u)+((u&1)&&(u&2)?1:0)+((u&1)&&(u&4)?1:0)+((u&2)&&(u&4)?1:0))%2;ck((p+4*correction)%8===4*Number(u===7),"CCZ phase");phases.push({u,b,weight,phaseMod8:p,corrected:4*Number(u===7)})}
let weight=R(9).map(w=>({w,accept:0,logicalIdentity:0,bySyndrome:R(8).map(()=>0)})),cases=0;
for(let e=0;e<256;e++){let w=pc(e);if(w%2)continue;let s=x.reduce((a,v,i)=>a|(par(e&v)<<i),0);weight[w].accept++;weight[w].bySyndrome[s]++;if(!s)weight[w].logicalIdentity++;ck((s===0)===rm.includes(e),"logical kernel");cases++}
ck(cases===128&&weight[2].accept===28&&weight[2].logicalIdentity===0&&weight[2].bySyndrome.slice(1).every(x=>x===4),"pair faults");
return {rmBasis:[255,...x],phases,accepted:cases,weight,leadingConditionalFailureCoefficient:28,phaseOnly:true}
}
console.log(JSON.stringify(factory(),null,2));
