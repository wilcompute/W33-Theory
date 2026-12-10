"use strict";
function verify(){
const sum=a=>a.reduce((s,x)=>s+x,0),norm=x=>{let s=Math.sqrt(30/sum(x.map(v=>v*v)));return x.map(v=>v*s)},patterns=[[4,-1,-1,-1,-1],[2,2,2,-3,-3],[1,1,0,-1,-1],[2,1,0,-1,-2]].map(norm),f=x=>x===0?0:x*x*(Math.log(x)-1.5);
function masses(y){let m=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)m.push((y[i]-y[j])**2);return m}
function V(y,M,s){return sum(masses(y).map(x=>{let z=Math.sqrt(M*M+4*x),a=(z+M)**2/4,b=x===0?0:4*x*x/(z+M)**2;return 3*f(x)+f(x+s*M*M)-2*(f(a)+f(b))}))}
function root(fn){let lo=3,hi=5;if(fn(lo)*fn(hi)>0)return null;for(let i=0;i<65;i++){let m=(lo+hi)/2;if(fn(m)*fn(lo)>0)lo=m;else hi=m}return (lo+hi)/2}
let rows=[];for(let M of [.02,.03,.05,.1,.2,.5,1]){let roots=[0,2,3].map(i=>root(s=>V(patterns[i],M,s)-V(patterns[1],M,s)));let l=roots[0],h=Math.min(...roots.slice(1).filter(x=>x!==null));rows.push({M,roots,lower:l,upper:Number.isFinite(h)?h:null,ratioLower:Math.sqrt(l),ratioUpper:Number.isFinite(h)?Math.sqrt(h):null,width:Number.isFinite(h)?h-l:null,widthOverM2:Number.isFinite(h)?(h-l)/(M*M):null,normalizedWidth:Number.isFinite(h)&&M!==1?(h-l)/(M*M*Math.abs(Math.log(M*M))):null})}
let rg=[0,1,2,3,4,8].map(N=>({messengerIndex:N,ratioSquared:N?24/N:null}));return {rows,gaugeRG:{b:3,C:12,invariantCoefficient:8,asymptoticRatio:Math.sqrt(8),gauginoGrowthForRatio2:Math.sqrt(2),gaugeMediation:rg}};
}
console.log(JSON.stringify(verify(),null,2));
