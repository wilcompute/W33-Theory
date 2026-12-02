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
 const inn=Array.from({length:6},()=>Array(6).fill(0));let fixed=Array(6).fill(0),hist={};
 for(const p of G){const [a,b,c]=chars(p),[a2,b2,c2]=chars(p.map(i=>p[i]));let cL=fixedLines(p)-(a+b);let v=2*(a+b),k=c+cL,v2=2*(a2+b2);const ch=[a,b,c,cL,(v*v+v2)/2,v*k];for(let i=0;i<6;i++){fixed[i]+=ch[i];for(let j=0;j<6;j++)inn[i][j]+=ch[i]*ch[j]}let h=[b,c,cL,b2,c2].join(",");hist[h]=(hist[h]||0)+1}
 const mat=inn.map(x=>x.map(y=>y/G.length)),fix=fixed.map(x=>x/G.length);
 if(JSON.stringify(fix)!==JSON.stringify([1,0,0,0,6,0]))throw Error("fixed");
 return {order:G.length,dimensions:[1,24,15,15,1275,1500],character_names:["trivial","U24","K15_points","K15_lines","sp50","radical"],fixed_dimensions:fix,character_inner_products:mat,character_tuple_histogram:hist,levi:"sp(50,R)",radical:"Hom(R^50,R^30)",full_fixed:"sp(2,R) plus sp(2,R)",scope:"Type-preserving PSp4(3) action. Real Lie algebra of skew-incidence closure; no spacetime diffeomorphism interpretation."}
};
console.log(JSON.stringify(calc(),null,2));
