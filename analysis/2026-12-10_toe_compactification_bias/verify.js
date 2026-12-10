"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)};
function choose(n,k){let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a}
function gcd(a,b){return b?gcd(b,a%b):a}
let out=[];
for(let W of [4,6,8,10,12,14,16]){
 let dp=new Map([["0,0,0",1n]]),trace=[];
 for(let k=1;k<=W;k++){
 let next=new Map();for(const [s,v] of dp){let q=s.split(",").map(Number);for(let d=0;d<3;d++)for(let a of [-1,1]){let r=q.slice();r[d]+=a;let t=r.join(",");next.set(t,(next.get(t)||0n)+v)}}dp=next;
 function count(L){let c=0n;for(const [s,v] of dp)if(s.split(",").every((x,i)=>Number(x)%L[i]===0))c+=v;return c}
 let a=count([W,W,8*W]),b=count([2*W,2*W,2*W]);ck(a-b===(k===W?4n:0n),"walk moments");trace.push({k,thin:String(a),cube:String(b),difference:String(a-b)})
 }
 // Exact distinct-edge cycle coefficient times additional cycles per vertex 2/W.
 let num=20n*68n**BigInt(W)*choose(2*W-2,W-1),den=BigInt(W)*5n**BigInt(W)*18n**BigInt(W-1),g=gcd(num,den);num/=g;den/=g;
 out.push({W,vertices:8*W**3,first_difference_order:W,additional_winding_cycles_per_vertex:2/W,energy_difference_coefficient:[String(-num),String(den)],decimal:-Number(num)/Number(den),trace});
}
return out;
}
console.log(JSON.stringify(verify(),null,2));
