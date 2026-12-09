"use strict";
function spinor(){
 const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;for(;x;x>>=1)n+=x&1;return n},par=x=>x%2?-1:1;
 const basis=Array.from({length:32},(_,i)=>i),even=basis.filter(s=>pop(s)%2===0),ix=new Map(even.map((s,i)=>[s,i]));
 const action=(a,s)=>{let i=a%5,bit=1<<i;if(a<5?(s&bit):!(s&bit))return [0,0];return [s^bit,par(pop(s&(bit-1)))]};
 const B=(s,t)=>{if((s^t)!==31||(s&t))return 0;let p=pop(s)*(pop(s)-1)/2;for(let i=0;i<5;i++)if(s>>i&1)p+=pop(t&((1<<i)-1));return par(p)};
 const apply2=(a,b,s)=>{let [t,y]=action(b,s);if(!y)return [0,0];let [u,z]=action(a,t);return [u,y*z]};
 const X=(a,b,s)=>{let [u,x]=apply2(a,b,s),[v,y]=apply2(b,a,s);ck(!x||!y||u===v,"support");return [x?u:v,x-y]};
 const gammaPair=(a,b)=>Number(a%5===b%5&&(a<5)!==(b<5));
 let car=0,adj=0,invariant=0,cov=0;
 for(let s of basis)for(let a=0;a<10;a++)for(let b=0;b<10;b++){
  let [u,x]=apply2(a,b,s),[v,y]=apply2(b,a,s);ck(!x||!y||u===v,"car support");ck(x+y===gammaPair(a,b)&&(!(x+y)||(x?u:v)===s),"CAR");car++;
 }
 for(let s of basis)for(let t of basis)for(let a=0;a<10;a++){
  let [u,x]=action(a,s),[v,y]=action(a,t);ck(x*B(u,t)===y*B(s,v),"adjoint");adj++;
 }
 for(let a=0;a<10;a++)for(let b=a+1;b<10;b++){
  for(let s of basis)for(let t of basis){let [u,x]=X(a,b,s),[v,y]=X(a,b,t);ck(x*B(u,t)+y*B(s,v)===0,"B invariant");invariant++}
  for(let c=0;c<10;c++)for(let s of basis){
   let z=Array(32).fill(0),[u,x]=action(c,s),[v,y]=X(a,b,u);z[v]+=x*y;[u,x]=X(a,b,s);[v,y]=action(c,u);z[v]-=x*y;
   [u,x]=action(a,s);z[u]-=2*gammaPair(b,c)*x;[u,x]=action(b,s);z[u]+=2*gammaPair(a,c)*x;ck(z.every(v=>!v),"vector covariance");cov++;
  }
 }
 // q_a(s)=B(s,gamma_a s). Form exact homogeneous quadratic polynomials.
 const Q=Array.from({length:10},()=>new Map());
 const add=(m,k,v)=>{if(!v)return;let t=(m.get(k)||0)+v;if(t)m.set(k,t);else m.delete(k)};
 const key=a=>a.slice().sort((a,b)=>a-b).join(",");
 for(let a=0;a<10;a++)for(let s of even)for(let t of even){
  let [u,x]=action(a,t),z=x*B(s,u);if(!z)continue;let [v,y]=action(a,s);ck(z===y*B(t,v),"symmetric");
  add(Q[a],key([ix.get(s),ix.get(t)]),z);
 }
 let quartic=new Map(),raw=0;for(let a=0;a<5;a++)for(let [m,u] of Q[a])for(let [n,v] of Q[a+5]){add(quartic,key((m+","+n).split(",").map(Number)),u*v);raw++;}
 ck(quartic.size===0,"Fierz quartic");
 // Cubic vector q dot gamma s vanishes coefficient by coefficient.
 let cubic=Array.from({length:32},()=>new Map());let cubicTerms=0;
 for(let a=0;a<10;a++)for(let [m,u] of Q[a])for(let s of even){
  let [v,x]=action((a+5)%10,s);if(!x)continue;add(cubic[v],key([...m.split(",").map(Number),ix.get(s)]),u*x);cubicTerms++;
 }
 ck(cubic.every(m=>!m.size),"Fierz cubic");
 // SU5 hypercharge test for each q_a term: total s charges cancel the vector in N.
 const y=s=>-2*pop(s&7)+3*pop(s>>3),vy=Array.from({length:10},(_,a)=>(a<5?1:-1)*(a%5<3?-2:3));
 let chargeChecks=0;for(let a=0;a<10;a++)for(let [m,u] of Q[a]){let [i,j]=m.split(",").map(Number);ck(y(even[i])+y(even[j])+vy[a]===0,"Y cubic");chargeChecks++;}
 // N = z * sum_i v_i v_(i+5) + sum_a v_a q_a(s).
 // Construct exact differential constraints (integer coefficients) on all 729 matrix entries.
 // variable indices: z=0, v=1..10, s=11..26.
 const N=new Map();
 for(let i=0;i<5;i++)add(N,key([0,1+i,6+i]),1);
 for(let a=0;a<10;a++)for(let [m,u] of Q[a])add(N,key([a+1,...m.split(",").map(v=>11+Number(v))]),u);
 // Sparse rows for infinitesimal GL(27) stabilizer: dN/dx_i * x_j.
 const R=new Map();for(let [m,c] of N){let vars=m.split(",").map(Number);for(let i of new Set(vars)){let rem=vars.slice(),idx=rem.indexOf(i);rem.splice(idx,1);let multiplicity=vars.filter(x=>x===i).length;
  for(let j=0;j<27;j++){let k=key([...rem,j]);if(!R.has(k))R.set(k,new Map());add(R.get(k),i*27+j,c*multiplicity);}
 }}
 // Exact rational rank via fraction-free sparse elimination with gcd normalization.
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a;};
 const piv=new Map();let maxSupport=0,maxBits=0;
 for(let row of R.values()){
  let a=new Map([...row].map(([i,v])=>[i,BigInt(v)]));
  while(a.size){let p=Math.min(...a.keys()),v=a.get(p);if(!piv.has(p)){let g=0n;for(let t of a.values())g=gcd(g,t);for(let [i,t] of a)a.set(i,t/g*(v<0n?-1n:1n));piv.set(p,a);maxSupport=Math.max(maxSupport,a.size);for(let t of a.values())maxBits=Math.max(maxBits,t.toString(2).length);break;}
   let b=piv.get(p),w=b.get(p),g=gcd(v,w),mult=w/g,sub=v/g;
   for(let [i,t] of a)a.set(i,t*mult);
   for(let [i,t] of b){let z=(a.get(i)||0n)-t*sub;if(z)a.set(i,z);else a.delete(i);}
   let h=0n;for(let t of a.values())h=gcd(h,t);if(h>1n)for(let [i,t] of a)a.set(i,t/h);
  }
 }
 ck(729-piv.size===78,"cubic stabilizer dimension");
 return {CAR:car,adjoint:adj,invariant,covariance:cov,quadraticMonomialCounts:Q.map(m=>m.size),quarticRawProducts:raw,quarticSurviving:quartic.size,cubicRawProducts:cubicTerms,cubicSurviving:cubic.reduce((n,m)=>n+m.size,0),hyperchargeChecks:chargeChecks,cubicMonomials:N.size,cubicCoefficientHistogram:[...N.values()].reduce((m,v)=>(m[v]=(m[v]||0)+1,m),{}),stabilizer:{columns:729,rows:R.size,rank:piv.size,dimension:729-piv.size,maxSupport,maxBits},cubic:[...N].map(([k,c])=>({variables:k.split(",").map(Number),coefficient:c}))};
}
console.log(JSON.stringify(spinor(),null,2));
