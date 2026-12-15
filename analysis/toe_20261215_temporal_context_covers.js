// Temporal W33: exact context covers, Clifford mixing and channel identification.
const assert=(b,m)=>{if(!b)throw Error(m)},mod=x=>(x%3+3)%3;
const V=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3));
const norm=v=>{const k=v.find(x=>x);return v.map(x=>mod(x*k)).join('')},br=(a,b)=>mod(a[0]*b[1]-a[1]*b[0]),form=(a,b)=>mod(br(a,b)-br(a.slice(2),b.slice(2)));
const P=[...new Set(V(4).filter(v=>v.some(Boolean)).map(norm))].sort().map(s=>s.split('').map(Number));
const M=V(4).filter(([a,b,c,d])=>mod(a*d-b*c)===1),act=([a,b,c,d],[x,y])=>[mod(a*x+b*y),mod(c*x+d*y)];
const mul=(a,b)=>[...act(a,[b[0],b[2]]),...act(a,[b[1],b[3]])].map((x,i,A)=>A[[0,2,1,3][i]]);
const id=[1,0,0,1],key=a=>a.join(''),eq=(a,b)=>key(a)===key(b);
function order(a){let x=id;for(let n=1;n<=24;n++){x=mul(a,x);if(eq(x,id))return n}throw Error('order')}
function main(){
 const all=new Map();
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(form(P[i],P[j])===0){
  const l=[...new Set(V(2).filter(x=>x.some(Boolean)).map(([a,b])=>norm(P[i].map((x,k)=>mod(a*x+b*P[j][k])))))].sort();
  all.set(l.join(','),l.map(x=>P.findIndex(y=>key(y)===x)));
 }
 const lines=[...all.values()],local=P.map((p,i)=>({p,i})).filter(({p})=>!p.slice(0,2).some(Boolean)||!p.slice(2).some(Boolean)).map(x=>x.i),outLocal=local.filter(i=>P[i].slice(0,2).some(Boolean)),mixed=P.map((_,i)=>i).filter(i=>!local.includes(i));
 const ent=lines.filter(l=>l.every(i=>mixed.includes(i))),prod=lines.filter(l=>!ent.includes(l));assert(ent.length===24&&prod.length===16,'line count');
 const bit=l=>l.reduce((s,i)=>s|(1n<<BigInt(i)),0n),target=bit(mixed),eb=ent.map(bit),pb=prod.map(l=>bit(l.filter(i=>mixed.includes(i))));
 function cover(rem,allowed){
  if(!rem)return [[]];const first=mixed.find(i=>rem&(1n<<BigInt(i))),b=1n<<BigInt(first),sol=[];
  for(const i of allowed)if((eb[i]&b)&&(eb[i]&rem)===eb[i])for(const sub of cover(rem^eb[i],allowed.filter(j=>j!==i)))sol.push([i,...sub].sort((a,b)=>a-b));
  return sol;
 }
 const covers=cover(target,ent.map((_,i)=>i));assert(covers.length>0&&covers.every(x=>x.length===8),'unital cover');
 let count=0,example=null,products=0;
 function choose(j,cur,pm){
  if(j===4){products++;for(const c of cover(target^pm,ent.map((_,i)=>i))){count++;if(!example)example={prod:cur,ent:c}}return}
  for(let i=0;i<prod.length;i++)if(prod[i].includes(outLocal[j])&&!(pb[i]&pm))choose(j+1,[...cur,i],pm|pb[i]);
 }
 choose(0,[],0n);assert(count>0,'TP cover');
 const G=M.map(m=>[...new Set(V(2).filter(v=>v.some(Boolean)).map(v=>norm([...v,...act(m,v)])))].sort().map(x=>P.findIndex(y=>key(y)===x)));
 const q8=M.filter(m=>[1,2,4].includes(order(m)));assert(q8.length===8,'Q8');
 const cosets=new Map();for(const g of M){const c=q8.map(h=>M.findIndex(m=>eq(m,mul(g,h)))).sort((a,b)=>a-b);cosets.set(c.join(),c)}
 for(const c of cosets.values())assert(bit(c.flatMap(i=>G[i]))===target&&new Set(c.flatMap(i=>G[i])).size===32,'coset cover');
 const A=G.map((a,i)=>G.map((b,j)=>+(i!==j&&a.some(x=>b.includes(x)))));assert(A.every(r=>r.reduce((s,x)=>s+x,0)===8),'degree');
 // trace moments and exact polynomial of graph adjacency, independently tested in Python later.
 const matmul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0)));
 let Z=A,trace=[];for(let k=1;k<=8;k++){trace.push(Z.reduce((s,r,i)=>s+r[i],0));Z=matmul(Z,A)}
 return {points:P,lines:lines.length,local:local.length,mixed:mixed.length,ent,prod,unitalCoverCount:covers.length,unitalCovers:covers,TPcoverCount:count,productChoices:products,TPexample:example,TPexampleVectors:{ent:example.ent.map(i=>ent[i].map(j=>P[j])),prod:example.prod.map(i=>prod[i].map(j=>P[j]))},group:M,orders:M.reduce((a,m)=>(a[order(m)]=(a[order(m)]||0)+1,a),{}),cosets:[...cosets.values()],adjacency:A,trace};
}

console.log(JSON.stringify(main(),null,2));
