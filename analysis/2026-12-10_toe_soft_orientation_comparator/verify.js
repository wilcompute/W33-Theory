"use strict";
function verify(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),norm=x=>{let a=sum(x)/x.length,y=x.map(v=>v-a),s=Math.sqrt(30/sum(y.map(v=>v*v)));return y.map(v=>v*s)},f=x=>x===0?0:x*x*(Math.log(x)-1.5);
function potential(y,M,mu=0){let s=0;for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let x=(y[i]-y[j])**2,z=Math.sqrt(M*M+4*x),a=((z+M)/2)**2,b=x===0?0:((z-M)/2)**2;s+=3*f(x)+f(x+mu*mu)-2*(f(a)+f(b))}return s}
const sm=[2,2,2,-3,-3],patterns=[[4,-1,-1,-1,-1],sm,[1,1,0,-1,-1],[2,1,0,-1,-2]].map(norm);
let rows=[];for(let M of [.001,.01,.05,.1,.25,.5,1]){let a=patterns.map(y=>potential(y,M)/(M*M)),h=[];for(let dir of [[1,-1,0,0,0],[0,0,0,1,-1]]){let eps=Math.max(.0001,M*.01),u=norm(sm.map((x,i)=>x+eps*dir[i])),v=norm(sm.map((x,i)=>x-eps*dir[i]));h.push((potential(u,M)+potential(v,M)-2*potential(sm,M))/(eps*eps*M*M))}rows.push({M,relativeToSM:a.map(x=>x-a[1]),SMCurvatures:h})}
let seed=123765,rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32},comp=[];
for(let ratio of [0,1,1.5,1.9,2,2.01,2.1,2.5,3,4]){let M=.1,mu=ratio*M,e=patterns.map(y=>potential(y,M,mu)),best={energy:Math.min(...e),y:patterns[e.indexOf(Math.min(...e))]};
for(let k=0;k<12000;k++){let y=norm(I(5).map(()=>2*rand()-1)),v=potential(y,M,mu);if(v<best.energy)best={energy:v,y:y.sort((a,b)=>a-b)}}
let h=[];for(let d of [[1,-1,0,0,0],[0,0,0,1,-1]]){let z=.0005,u=norm(sm.map((x,i)=>x+z*d[i])),v=norm(sm.map((x,i)=>x-z*d[i]));h.push((potential(u,M,mu)+potential(v,M,mu)-2*e[1])/(z*z*M*M))}comp.push({ratio,relativeToSM:e.map(x=>(x-e[1])/M**2),SMCurvatures:h,bestRelative:(best.energy-e[1])/M**2,best:best.y})}
let leading=patterns.map(y=>{let z=0;for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let x=(y[i]-y[j])**2;if(x)z+=x*Math.log(x)}return -8*z});return {patterns,leadingRelative:leading.map(x=>x-leading[1]),rows,comp};
}
console.log(JSON.stringify(verify(),null,2));
