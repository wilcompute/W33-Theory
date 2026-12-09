function exceptional(){
const ck=(v,m)=>{if(!v)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},key=a=>a.join(","),sub=(a,b)=>a.map((x,i)=>x-b[i]),neg=a=>a.map(x=>-x),mod=x=>(x%3+3)%3;
const W=[[0,0,0,0,0,4]];for(let i=0;i<5;i++)for(let s of [-1,1]){let a=Array(6).fill(0);a[i]=2*s;a[5]=-2;W.push(a)}for(let s=0;s<32;s++)if(!(pop(s)%2))W.push([...Array.from({length:5},(_,i)=>s>>i&1?1:-1),1]);
const ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12;
const Rm=new Map();for(let a of W)for(let b of W){let r=sub(a,b);if(ip(r,r)===2)Rm.set(key(r),r)}const R=[...Rm.values()],pos=R.filter(a=>a.find(x=>x)>0),ps=new Set(pos.map(key)),S=pos.filter(a=>!pos.some(b=>ps.has(key(sub(a,b)))));ck(S.length===6,"simple");
const A=R.map(r=>S.map(s=>ip(r,s))),L=W.map(w=>S.map(s=>ip(w,s)));ck([...A,...L].flat().every(Number.isInteger),"integrality");
const dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),vec=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3)),central=[],hist={},byRoot=new Map();
for(let t of vec){let rt=A.map(a=>dot(a,t)),wt=L.map(a=>dot(a,t)),z=rt.filter(x=>!x).length,k=rt.join("");hist[z]=(hist[z]||0)+1;if(z===72)central.push(t);if(z===18){if(!byRoot.has(k))byRoot.set(k,{t,rt,wt,lifts:[]});byRoot.get(k).lifts.push({t,wt});}}
const all=[...byRoot.values()],minus=x=>x.map(v=>mod(-v)),idx=new Map(all.map((x,i)=>[x.rt.join(""),i])),used=new Set(),P=[];for(let i=0;i<all.length;i++)if(!used.has(i)){let j=idx.get(minus(all[i].rt).join(""));ck(j!==undefined&&i!==j,"inverse");used.add(i);used.add(j);P.push(all[i]);}
const sets=P.map(p=>new Set(p.rt.flatMap((x,i)=>x===0?[i]:[]))),adj=sets.map((s,i)=>sets.map((t,j)=>i!==j&&[...s].every(x=>!t.has(x))?1:0));ck(P.length===40&&adj.every(r=>r.reduce((s,x)=>s+x,0)===12),"W33");
let line=new Map(),composition=0;for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(adj[i][j]){let k=[i,j];for(let a=0;a<40;a++)if(adj[i][a]&&adj[j][a])k.push(a);k.sort((a,b)=>a-b);ck(k.length===4,"line");line.set(k.join(","),k);let a=P[i].rt,b=P[j].rt,plus=a.map((x,i)=>mod(x+b[i])),minus=a.map((x,i)=>mod(x-b[i]));for(let c of [plus,minus]){let z=P.findIndex(x=>x.rt.join("")===c.join("")||x.rt.join("")===c.map(v=>mod(-v)).join(""));ck(k.includes(z),"composition");composition++;}}
ck(line.size===40,"lines");
let spectra={};for(let p of all)for(let {wt} of p.lifts){let c=[0,0,0];for(let z of wt)c[z]++;spectra[c.join(",")]=(spectra[c.join(",")]||0)+1;}
const common={};for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let c=adj[i].reduce((s,x,k)=>s+x*adj[j][k],0),k=adj[i][j]+":"+c;common[k]=(common[k]||0)+1;}
 // Lift into E8 with SU3 family weights (A2 unaffected): fixed algebra 8 Cartan+18 E6+6 A2+2*3*9 mixed if counts 9 each.
 const fixedE8={};for(let p of all)for(let {wt} of p.lifts){let n=8+18+6+6*wt.filter(x=>x===0).length;fixedE8[n]=(fixedE8[n]||0)+1;}
 return {P:P.map(p=>({t:p.t,rt:p.rt})),adj,simple:S,simplyConnectedTorusElements:729,centralKernel:central,rootFixedCountHistogram:hist,adjointTrinificationElements:all.length,simplyConnectedTrinificationElements:all.reduce((s,p)=>s+p.lifts.length,0),inversePairs:P.length,lines:line.size,compositionChecks:composition,commonNeighbors:common,matterEigenMultiplicity:spectra,E8FixedDimension:fixedE8};
}

function compare(r){
 const mod=x=>(x%3+3)%3,ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12,G=r.simple.map(a=>r.simple.map(b=>ip(a,b))),bil=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b.reduce((t,y,j)=>t+G[i][j]*y,0),0)),P=r.P;
 const norms=P.reduce((m,x)=>(m[bil(x.t,x.t)]=(m[bil(x.t,x.t)]||0)+1,m),{});let cross={};for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let k=r.adj[i][j]+":"+bil(P[i].t,P[j].t);cross[k]=(cross[k]||0)+1;}
 const vec=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3)).filter(a=>a.find(x=>x)===1);
 const W=vec.map((a,i)=>vec.map((b,j)=>Number(i!==j&&mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0)));
 const q=Array.from({length:243},(_,i)=>Array.from({length:5},(_,j)=>Math.floor(i/3**j)%3)).filter(a=>a.find(x=>x)===1&&mod(a[0]*a[1]+a[2]*a[3]+a[4]*a[4])===0);
 const Q=q.map((a,i)=>q.map((b,j)=>Number(i!==j&&mod(a[0]*b[1]+a[1]*b[0]+a[2]*b[3]+a[3]*b[2]+2*a[4]*b[4])===0)));
 const hist=A=>{let h={};for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if(!A[i][j])for(let k=j+1;k<A.length;k++)if(!A[i][k]&&!A[j][k]){let n=A[i].reduce((s,x,l)=>s+x*A[j][l]*A[k][l],0);h[n]=(h[n]||0)+1;}return h;};
 const gq=A=>{let lines=new Map();for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if(A[i][j]){let line=[i,j,...A[i].flatMap((x,k)=>x&&A[j][k]?[k]:[])].sort((a,b)=>a-b);lines.set(line.join(","),line);}let fail=0;for(let l of lines.values())for(let i=0;i<A.length;i++)if(!l.includes(i)&&l.reduce((s,j)=>s+A[i][j],0)!==1)fail++;return {lines:lines.size,fail};};
 return {norms,cross,triads:{E6:hist(r.adj),symplectic:hist(W),orthogonal:hist(Q)},gq:{E6:gq(r.adj),symplectic:gq(W),orthogonal:gq(Q)},G};
}
console.log(JSON.stringify(compare(exceptional()),null,2));
