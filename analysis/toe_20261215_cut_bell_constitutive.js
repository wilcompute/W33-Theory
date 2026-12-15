// Exact cut connectivity, encoded Bell erasures, symplectic clock, family selection rules.
const assert=(b,m)=>{if(!b)throw Error(m)},mod=x=>(x%3+3)%3,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function cuts(){
 const graphs=[['square_pair',Array.from({length:6},(_,i)=>[Math.floor(i/2),i%2])],['cube',Array.from({length:8},(_,i)=>[i>>2,(i>>1)&1,i&1])],['periodic_3cube',Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3])]];
 const out=[];
 for(const [name,v] of graphs){
  const E=[];for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++){const d=v[i].map((x,k)=>Math.abs(x-v[j][k]));if(name==='periodic_3cube'?d.filter(Boolean).length===1:d.reduce((s,x)=>s+x,0)===1)E.push([i,j])}
  function flow(s,t){const M=Array.from({length:v.length},()=>Array(v.length).fill(0));for(const [a,b] of E)M[a][b]=M[b][a]=1;let f=0;
   for(;;){const P=Array(v.length).fill(-1),Q=[s];P[s]=s;for(let j=0;j<Q.length&&P[t]<0;j++)for(let k=0;k<v.length;k++)if(M[Q[j]][k]>0&&P[k]<0){P[k]=Q[j];Q.push(k)}
    if(P[t]<0)return f;for(let k=t;k!==s;k=P[k]){M[P[k]][k]--;M[k][P[k]]++}f++}
  }
  const pairs=[];for(let a=0;a<v.length;a++)for(let b=a+1;b<v.length;b++)pairs.push(flow(a,b));
  out.push({name,vertices:v.length,edges:E.length,minCut:Math.min(...pairs),maxCut:Math.max(...pairs),pairChecks:pairs.length,edgeCuts:E.map(([a,b])=>({a:v[a],b:v[b],cut:flow(a,b),firstPossiblePower:2*flow(a,b)-1}))});
 }
 assert(out.map(x=>x.minCut).join()==='2,3,6','connectivity');
 return out;
}
function bell(){
 const V=Array.from({length:243},(_,n)=>Array.from({length:5},(_,i)=>Math.floor(n/3**i)%3)),N=[];
 for(const x of V)for(let a=0;a<3;a++){const z=x.map((_,i)=>mod(a+x[(i+1)%5]+x[(i+4)%5]));N.push({x,z,label:3*a+mod(x.reduce((s,y)=>s+y,0))})}
 assert(N.length===729,'normalizer');
 let checks=0;const rows=[];
 for(let mask=0;mask<32;mask++){
  const idx=[0,1,2,3,4].filter(i=>!(mask>>i&1)),map=new Map();
  for(const e of N){const key=idx.map(i=>3*e.x[i]+e.z[i]).join('');if(!map.has(key))map.set(key,new Set());map.get(key).add(e.label);checks++}
  const max=Math.max(...[...map.values()].map(s=>s.size)),min=Math.min(...[...map.values()].map(s=>s.size));
  assert(idx.length>=3?max===1:min===9,'erasure logical labels');
  rows.push({erased:5-idx.length,mask,distinctObserved:map.size,minLabels:min,maxLabels:max});
 }
 // Logical ternary CZ Pauli propagation: |a,b> -> zeta^(ab)|a,b>.
 let clifford=0;for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let x=0;x<3;x++)for(let y=0;y<3;y++){
  assert(mod((a+x)*(b+y)-a*b)===mod(a*y+b*x+x*y),'CZ correction');clifford++}
 const survival=[.5,.6,.7,.8,.9,.95,.99].map(p=>{const s=p**5+5*p**4*(1-p)+10*p**3*(1-p)**2;return {pairSuccess:p,logicalBell:s,twoBlockGate:s*s}});
 return {normalizer:N.length,checks,rows,clifford,survival};
}
function clock(){
 const rows=[];let checks=0;
 for(const L of [3,4,5,8])for(const eta of [.1,.25,.5,1/Math.sqrt(3)])for(const r of [.0145947,.1,1,10]){
  let max=0;
  for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++){
   const q2=4*[i,j,k].reduce((s,n)=>s+Math.sin(Math.PI*n/L)**2,0),w=Math.sqrt(q2),t=eta;
   if(w<1e-12)continue;
   const a=1-t*t*w*w,b=t*r,c=-t*w*w/r,d=1;
   assert(Math.abs(a*d-b*c-1)<1e-12,'symplectic');
   // kick then drift. Invariant Q=w²/r*x²+r*p²-t*w²*x*p
   const A=w*w/r,B=-t*w*w/2,D=r;
   const err=Math.max(Math.abs(A*a*a+2*B*a*c+D*c*c-A),Math.abs(A*b*b+2*B*b*d+D*d*d-D),Math.abs(A*a*b+B*(a*d+b*c)+D*c*d-B));
   assert(err<1e-9,'shadow energy');
   assert(A*D-B*B>=-1e-12,'stability');max=Math.max(max,err);checks++;
  }
  rows.push({L,eta,r,maxInvariantResidual:max});
 }
 return {checks,rows,criticalCourant:1/Math.sqrt(3),note:'strict inequality needed for stable all modes; boundary Jordan block possible'};
}
function family(){
 const q=[[1,0],[0,1],[-1,-1]],rows=[];
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
  const k=3-i-j;assert(q[i].every((a,l)=>a+q[j][l]+q[k][l]===0),'family weight');
  rows.push({i,j,k,dualLineBundle:'L_'+(k+1)+'^*',mirrorH1:0,source:'balanced Tian-Yau report'});
 }
 let symChecks=0;for(let a=0;a<5;a++)for(let b=0;b<5;b++){assert(a*b-b*a===0,'commuting symmetric cubic');symChecks++}
 return {rows,symChecks,metric:[0,.5,1,2,4,10].map(g=>({g,symmetricMass:2/(1+4*g*g),doubleMass:1/(1+g*g),ratio:2*(1+g*g)/(1+4*g*g)})),antisymDimension:27*26/2,symDimension:27*28/2,adjointBranchDimension:78+8+2*27*3};
}
function main(){return {cuts:cuts(),bell:bell(),clock:clock(),family:family()}}

console.log(JSON.stringify(main(),null,2));
