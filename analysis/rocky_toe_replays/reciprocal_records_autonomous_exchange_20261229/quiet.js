// node dec29c_quiet.js; exact integer complex entries with singlet normalizations combined.
const pa=[[[0,0],[1,0],[1,0],[0,0]],[[0,0],[0,-1],[0,1],[0,0]],[[1,0],[0,0],[0,0],[-1,0]]];
const J=[[4,5,7],[11,13,17],[19,23,29]], sing=(a,b)=>a===b?0:a===0?1:-1;
const c=Array.from({length:5},()=>[0,0]);
for(let w=0;w<16;w++){
 const [a,b,d,e]=[3,2,1,0].map(i=>(w>>i)&1);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let B=0;B<2;B++)for(let D=0;D<2;D++){
  const [r,s]=pa[i][B*2+b], [t,u]=pa[j][D*2+d], v=-J[i][j]*sing(a,B)*sing(D,e);
  c[a+b+d+e][0]+=v*(r*t-s*u);c[a+b+d+e][1]+=v*(r*u+s*t);
 }
}
const expected=[[-9,16],[-52,-80],[82,0],[52,-80],[-9,-16]];
if(JSON.stringify(c)!==JSON.stringify(expected))throw Error('quartic mismatch');
console.log(JSON.stringify(c));

