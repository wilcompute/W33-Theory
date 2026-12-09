function modular(){
const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,vec=Array.from({length:9},(_,i)=>[i%3,i/3|0]),q=([a,b])=>mod(2*a*a+b*b),bil=(a,b)=>mod(q(a.map((x,i)=>mod(x+b[i])))-q(a)-q(b)),subgroups=[];
for(let mask=0;mask<512;mask++){let H=vec.filter((_,i)=>mask>>i&1);if(!H.length||H[0].some(Boolean)||!H.every(a=>H.every(b=>H.some(c=>c.every((x,i)=>x===mod(a[i]+b[i]))))))continue;let iso=H.every(a=>q(a)===0),orth=vec.filter(a=>H.every(b=>!bil(a,b)));if(iso)subgroups.push({H,orth,lagrangian:H.length===orth.length});}
let L=subgroups.filter(x=>x.lagrangian);ck(L.length===2,"lagrangians");
let T=vec.map(q),checks=0;for(let {H} of L)for(let a of vec){let sums=[0,0,0];for(let b of H)sums[bil(a,b)]++;ck(H.some(b=>b.every((x,i)=>x===a[i]))?sums[0]===3:sums.every(x=>x===1),"S invariant");checks++;}
let self=[];for(let r=1;r<=6;r++){let N=3**r,iso=0,gauss=[0,0,0];for(let j=0;j<N;j++){let z=j,s=0;for(let k=0;k<r;k++){s+=2*(z%3)**2;z=z/3|0;}gauss[mod(s)]++;if(!mod(s))iso++;}self.push({copies:r,zeroTwist:iso,gauss,phase: [1,0,-1,0][r%4]+","+[0,-1,0,1][r%4]});}
return {twistExponents:T,subgroups,LagrangianCount:L.length,modularSChecks:checks,E6CentralCharge:6,A2CentralCharge:2,E8CentralCharge:8,weightOneStates:78+8+2*27*3,alternatives:"E6 plus its reverse, or extra holomorphic sectors; modular cancellation alone does not imply rank eight",E6Copies:self};
}
console.log(JSON.stringify(modular(),null,2));
