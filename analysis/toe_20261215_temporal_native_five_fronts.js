// Native restricted gauge shifts, spin-1 exchange clock, threshold bounds,
// encoded Clifford gate resource, Tian-Yau extension indices.
const assert=(b,m)=>{if(!b)throw Error(m)},mod=x=>(x%3+3)%3,vec=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const norm=v=>{let t=v.find(Boolean);return v.map(x=>mod(t*x)).join('')};
function rank(A){const piv=new Map();for(let a of A){a=a.map(mod);for(const [j,b] of [...piv].sort((x,y)=>x[0]-y[0]))if(a[j]){let t=a[j];a=a.map((x,k)=>mod(x-t*b[k]))}const j=a.findIndex(Boolean);if(j>=0)piv.set(j,a.map(x=>mod(x*a[j])))}return piv.size}
function native(){
 const P=[...new Set(vec(4).filter(v=>v.some(Boolean)).map(norm))].sort().map(s=>s.split('').map(Number)),ls=new Map();
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){const a=P[i],b=P[j];if(mod(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]))continue;
 const l=[...new Set(vec(2).filter(x=>x.some(Boolean)).map(([x,y])=>P.findIndex(p=>p.join('')===norm(a.map((z,k)=>mod(x*z+y*b[k]))))))].sort((a,b)=>a-b);ls.set(l.join(','),l)}
 const L=[...ls.values()].sort((a,b)=>{for(let i=0;i<4;i++)if(a[i]!==b[i])return a[i]-b[i];return 0});
 const E=[];for(let i=0;i<40;i++)for(let j=0;j<40;j++)if(L[j].includes(i))E.push([i,j+40]);
 const par=Array.from({length:80},(_,i)=>i),root=i=>par[i]===i?i:root(par[i]),ch=[];
 E.forEach(([a,b],i)=>{if(root(a)===root(b))ch.push(i);else par[root(a)]=root(b)});
 const picked=[ch[5],ch[30],ch[65]];assert(picked.join()==='59,93,139','native marking');
 const adj=Array.from({length:80},()=>[]);E.forEach(([a,b],i)=>{adj[a].push([b,i]);adj[b].push([a,i])});
 let all=0;const rows=[];
 function dfs(start,path,es){let a=path.at(-1);if(path.length===8){if(path[1]>a)return;let z=adj[a].find(([b])=>b===start);if(!z)return;all++;const e=[...es,z[1]];if(e.some(i=>picked.includes(i)))return;let r=Array(160).fill(0);for(let k=0;k<8;k++)r[e[k]]=path[k]<path[(k+1)%8]?1:2;rows.push(r);return}
 for(const [b,i] of adj[a])if(b>start&&!path.includes(b))dfs(start,[...path,b],[...es,i])}
 for(let a=0;a<80;a++)dfs(a,[a],[]);
 const rk=rank(rows);assert(all===1620&&rows.length===1382&&rk===78,'octagon rank');
 function flow(s,t,deleted){const R=E.filter((_,i)=>!deleted.includes(i)),M=Array.from({length:80},()=>Array(80).fill(0));for(const[a,b]of R)M[a][b]=M[b][a]=1;let f=0;for(;;){let p=Array(80).fill(-1),q=[s];p[s]=s;for(let j=0;j<q.length&&p[t]<0;j++)for(let k=0;k<80;k++)if(M[q[j]][k]&&p[k]<0){p[k]=q[j];q.push(k)}if(p[t]<0)return f;for(let k=t;k!==s;k=p[k]){M[p[k]][k]--;M[k][p[k]]++}f++}}
 const edges=E.map(([a,b],i)=>({i,endpoints:[a,b],fullCut:flow(a,b,[]),restrictedCut:picked.includes(i)?1:flow(a,b,picked)}));
 const hist={};for(const e of edges){let k=e.restrictedCut;hist[k]=(hist[k]||0)+1}assert(edges.every(e=>e.fullCut===4),'full edge cuts');
 return {vertices:80,edges:160,picked,octagons:all,localOctagons:rows.length,rank:rk,restrictedCutHistogram:hist,edgeCases:edges};
}
function clock(){
 // Spin-1 rotations R_x R_y R_z. Same SU2 element in spin-1 and spin-half.
 function velocity(k){const c=k.map(x=>Math.cos(x/2)),s=k.map(x=>Math.sin(x/2)),w=c[0]*c[1]*c[2]-s[0]*s[1]*s[2];
 const v=k.map((_,i)=>{const j=(i+1)%3,l=(i+2)%3;return (s[i]*c[j]*c[l]+c[i]*s[j]*s[l])/Math.sqrt(Math.max(1e-30,1-w*w))});return {w,theta:2*Math.acos(Math.max(-1,Math.min(1,w))),v,speed:Math.hypot(...v)}}
 const points=[[.0001,.0001,.0001],[Math.PI/2,Math.PI/2,Math.PI/2],[1.5,1.5,1.5],[Math.PI/2,0,0],[.2,.3,.4]];
 const samples=points.map(k=>({k,...velocity(k)}));assert(Math.abs(samples[1].speed-Math.sqrt(1.5))<1e-12,'fast branch');
 let max=0,where=null,checks=0;
 for(let i=1;i<30;i++)for(let j=1;j<30;j++)for(let l=1;l<30;l++){const k=[i,j,l].map(n=>(n-15)*Math.PI/15),s=velocity(k);if(s.speed>max){max=s.speed;where=k}assert(s.speed<=Math.sqrt(3)+1e-10,'stencil bound');checks++}
 return {samples,max,where,checks,spinOnePhases:'0,+theta,-theta',spinHalfPhases:'+theta/2,-theta/2',scope:'exact finite unitary but no exact Maxwell Gauss constraint or universal relativistic cone'};
}
function thresholds(){
 // Integrate E1 and E2 by Simpson on log proper time u: E1=∫e^-z e^u du.
 function E(z,n){const L=Math.max(1,Math.log(50/z)),M=4000;let t=0;for(let i=0;i<=M;i++){let u=L*i/M;let f=Math.exp(-z*Math.exp(u)+(1-n)*u);t+=(i===0||i===M?1:i%2?4:2)*f}return L*t/(3*M)}
 function invert(x){let lo=1e-12,hi=100;for(let i=0;i<70;i++){let z=(lo+hi)/2;if(E(z,1)>x)lo=z;else hi=z}return(lo+hi)/2}
 const rows=[];for(const X of [1,5,10,15,20,25,30]){
  const z=invert(X/3),lo=invert(X),upper=243*E(z,2)-234,lower=81*E(lo,2)-234;
  rows.push({gaugeLogSum:X,matterGaugeWeight:8*X,equalMassZ:z,curvatureUpper:upper,curvatureInfimum:lower});
 }
 let lo=0,hi=1;for(let i=0;i<60;i++){let z=(lo+hi)/2;if(E(z,2)>234/243)lo=z;else hi=z}
 const z=(lo+hi)/2,critical=3*E(z,1);assert(Math.abs(243*E(z,2)-234)<1e-9,'threshold');
 return {rows,criticalEqualMassZ:z,criticalGaugeLogSum:critical,criticalMatterGaugeWeight:8*critical};
}
function resource(){
 // Logical Choi state for CZ on two logical qutrits: four blocks (A,B,C,D).
 // Stabilizer generators from |+> on logical A,B, zero C,D, SUM(A,C),SUM(B,D),CZ(C,D).
 const n=20,gens=Array.from({length:n},(_,i)=>({x:Array(n).fill(0),z:Array.from({length:n},(_,j)=>+(i===j))}));
 let SUMs=0,CZs=0,Fs=0;
 function F(i,inv=false){for(const g of gens){const x=g.x[i],z=g.z[i];g.x[i]=mod(inv?z:-z);g.z[i]=mod(inv?-x:x)}Fs++}
 function SUM(i,j){for(const g of gens){g.x[j]=mod(g.x[j]+g.x[i]);g.z[i]=mod(g.z[i]-g.z[j])}SUMs++}
 function CZ(i,j){for(const g of gens){g.z[i]=mod(g.z[i]+g.x[j]);g.z[j]=mod(g.z[j]+g.x[i])}CZs++}
 F(0);F(5);SUM(0,10);SUM(5,15);CZ(10,15);
 for(let b=0;b<4;b++){let k=5*b;for(let i=1;i<5;i++)SUM(k,k+i);for(let i=0;i<5;i++)F(k+i,b<2); // conjugate encoders: F^-1 and inverse graph CZ
  for(let i=0;i<5;i++){let a=k+i,c=k+(i+1)%5;CZ(a,c);if(b<2)CZ(a,c)}
 }
 const br=(a,b)=>mod(dot(a.x,b.z)-dot(a.z,b.x));assert(gens.every(a=>gens.every(b=>br(a,b)===0))&&rank(gens.map(g=>[...g.x,...g.z]))===20,'resource stabilizer');
 // Input conjugate code: graph adjacency -A, output +A. Local code stabilizers x with sum x=0.
 const check=[];for(let b=0;b<4;b++)for(let i=1;i<5;i++){
  let x=Array(n).fill(0),z=x.slice();x[b*5]=1;x[b*5+i]=2;
  for(let j=0;j<5;j++)z[b*5+j]=mod((b<2?-1:1)*(x[b*5+(j+1)%5]+x[b*5+(j+4)%5]));
  assert(gens.every(g=>br(g,{x,z})===0),'local code stabilizer');check.push({b,i});
 }
 // Direct two-qutrit logical gate teleportation amplitude after correction.
 let corrections=0;for(const [a,b,c,d] of vec(4))for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  // Bell outcome shifts x=(a,c) and phase z=(b,d); resource CZ transforms Pauli by extra Z.
  const before=mod((i+a)*(j+c)+b*i+d*j),after=mod(i*j+(b+c)*i+(d+a)*j+a*c);assert(before===after,'teleport correction');corrections++;
 }
 return {n,rank:20,commutationChecks:400,localCodeChecks:check.length,logicalCorrections:corrections,logicalResource:{SUM:18,CZ:21,Fourier:22},actualGateOperations:{SUMs,CZs,Fs},stabilizerTableau:gens,naiveSelectedSignCount:156,log10IdealPostselection:156*Math.log10(1/16)};
}
function matter(){
 const G=[[-3,3,3],[3,-2,-1],[3,-1,-2]],H=[-1,-1,-1],L=[[-2,-3,-2,1,1,1],[1,0,1,-1,-1,-1],[1,3,1,0,0,0]],pair=(a,b)=>dot(a,G.map(r=>dot(r,b)));
 function chi(v){const a=v.slice(0,3),b=v.slice(3),ah=pair(a,H),bh=pair(b,H),a2=pair(a,a),b2=pair(b,b);let num=a2*bh+ah*b2+2*(ah+bh);assert(num%6===0,'index integrality');return {a2,b2,ah,bh,chi:num/6}}
 assert(L.every(v=>chi(v).chi===-1),'balanced indices');
 const differences=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){let d=L[j].map((x,k)=>x-L[i][k]),q=chi(d);differences.push({from:i+1,to:j+1,divisor:d,...q,guaranteedExt1:Math.max(0,-q.chi)})}
 return {L,G,H,indices:L.map(chi),differences,scope:'uses existing zero-slope bundle; h0=h3=0 for nontrivial differences, index = h2-h1, lower bound not full cohomology'};
}
function main(){return {native:native(),clock:clock(),thresholds:thresholds(),resource:resource(),matter:matter()}}

console.log(JSON.stringify(main(),null,2));
