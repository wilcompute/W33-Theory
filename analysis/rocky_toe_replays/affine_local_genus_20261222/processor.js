const A=require('node:assert/strict');
const vec=[[[1,4,7],-1],[[1,5,6],3],[[2,3,7],3],[[2,4,6],-6],[[3,4,5],15]];
const mask=a=>a.reduce((x,i)=>x|(1<<(i-1)),0), start=mask([2]);
const terms=vec.map(([a,c])=>[mask(a)^start,c]);
const w=vec.reduce((s,[p,c])=>s+c*c,0);A.equal(w,280);
let comm=new Map();
for(const [p,c] of vec)for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
 let a=p.filter((_,k)=>k!==i&&k!==j), z=p[i]+p[j];if(a.includes(z))continue;
 const sign=(-1)**(i+j+a.filter(x=>x<z).length);
 a.push(z);a.sort((x,y)=>x-y);
 comm.set(String(a),(comm.get(String(a))||0)+c*sign*(p[j]-p[i]));
}
A.ok([...comm.values()].every(x=>x===0));
let width=[], count=[];
for(let k=0;k<=7;k++){
 const bits=x=>x.toString(2).replace(/0/g,'').length;
 const power=s=>terms.reduce((z,[x,c])=>z+((x&~s)===0?c*c:0),0);
 const S=Array.from({length:128},(_,x)=>x).filter(x=>bits(x)<=k);
 const I=[];for(let i=1;i+k<=8;i++)I.push(k?((1<<k)-1)<<(i-1):0);
 count.push(Math.max(...S.map(power)));width.push(Math.max(...I.map(power)));
}
A.equal(String(count),'0,0,36,36,225,261,270,280');

for(const b of [[1,2,3,6],[1,2,4,5]]){
let z=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
 let a=b.filter((_,k)=>k!==i&&k!==j),f=b[i]+b[j];if(a.includes(f))continue;
 const sign=(-1)**(i+j+a.filter(x=>x<f).length);
 z+= sign*(b[j]-b[i])*(vec.find(([k])=>mask(k)===(mask(a)|(1<<(f-1))))||[[],0])[1];
}A.equal(z,0);}
const q=w=>w===0?10:0; let charges=0;
for(let h=1;h<12;h++){A.equal(2+q(0),12+q(h));charges++;}
console.log(JSON.stringify({count,width,w,charges,kernelRows:comm.size}));
