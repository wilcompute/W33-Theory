// Standalone pachner loop + Euclidean flat-Regge Hessian and exact gate.

function sub(a,i){return a.filter((u,j)=>i!==j);}
const v=[[0,0,0,0],[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[7/29,5/29,6/29,3/29],[4/32,8/32,6/32,11/32]];
function combos(n,k){const out=[];function f(prefix,j){if(prefix.length===k){out.push(prefix);return;}for(let i=j;i<n;i++)f([...prefix,i],i+1);}f([],0);return out;}
function inv(A){
 let n=A.length,d=1,T=A.map((r,i)=>[...r,...A.map((_,j)=>+(i===j))]);
 for(let i=0;i<n;i++){
 let p=i;for(let j=i+1;j<n;j++)if(Math.abs(T[j][i])>Math.abs(T[p][i]))p=j;
 if(p!==i){[T[i],T[p]]=[T[p],T[i]];d=-d;}
 let z=T[i][i];if(Math.abs(z)<1e-13)throw Error('degenerate simplex');d*=z;T[i]=T[i].map(x=>x/z);
 for(let j=0;j<n;j++)if(i!==j){let a=T[j][i];T[j]=T[j].map((x,k)=>x-a*T[i][k]);}}
 return [T.map(r=>r.slice(n)),d];
}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), norm2=x=>dot(x,x);
let points=combos(7,5).map(I=>{
 const [Q,d]=inv(I.map(i=>[1,...v[i]]));
 const tests=v.map((x,i)=>i).filter(j=>!I.includes(j)).map(j=>[5,6].map(k=>+(j===k)-dot([1,...v[j]],Q.map(r=>r[I.indexOf(k)]??0))));
 return {I,tests,d,key:I.join('')};
});
const twopi=2*Math.PI;
const mod=x=>(x+twopi)%twopi;
let breaks=points.flatMap(({tests})=>tests.flatMap(([a,b])=>{let t=Math.atan2(a,-b);return [mod(t),mod(t+Math.PI)];})).sort((a,b)=>a-b).filter((x,i,L)=>i===0||x-L[i-1]>1e-10);
let chambers=[];
for(let i=0;i<breaks.length;i++){
 const th=.5*(breaks[i]+(i===breaks.length-1?breaks[0]+twopi:breaks[i+1]));
 const S=points.filter(({tests})=>tests.every(([a,b])=>a*Math.cos(th)+b*Math.sin(th)>0)).map(({key})=>key);
 const key=S.join(',');
 if(!chambers.some(x=>x.key===key))chambers.push({key,S,th});
}
const flatten=a=>[...new Set(a.flatMap(k=>k.split('').map(Number)))].sort((x,y)=>x-y);
for(let i=0;i<chambers.length;i++){
 const A=chambers[i].S,B=chambers[(i+1)%chambers.length].S,off=A.filter(k=>!B.includes(k)),on=B.filter(k=>!A.includes(k)),cup=flatten([...off,...on]);
 console.log(i,A.length,B.length,off.length,on.length,cup,off,on);
}

