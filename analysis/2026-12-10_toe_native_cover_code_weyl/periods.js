"use strict";
function periods(){
const ck=(x,m)=>{if(!x)throw Error(m)},R=n=>Array.from({length:n},(_,i)=>i),pc=x=>{let n=0;while(x){x&=x-1;n++}return n},perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],subs=[];
for(let m=1;m<256;m+=2){let S=R(8).filter(x=>m>>x&1);if(S.every(a=>S.every(b=>S.includes(a^b)))&&S.every(a=>perm.every(p=>S.includes(p.reduce((s,i,j)=>s|((a>>i&1)<<j),0))))&&!S.some(a=>pc(a)===1))subs.push(S)}
ck(subs.length===3,"classification");
const rows=[["SC",1],["FCC",2],["BCC",4]].map(([type,factor])=>{let s=[];for(let k=1;factor*k**3<=4096;k++)s.push({scale:k,index:factor*k**3});return {type,all:s.length,inside2Z3:s.filter(x=>x.scale%2===0).length,indices:s.map(x=>x.index),coverIndices:s.filter(x=>x.scale%2===0).map(x=>x.index)}});
return {subspaces:subs,rows};
}
console.log(JSON.stringify(periods(),null,2));
