// Independent exact N=3 leading coefficient using Fourier edge words.
const assert=(b,m)=>{if(!b)throw Error(m)},mod=x=>(x%3+3)%3;
function graph(kind){
 const v=kind==='cube'?Array.from({length:8},(_,i)=>[i>>2,(i>>1)&1,i&1]):Array.from({length:6},(_,i)=>[Math.floor(i/2),i%2]);
 const E=[];for(let a=0;a<v.length;a++)for(let b=a+1;b<v.length;b++)if(v[a].reduce((s,x,i)=>s+Math.abs(x-v[b][i]),0)===1)E.push([a,b]);
 const F=[];if(kind==='cube'){for(let i=0;i<3;i++)for(let h=0;h<2;h++){const [j,k]=[0,1,2].filter(x=>x!==i);F.push([[0,0],[1,0],[1,1],[0,1]].map(([a,b])=>{const z=[0,0,0];z[i]=h;z[j]=a;z[k]=b;return v.findIndex(x=>x.join()===z.join())}))}}else F.push([0,2,3,1],[2,4,5,3]);
 const P=E.map(([a,b])=>F.map(f=>{let r=0;for(let i=0;i<f.length;i++){if(f[i]===a&&f[(i+1)%f.length]===b)r++;if(f[i]===b&&f[(i+1)%f.length]===a)r--}return r}));
 const modes=P.flatMap((p,e)=>[1,2].map(s=>({e,s,m:p.map(x=>mod(s*x)),gap:p.filter(Boolean).length})));
 const rows=[];
 for(let edge=0;edge<E.length;edge++){
  let second=0,third=0;
  for(const a of modes)for(const b of modes){
   if(a.m.every((x,i)=>mod(x+b.m[i])===0)&&mod((a.e===edge?a.s:0)+(b.e===edge?b.s:0)))second+=2/a.gap;
   for(const c of modes){
    if(!a.m.every((x,i)=>mod(x+b.m[i]+c.m[i])===0))continue;
    if(!mod((a.e===edge?a.s:0)+(b.e===edge?b.s:0)+(c.e===edge?c.s:0)))continue;
    third+=4/(a.gap*c.gap);
   }
  }
  // For second-order-zero cases, E3 normalization subtraction cancels.
  assert(Number.isInteger(second)&&Number.isInteger(third),'integer certificate');
  rows.push({edge:E[edge].map(i=>v[i]),secondNumeratorOver72:second,thirdNumeratorOver1296:second===0?third:null});
 }
 return rows;
}
function main(){
 const pair=graph('pair'),cube=graph('cube');
 assert(pair.filter(x=>!x.secondNumeratorOver72).length===1,'shared');
 assert(pair.filter(x=>!x.secondNumeratorOver72)[0].thirdNumeratorOver1296===288,'shared exact');
 assert(pair.filter(x=>x.secondNumeratorOver72).every(x=>x.secondNumeratorOver72===16),'outer exact');
 assert(cube.every(x=>x.secondNumeratorOver72===0&&x.thirdNumeratorOver1296===24),'cube exact');
 let checks=0,min=1,max=0;
 for(const eta of [.1,.3,.5,1/Math.sqrt(3)])for(let i=1;i<=20;i++)for(let j=0;j<=20;j++)for(let k=0;k<=20;k++){
  const x=[i,j,k].map(n=>Math.sin(Math.PI*n/41)**2),S=x.reduce((a,b)=>a+b,0),R=x.reduce((a,b)=>a+b*(1-b),0)/(S*(1-eta*eta*S));
  assert(R<=1+1e-12,'velocity bound');checks++;min=Math.min(min,R);max=Math.max(max,R);
 }
 return {pair,cube,groupVelocityChecks:checks,minSquaredRatio:min,maxSquaredRatio:max};
}
console.log(JSON.stringify(main(),null,2));