function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
function determinant(A){
 A=A.map(x=>x.slice());let sign=1n,d=1n,n=A.length;
 for(let j=0;j<n-1;j++){
  let k=j;while(k<n&&A[k][j]===0n)k++;
  if(k===n)return 0n;
  if(k!==j){[A[k],A[j]]=[A[j],A[k]];sign=-sign;}
  const p=A[j][j];
  for(let i=j+1;i<n;i++)for(let k=j+1;k<n;k++){
   const x=A[i][k]*p-A[i][j]*A[j][k];
   if(x%d!==0n)throw Error('Bareiss exact');
   A[i][k]=x/d;
  }
  for(let i=j+1;i<n;i++)A[i][j]=0n;
  d=p;
 }
 return sign*A[n-1][n-1];
}
const abs=x=>x<0n?-x:x;
function fraction(x,y){let g=gcd(x,y);return [x/g,y/g];}
function exactD(E,C){
 const U=E.map(v=>v.map(x=>BigInt(Math.round(x*C)))),L=U.map(r=>[1n,...r,r.reduce((a,x)=>a+x*x,0n)]);
 return fraction(abs(determinant(L)),12n*BigInt(C)**6n);
}
const edgeList=A=>[...new Set(A.flatMap(s=>combos(5,2).map(I=>I.map(i=>s[i]).sort().join(''))))];
const vertices=s=>s.split('').map(Number);
function gradients(A,edge,h,V=v){
 const sq=(i,j)=>(i===j?0:norm2(V[i].map((x,k)=>x-V[j][k])))+((i!==j&&[i,j].sort().join('')===edge)?h:0);
 const [ei,ej]=vertices(edge);
 let hinges={},facets={};
 for(const s of A){
 const I=vertices(s);
 for(let j=0;j<5;j++){let t=sub(I,j).sort().join('');facets[t]=(facets[t]??0)+1;}
 const M=I.slice(1).map(i=>I.slice(1).map(j=>(sq(i,I[0])+sq(j,I[0])-sq(i,j))/2));
 const [Q,d]=inv(M);if(d<=0)throw Error('nonpositive Gram determinant');
 const r=Q.map(row=>row.reduce((a,b)=>a+b,0));
 const X=[[r.reduce((a,b)=>a+b,0),...r.map(x=>-x)],...Q.map((u,i)=>[-r[i],...u])];
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
  let t=I.filter((_,k)=>k!==i&&k!==j).sort().join('');
  hinges[t]=(hinges[t]??0)+Math.acos(-X[i][j]/Math.sqrt(X[i][i]*X[j][j]));
 }
 }
 let bdry=Object.entries(facets).filter(([k,n])=>n===1).map(([k])=>k);
 return Object.entries(hinges).reduce((acc,[t,angles])=>{
 const I=vertices(t);if(!I.includes(ei)||!I.includes(ej))return acc;
 const k=I.find(i=>i!==ei&&i!==ej), a=sq(ei,ej),b=sq(ei,k),c=sq(ej,k);
 const dA=(b+c-a)/(4*Math.sqrt(2*a*b+2*a*c+2*b*c-a*a-b*b-c*c));
 const exterior=bdry.some(s=>I.every(i=>s.includes(i)))?Math.PI:2*Math.PI;
 return acc+(exterior-angles)*dA;
 },0);
}
const volume=(I,V=v)=>Math.abs(inv(I.map(i=>[1,...V[i]]))[1])/24;
function check42(fine,coarse,C){
 const M=edgeList(coarse),X=edgeList(fine).filter(x=>!M.includes(x));
 if(X.length!==1)throw Error('not internal edge');
 const e=X[0], [o,p]=vertices(e), P=flatten([...fine,...coarse]), Vol=P.map(i=>volume(P.filter(j=>j!==i)));
 const Vp=Vol[P.indexOf(p)],Vo=Vol[P.indexOf(o)], l2=norm2(v[p].map((x,i)=>x-v[o][i]));
 const D=exactD(P.map(i=>v[i]),C), fD=Number(D[0])/Number(D[1]);
 const absH=fD*l2*Vo**2*Vp**2/(96*Vol.reduce((a,b)=>a*b,1));
 const N=h=>Math.abs((gradients(fine,e,h)-gradients(fine,e,-h))/(2*h)*4*l2);
 if(Math.abs(N(1e-5)/absH-1)>1e-4)throw Error('Hessian formula mismatch');
 const raw=Math.sqrt(l2/(192*Math.PI))*Math.sqrt(Vo*Vp/Vol.filter((_,i)=>P[i]!==p&&P[i]!==o).reduce((a,b)=>a*b,1));
 console.log('4↔2',e,P,'D exact',D.map(String).join('/'),'analytic |H_l|',absH,'numerical',N(1e-5),'one-loop ratio fine-to-coarse',raw*Math.sqrt(2*Math.PI/absH));
}
for(let i=0;i<chambers.length;i++){
 const A=chambers[i].S,B=chambers[(i+1)%chambers.length].S,L=A.filter(k=>!B.includes(k)),R=B.filter(k=>!A.includes(k));
 if(L.length===2&&R.length===4)check42(R,L,928);
 if(L.length===4&&R.length===2)check42(L,R,928);
 if(L.length===3&&R.length===3){
  const xx=edgeList(L);
  for(const edge of xx.slice(0,4)){
   const F=(V,h)=>(gradients(V,edge,h)-gradients(V,edge,-h))/(2*h);
   console.log('3↔3',edge,'one saddle boundary Hessian minus the other, squared-length variation',...[1e-4,3e-5,1e-5].map(h=>F(L,h)-F(R,h)));
  }
 }
}
const E=[[0,0,0,1],[0,0,0,-1],[1,0,0,0],[0,1,0,0],[0,0,1,0],[-1/3,-2/3,-2/3,0]];
console.log('cospherical legal 4↔2, simplex volumes',combos(6,5).map(I=>volume(I,E)),'D exact',exactD(E,3).map(String));
const parts=[E.slice(0,2),E.slice(2)];
const Ep=i=>E.map((r,j)=>r.map(x=>j===i?x*1.01:x));
for(let i=0;i<6;i++){
 const a=exactD(Ep(i),300);if(a[0]===0n)throw Error('D did not lift on perturbation');
 console.log('radial move of omitted vertex',i,a.map(String).join('/'));
}

const q=v.map(r=>[1n,...r.map(x=>BigInt(Math.round(928*x)))]);
for (const ch of chambers) {
 const h=Array(5).fill(0n).concat([Math.cos(ch.th),Math.sin(ch.th)].map(x=>BigInt(Math.round(1e7*x))));
 const gs=combos(7,5).filter(I=>{let c=determinant(I.map(j=>q[j]));return q.every((_,j)=>I.includes(j)||determinant([...I,j].map(i=>[...q[i],h[i]]))*c>0n);}).map(I=>I.join(''));
 if(gs.join(',')!==ch.key)throw Error('exact lifting certificate');
 console.log('exact rational heights',h.slice(5).map(String).join(','),gs.join(','));
}
for(let i=0;i<chambers.length;i++){
 const A=chambers[i].S,B=chambers[(i+1)%chambers.length].S,L=A.filter(k=>!B.includes(k)),R=B.filter(k=>!A.includes(k)),P=flatten([...L,...R]);
 const sign=P.map((_,j)=>((-1n)**BigInt(j))*determinant(sub(P,j).map(x=>q[x])));
 const half=sgn=>P.map((_,j)=>j).filter(j=>sign[j]*sgn>0n).map(j=>sub(P,j).join('')).sort().join(',');
 const g= [half(1n),half(-1n)].sort().join('|'),nr=[L.sort().join(','),R.sort().join(',')].sort().join('|');
 if(g!==nr)throw Error('not a legal oriented circuit swap');
}

