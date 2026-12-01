// Exact finite stabilizer coset and transversal path certificate. Run with Node.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const mod=x=>((x%3)+3)%3, sum=a=>a.reduce((x,y)=>x+y,0);
 const tuples=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3));
 const dot=(a,b)=>mod(sum(a.map((x,i)=>x*b[i])));
 const words=G=>tuples(G.length).map(a=>G[0].map((_,i)=>mod(sum(a.map((x,j)=>x*G[j][i])))));
 const blank=n=>Array.from({length:9},()=>Array(n+1).fill(0));
 const weight=(a,b)=>a.reduce((s,x,i)=>s+Number(x!==0||b[i]!==0),0);
 const T=[[1,0,1,1],[0,1,1,2]], C4=words(T), D4=tuples(4).filter(x=>T.every(r=>!dot(x,r)));
 const HT=blank(3);for(const a of C4)for(const b of D4)HT[3*a[0]+b[0]][weight(a.slice(1),b.slice(1))]++;
 const G=[[0,2,0,2,2,0],[2,0,0,0,2,2],[0,0,0,1,2,2],[2,0,1,0,1,2],[2,2,2,1,0,0],[0,2,2,2,0,0]];
 const HG=blank(5);for(const a of tuples(6)){const b=G.map(r=>dot(a,r));HG[3*a[0]+b[0]][weight(a.slice(1),b.slice(1))]++}
 const g=[2,0,1,2,1,1], CG=words(Array.from({length:6},(_,i)=>[...Array(i).fill(0),...g,...Array(5-i).fill(0)]));
 const D=CG.filter(a=>mod(sum(a))===0);assert(D.length===243&&D.every(a=>D.every(b=>dot(a,b)===0)),"dual");
 const HL=blank(11);const W=Array.from({length:9},()=>new Set());
 for(const a of CG)for(const b of CG){const l=3*mod(2*sum(a))+mod(sum(b)),w=weight(a,b);HL[l][w]++;if(w===5)W[l].add(a.map((x,i)=>x||b[i]?i:-1).filter(i=>i>=0).join(","))}
 const record=(H,d)=>{const n=H[0].length-1;assert(H.every(r=>sum(r)===3**(n-1)),"size");assert(H.slice(1).every(r=>r.slice(0,d).every(x=>x===0)&&r[d]>0),"distance");assert(H.slice(1).every(r=>r.join()===H[1].join()),"isotropy");return {n,d,identity:H[0],logical_each:H[1],minimum_representatives:H[1][d],minimum_concatenated_representatives:[1,2,3].map(j=>String(BigInt(H[1][d])**BigInt(sum(Array.from({length:j},(_,i)=>d**i))))) }};
 const results={tetracode:record(HT,2),ame63:record(HG,3),golay:record(HL,5)};
 assert(W.slice(1).every(s=>s.size===66),"supports");
 const comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(t=>[x,...t]));
 const counts=new Map();for(const b of W[1])for(const s of comb(b.split(",").map(Number),4)){const k=s.join();counts.set(k,(counts.get(k)||0)+1)}
 assert(counts.size===330&&[...counts.values()].every(x=>x===1),"Witt");
 assert(W.slice(1).every(s=>[...s].every(b=>W[1].has(b))),"all logical supports");
 results.witt={blocks:66,four_subsets:counts.size,multiplicity:1,all_logical_supports_identical:true};
 const mid=sets=>sets.map(s=>{const h={};for(const v of s){const t=sum(v);h[t]=(h[t]||0)+1}const r=mod(sum(s[0]));assert(s.every(v=>mod(sum(v))===r),"finite gate");const a=sum(s.map(v=>(-1)**((sum(v)-r)/3)));return {histogram:h,midpoint_survival:[a*a,s.length*s.length],endpoint_survival:1}});
 results.transversal_paths={tetracode:mid([0,1,2].map(a=>[0,1,2].map(b=>[mod(a+b),mod(a-b)]))),golay:mid([0,1,2].map(a=>D.map(v=>v.map(x=>mod(x+a)))))};
 return results;
}
console.log(JSON.stringify(run(),null,2));
