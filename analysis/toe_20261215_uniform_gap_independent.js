// Independent exact connectivity, projection bounds, Fourier and spectral-response checks.
const assert=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3;
const vec=(n,p=3)=>Array.from({length:p**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/p**j)%p));
function intervals(){
 let checks=0,rows=[];
 for(const d of [2,4,6]){
  const V=vec(d),index=v=>v.reduce((s,x,i)=>s+x*3**i,0);
  for(const a of [0,1,2])for(const b of [0,1,2]){
   // First interior index odd, final boundary odd since d even.
   const frozen=Array.from({length:d},(_,i)=>i%2?a:b),k=index(frozen);
   let seen=new Set([k]),sizes=[1];
   for(let x=0;x<V.length;x++)if(!seen.has(x)){
    const queue=[x];seen.add(x);
    for(let j=0;j<queue.length;j++){
     const s=V[queue[j]];
     for(let i=0;i<d;i++)for(const t of [1,2]){
      const w=s.slice();w[i]=mod(w[i]+t*((s[i+1]??b)-(s[i-1]??a)));
      const y=index(w);assert(y!==k,'frozen not reached');checks++;
      if(!seen.has(y)){seen.add(y);queue.push(y);}
     }
    }
    sizes.push(queue.length);
   }
   assert(sizes.length===2&&sizes[1]===3**d-1,'two sectors');
  }
  rows.push({interior:d,boundary_choices:9,ground_dimension_per_boundary:2,mobile:3**d-1});
 }
 // Exact rational comparison constant. eps=2/9+2/3^7+1/3^14+1/3^11.
 const den=3**14, num=2*3**12+2*3**7+1+3**3;
 const epsilon=num/den;
 const lower=(den-2*num)/(den*4*153**2);
 assert(epsilon<.5&&lower>5.9e-6,'uniform bound');
 return {rows,transition_checks:checks,overlap_numerator:num,overlap_denominator:den,epsilon,lower};
}
function allDirection(){
 const rows=[];
 for(const n of [2,3]){
  const d=2*n,V=vec(d).filter(v=>v.find(x=>x)===1);
  const w=(a,b)=>mod(Array.from({length:n},(_,i)=>a[2*i]*b[2*i+1]-a[2*i+1]*b[2*i]).reduce((s,x)=>s+x,0));
  const A=V.map(x=>V.map(y=>+(w(x,y)!==0)));let checks=0;
  const k=3**(d-1),mu=2*3**(d-2);
  for(let i=0;i<A.length;i++){
   assert(A[i].reduce((s,x)=>s+x,0)===k,'degree');
   for(let j=0;j<A.length;j++){
    let c=0;for(let t=0;t<A.length;t++)c+=A[i][t]*A[j][t];
    assert(c===(i===j?k:mu),'A squared');checks++;
   }
  }
  rows.push({n,points:V.length,checks,k,mu});
 }return rows;
}
function optics(){
 const out=[];
 for(const n of [45,27]){
  let r=Array(n).fill(1),layers=0,gates=0;
  while(r.length>1){let a=[];for(let j=0;j+1<r.length;j+=2){const t=Math.atan2(Math.sqrt(r[j+1]),Math.sqrt(r[j]));assert(Math.abs(-Math.sin(t)*Math.sqrt(r[j])+Math.cos(t)*Math.sqrt(r[j+1]))<1e-12,'zero');a.push(r[j]+r[j+1]);gates++;}if(r.length%2)a.push(r[r.length-1]);r=a;layers++;}
  assert(r[0]===n&&gates===n-1,'tree');out.push({n,gates,layers});
 }
 return {tree:out,padded_survival:[.001,.005,.01].map(loss=>(1-loss)**13*Math.exp(-2*loss*1.1642003280320719))};
}
function gravity(){
 const L=8,l=Array.from({length:L},(_,i)=>2-2*Math.cos(2*Math.PI*i/L));let s=0;
 for(const [x,y,z,t] of vec(4,L)){
  const m=.25,base=l[x]+l[y]+l[z]+l[t]+m*m,G=1/base,H=1/(base-l[z]+l[(z+1)%L]);s+=(l[x]-l[y])**2*(G-H)**2;
 }
 return {L,m:.25,fibre_zero_gradient:s/(16*L**4*l[1])};
}
function matter(){
 let full=0;for(const h of vec(3)){const [a,b,c]=h;const det=2*a*b*c;if(det)full++;const q=[4*(a*a+b*b+c*c),a*a-c*c,b*b-c*c];assert(q[0]>=0&&(q[0]===0)===h.every(x=>x===0),'positive D');}
 return {tests:27,full_rank:full};
}
function fourier(){
 // Bell outcome (a,b) contraction phase zeta^{-bi} zeta^{(i+a)j}; correction X^{-b}Z^{-a}.
 let checks=0;
 for(const [a,b,i,j] of vec(4)){
  const k=mod(j+b);
  assert(mod(-b*i+(i+a)*k-a*j)===mod(i*j+a*b),'Fourier byproduct');checks++;
 }
 return {phase_checks:checks,correction:'X^(-b) Z^(-a) up to phase'};
}
const result={intervals:intervals(),allDirection:allDirection(),optics:optics(),gravity:gravity(),matter:matter(),fourier:fourier()};
if(typeof process!=='undefined')console.log(JSON.stringify(result,null,2));
