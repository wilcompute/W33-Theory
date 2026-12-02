"use strict";
const calc=function calc(){
 const mod=x=>(x%3+3)%3, norm=v=>v.map(x=>mod(x*(v.find(x=>x!==0)===1?1:2))),pts=[];
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){let x=[a,b,c,d];if(x.find(x=>x!==0)===1)pts.push(x)}
 const pair=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),lookup=new Map(pts.map((p,i)=>[p.join(""),i]));
 const lineSet=new Map();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(pair(pts[i],pts[j])===0){const a=pts[i],b=pts[j];let l=[i,j,lookup.get(norm(a.map((x,k)=>mod(x+b[k]))).join("")),lookup.get(norm(a.map((x,k)=>mod(x+2*b[k]))).join(""))].sort((a,b)=>a-b);lineSet.set(l.join(","),l)}
 const lines=[...lineSet.values()];if(lines.length!==40)throw Error("lines");
 const fixedLines=p=>lines.reduce((n,l)=>n+ +(l.every(x=>l.includes(p[x]))),0);
 const A=pts.map((x,i)=>pts.map((y,j)=>+(i!==j&&pair(x,y)===0)));
 const gen=pts.map(v=>pts.map(x=>lookup.get(norm(x.map((t,j)=>mod(t+pair(x,v)*v[j]))).join(""))));
 const n=40,id=Array.from({length:n},(_,i)=>i),key=p=>String.fromCharCode(...p),seen=new Set([key(id)]),G=[id];
 // Use deterministic first 12 then add generators only when needed.
 for(let gi=0;gi<gen.length;gi++){if(seen.has(key(gen[gi])))continue;const gens=gen.slice(0,gi+1);
 for(let j=0;j<G.length;j++)for(const q of gens){const r=G[j].map(x=>q[x]),k=key(r);if(!seen.has(k)){seen.add(k);G.push(r)}}if(G.length===25920)break}
 if(G.length!==25920)throw Error("PSp4 group");
 function chars(p){let f=0,a=0;for(let i=0;i<n;i++){f+=+(p[i]===i);a+=A[i][p[i]]}let u=(16*f+4*a-40)/24;if(!Number.isInteger(u))throw Error("char");return [1,u-1,f-u]}

 const counts={};let moments=Array.from({length:5},()=>Array(5).fill(0));let hist={};
 for(const p of G){
   let q=id.slice(),u=[],k=[],l=[];
   for(let j=1;j<=4;j++){q=q.map(i=>p[i]);let [a,b,c]=chars(q);u.push(b);k.push(c);l.push(fixedLines(q)-a-b)}
   // h_n recurrence n h_n = sum_{j=1}^n p_j h_{n-j}
   function sym(c){let h=[1];for(let n=1;n<=4;n++){let a=0;for(let j=1;j<=n;j++)a+=c[j-1]*h[n-j];if(a%n)throw Error("nonintegral");h.push(a/n)}return h}
   let us=sym(u),vs=sym(u.map(x=>2*(1+x))),ks=sym(k.map((x,i)=>x+l[i]));
   for(let i=0;i<=4;i++)for(let j=0;j<=4-i;j++)moments[i][j]+=us[i]*us[j];
   for(let [name,h] of [["U24",us],["V50",vs],["K30",ks]]){counts[name]??=Array(5).fill(0);for(let n=0;n<=4;n++)counts[name][n]+=h[n]}
 }
 for(let h of Object.values(counts))for(let n=0;n<=4;n++){h[n]/=G.length;if(!Number.isInteger(h[n]))throw Error("not integer")}
 moments=moments.map(r=>r.map(v=>v/G.length));
 // Native invariant oscillator with arbitrary positive 2x2 Hessians,
 // exact normal frequencies repeated 1 and 24. Null modules do not propagate.
 let sectors=[{dim:1,sigma:4,Q:[[2,0.5],[0.5,3]]},{dim:24,sigma:Math.sqrt(6),Q:[[1.2,-.3],[-.3,2.1]]}].map(x=>({...x,frequency:x.sigma*Math.sqrt(x.Q[0][0]*x.Q[1][1]-x.Q[0][1]**2)}));
 return {group_order:G.length,symmetric_power_invariants:counts,U24_two_copy_bidegrees:moments,quadratic_sectors:sectors,scope:"Exact character symmetric powers up to degree4 and example invariant quadratic Hamiltonian. Schur lemma forces 2 frequencies with multiplicities1,24; no spatial momentum dispersion or GR."}
}
console.log(JSON.stringify(calc(),null,2));
