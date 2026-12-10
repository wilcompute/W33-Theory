"use strict";
function verify(){
const ck=(b,m)=>{if(!b)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const C=[];for(let m=0;m<4096;m++){let x=0;for(let j=0;j<12;j++)if(m>>j&1)x^=0xae3<<j;C.push(x|(pop(x)%2<<23))}
const S=C.filter(c=>(c&15)===0||(c&15)===15).map(c=>c>>4),D=C.filter(c=>pop(c&15)%2===0).map(c=>c>>4);
ck(new Set(S).size===512&&new Set(D).size===2048,"dimensions");
ck(S.every(s=>D.every(d=>pop(s&d)%2===0)),"orthogonal");
const ss=new Set(S),logical=D.filter(x=>!ss.has(x)),distance=Math.min(...logical.map(pop));
ck(distance===6,"physical distance");
const blocks=C.filter(x=>pop(x)===8&&(x&15)===15).map(x=>x>>4);
const mask=x=>blocks.reduce((m,b,i)=>m|((x&b)?1<<i:0),0);
const bd=Math.min(...logical.map(x=>pop(mask(x))));ck(bd===3,"block distance");
let hist=Array.from({length:21},()=>Array(6).fill(0));for(let x of logical)hist[pop(x)][pop(mask(x))]++;
let local=blocks.map(b=>S.filter(x=>(x&~b)===0));ck(local.every(a=>a.length===2),"local stabilizer ranks");
const N=1<<20,A=new Uint8Array(N);for(let x of logical)A[x]=1;for(let i=0;i<20;i++)for(let x=0;x<N;x++)if(x&(1<<i))A[x]|=A[x^(1<<i)];
let erased=Array(21).fill(0);for(let x=0;x<N;x++)if(!A[x])erased[pop(x)]++;
let blockErasure=[];for(let m=0;m<32;m++){let x=0;for(let i=0;i<5;i++)if(m>>i&1)x|=blocks[i];ck((A[x]===0)===(pop(m)<=2),"threshold");blockErasure.push({mask:m,erasable:!A[x]})}
return {binary_code:[20,2,6],X_Z_stabilizer_rank:9,normalizer_X_Z_rank:11,minimum_logical_words:logical.filter(x=>pop(x)===6).length,blocks,block_code:{length:5,local_dimension:4,encoded_dimension:4,distance:3,singleton_saturating:true},logical_hist:hist,correctable_regions:erased,blockErasure};
}
console.log(JSON.stringify(verify(),null,2));
