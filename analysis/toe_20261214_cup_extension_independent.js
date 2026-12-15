// Independent exact cup-product, schedule, extension and gap controls.
const mod=x=>(x%3+3)%3,assert=(x,m)=>{if(!x)throw Error(m)};
const vec=(n,p=3)=>Array.from({length:p**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/p**(n-1-j))%p));
function perm(a){return a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(r=>[x,...r])):[[]]}
const ps=perm([0,1,2,3]),sgn=p=>(-1)**p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function cup(L){
 const v=vec(4,L),id=x=>x.reduce((s,y)=>s*L+y,0);
 const cells=[],used=new Map(),colors=[];
 for(const x of v)for(const p of ps){
  let a=x.slice(),path=[id(a)];
  for(const j of p){a=a.slice();a[j]=(a[j]+1)%L;path.push(id(a));}
  const order=Array.from({length:5},(_,i)=>i).sort((i,j)=>path[i]-path[j]),w=order.map(i=>path[i]);
  const edges=w.slice(1).map((y,i)=>{
   const raw=v[y].map((t,j)=>t-v[w[i]][j]);
   // Solve each coordinate lift by requiring signed step in {-1,0,1}.
   return raw.map(t=>t===1-L?1:t===L-1?-1:0);
  });
  const ids=w.slice(1).map((y,i)=>i+':'+w[i]+':'+y);
  const unavailable=new Set(ids.flatMap(k=>[...(used.get(k)||[])]));
  let c=0;while(unavailable.has(c))c++;
  ids.forEach(k=>{if(!used.has(k))used.set(k,new Set());used.get(k).add(c);});
  colors.push(c);cells.push({w,edges,sign:sgn(p)*sgn(order)});
 }
 let seed=257;const rand=()=>{seed=(1664525*seed+1013904223)>>>0;return seed%3};
 function evalcup(H,P){
  let s=0;for(const c of cells){let z=c.sign;for(let i=0;i<4;i++)z*=mod(dot(c.edges[i],H[i])+P[i][c.w[i+1]]-P[i][c.w[i]]);s+=z;}return mod(s);
 }
 function det(H){return mod(ps.reduce((s,p)=>s+sgn(p)*p.reduce((z,j,i)=>z*H[i][j],1),0))}
 for(let i=0;i<40;i++){const H=Array.from({length:4},()=>Array.from({length:4},rand)),P=Array.from({length:4},()=>Array.from({length:v.length},rand));assert(evalcup(H,P)===det(H),'random cup');}
 const P=Array.from({length:4},()=>Array.from({length:v.length},rand));
 for(const [a,b,x1,x2,y1,y2] of vec(6)){const H=[[a,0,0,0],[0,b,0,0],[0,0,x1,x2],[0,0,-y2,y1]];assert(evalcup(H,P)===mod(a*b*(x1*y1+x2*y2)),'quartic');}
 return {L,cells:cells.length,random_checks:40,quartic_checks:729,greedy_gate_layers:1+Math.max(...colors),max_gates_per_physical_edge:Math.max(...[...used.values()].map(s=>s.size))};
}
function extensions(){
 const F=[[-1,0,0,2],[0,-1,2,-1],[1,1,-2,-1]];
 function amb(k){let n=1,q=0;for(const d of k){if(d===-1)return [0,0,0,0,0];if(d>=0)n*=d+1;else{n*=-d-1;q++}}return Array.from({length:5},(_,i)=>i===q?n:0)}
 const ext=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){const k=F[i].map((x,l)=>x-F[j][l]),a=amb(k),b=amb(k.map(x=>x-2));assert(a.every((x,l)=>!x||!b[l]),'Koszul maps');ext.push({from:j+1,to:i+1,h:a.slice(0,4).map((x,l)=>(x+b[l+1])/2)})}
 // Charge selection for dual matter, positive powers of the two chosen extension coordinates.
 const q=[[1,0],[0,1],[-1,-1]],A=[2,1],B=[-1,-2],allowed=[];
 for(let n1=0;n1<=3;n1++){let n2=3-n1;for(let a=0;a<5;a++)for(let b=0;b<5;b++)if([0,1].every(i=>a*A[i]+b*B[i]===n1*q[0][i]+n2*q[1][i]))allowed.push({L1_dual:n1,L2_dual:n2,moduli_powers:[a,b]})}
 assert(allowed.length===2,'texture');
 return {ext,allowed,texture:'x^2 (a x+b y+c z)'};
}
function gap(){
 const out=[];for(const n of [2,3,4,5,8,16,32,64]){const d=2*n;
 // characteristic polynomial recurrence on birth-death symmetric tridiagonal
 const value=8/3-4/Math.sqrt(3)*Math.cos(Math.PI/d);
 // Validate via exact eigenvector recurrence in nonsymmetric Markov basis after scaling.
 let x=1,y=(2/3-value)/Math.sqrt(4/3);
 for(let j=1;j<d-1;j++){const z=((8/3-value)*y-Math.sqrt(4/3)*x)/Math.sqrt(4/3);x=y;y=z}
 assert(Math.abs((2-value)*y-Math.sqrt(4/3)*x)<1e-10,'endpoint eigenvalue');
 out.push({rank:n,bound:value/(4*n)});
 }
 return out;
}
const result={cup:[cup(3),cup(4)],extensions:extensions(),gap:gap()};
if(typeof process!=='undefined')console.log(JSON.stringify(result,null,2));
