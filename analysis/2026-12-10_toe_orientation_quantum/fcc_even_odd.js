'use strict';
function fcc(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},out=[];
for(let m of [3,4,5,6,7,8,9,10,12,16,24,32]){
let modes=[];for(let h of m%2?[0]:[0,.5])for(let a of R(m))for(let b of R(m))for(let c of R(m)){if(!(m%2)&&a>=m/2)continue;let [x,y,z]=[a,b,c].map(t=>Math.cos(2*Math.PI*(t+h)/m));modes.push(4*(x*y+x*z+y*z))}
ck(modes.length===m**3,"character count");let min=Math.min(...modes),mult=modes.filter(x=>Math.abs(x-min)<1e-9).length,expected=m%2?4*(Math.cos(Math.PI/m)**2-2*Math.cos(Math.PI/m)):-4;
ck(Math.abs(min-expected)<1e-9&&mult===(m%2?12:3*m-3),"ground");let next=Math.min(...modes.filter(x=>x>min+1e-9)),beta=[.1,1,10,100].map(t=>{let z=modes.reduce((s,x)=>s+Math.exp(-t*(x-min)),0);return {betaJ:t,normalizedFreeEnergy:min-Math.log(z/modes.length)/t,groundProbability:mult/z}});
out.push({m,sites:m**3,least:min,degeneracy:mult,firstGap:next-min,theta:1-12/min,frustrationEnergy:min+4,beta})}
return out}
console.log(JSON.stringify(fcc(),null,2));
