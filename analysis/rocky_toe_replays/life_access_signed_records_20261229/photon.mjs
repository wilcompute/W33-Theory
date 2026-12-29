import assert from 'node:assert/strict';
const D=[[1,1,1],[1,-1,-1],[-1,1,-1],[1,1,-1],[2,0,0],[0,2,0],[0,0,2]];
const neg=x=>x.map(y=>-y), key=x=>x.join(), add=(x,y)=>x.map((u,i)=>u+y[i]);
const cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
const V=D.concat(D.map(neg)), lookup=new Map(V.map((x,i)=>[key(x),i]));
function census(n){
 let roots=0, m=Array(7).fill(0), B=Array.from({length:3},()=>[0,0,0]);
 function rec(points,edges,area){
   const p=points.at(-1);
   if(edges.length===n-1){
     const j=lookup.get(key(neg(p))); if(j===undefined)return;
     roots++; for(const h of [...edges,j])m[h%7]++;
     for(let x=0;x<3;x++)for(let y=0;y<3;y++)B[x][y]+=area[x]*area[y]/(8*n);
     return;
   }
   for(let j=0;j<14;j++){const q=add(p,V[j]);if(points.some(y=>key(y)===key(q)))continue;
     rec([...points,q],[...edges,j],add(area,cross(p,q)));}
 }
 rec([[0,0,0]],[],[0,0,0]);return {roots,incidence:m.map(j=>j/(2*n)),area:[0,1,2].map(i=>B[i].map(y=>Math.round(y)||0))};
}
assert.deepEqual(census(3),{roots:72,incidence:[6,6,6,6,4,4,4],area:[[8,0,0],[0,8,0],[0,0,8]]});
assert.deepEqual(census(4),{roots:504,incidence:Array(7).fill(36),area:[[128,0,0],[0,128,0],[0,0,128]]});
function evaluate(S,x){const C=S*(S+1),alpha=Math.sqrt(1+1/(4*C)),U=2*x*x/C,K3=3*x**3,K4=5*x**4;
const dUdiag=x**4/4*(187/(3*C)-47/(6*C*C)), dU4=36*K4*alpha**2/C, Ud=U+dUdiag+dU4+6*K3*alpha/C,Ua=U+dUdiag+dU4+4*K3*alpha/C;
const B=K3*alpha**3+16*K4*alpha**4,v=Math.sqrt(2*B/(1/Ud+1/Ua));
return {S,x,UdOverU:Ud/U,UaOverU:Ua/U,dUdiagOverU:dUdiag/U,dU4OverU:dU4/U,squareRatio:16*K4*alpha/K3,vOverLeading:v/Math.sqrt(U*K3), UOverK3:U/K3, v};}
console.log(census(3),census(4),evaluate(20,.1),evaluate(100,.003));

