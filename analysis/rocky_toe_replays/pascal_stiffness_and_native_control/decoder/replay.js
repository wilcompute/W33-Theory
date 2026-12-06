function leading(){ const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},ops=[];
 function macro(target,changes){let W=changes.filter(([i])=>i!==target).map(([b,s])=>({type:"SUM",a:target,b,s}));ops.push(...W.map(o=>({...o,s:-o.s})).reverse(),{type:"F",a:target,s:1},{type:"P",a:target,s:1},{type:"F",a:target,s:-1},...W)}
 for(let i=0;i<4;i++)macro(4+i,[[4+i,1],[i,1],[(i+1)%4,-1]]);macro(4,[[4,1],[5,1],[6,1],[7,1]]);for(let i=4;i<8;i++)ops.push({type:"P",a:i,s:1});
 function step(x,z,o){let a=o.a,b=o.b,s=o.s;if(o.type==="SUM"){x[b]=m(x[b]+s*x[a]);z[a]=m(z[a]-s*z[b])}else if(o.type==="F"){let y=x[a];x[a]=m(-s*z[a]);z[a]=m(s*y)}else z[a]=m(z[a]+2*s*x[a])}
 let map=new Map(),n=0;for(let i=0;i<ops.length;i++){let o=ops[i],sites=o.type==="SUM"?[o.a,o.b]:[o.a];for(let f=1;f<9**sites.length;f++){let x=Array(8).fill(0),z=x.slice();sites.forEach((a,j)=>{let b=Math.floor(f/9**j)%9;x[a]=b%3;z[a]=Math.floor(b/3)});for(let j=i+1;j<ops.length;j++)step(x,z,ops[j]);let a=x.map((v,i)=>v+3*z[i]),k=a.join("");if(!map.has(k))map.set(k,{a,n:0,w:0});map.get(k).n++;map.get(k).w+=sites.length===1?10:1;n++}}
 let U=[...map.values()];ok(n===1912,"fault count");
 const H=[];for(let i=0;i<3;i++)H.push(Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)));H.push([0,1,2,0,1,2,0,1,2]);let l=[0,0,0,0,1,2,0,2,1],syn=v=>H.flatMap(h=>[m(h.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(h.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))]).join(""),log=v=>[m(l.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(l.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))];


const gauss=x=>x.slice(0,4).map((b,i)=>m(x[4+i]-x[4+(i+3)%4]-b)).join("");
let single=new Map();
for(let j=0;j<9;j++)for(const u of U){
 const s=[],x=[],p=[];for(const a of u.a){let v=Array(9).fill(0);v[j]=a;s.push(syn(v));let [b,c]=log(v);x.push(b);p.push(c);}
 const k=s.join(""), g=gauss(x), l=x.join("")+p.join("");
 const rec=single.get(k);if(rec)ok(rec.l===l&&rec.g===g,"distance");else single.set(k,{l,g,w:0});single.get(k).w+=u.w;
}
let amb=[],N=0,G=0;for(const [s,r] of single)if(s.replace(/0/g,"").length===1){N+=Math.min(40,r.w);if(r.g==="0000")G+=Math.min(40,r.w);amb.push({syndrome:s, ...r});}
console.log(JSON.stringify({classes:single.size,amb:amb.length,gateWeight:U.reduce((s,v)=>s+v.w,0),withoutGauss:N/80,withGauss:G/80,zeroGauss:amb.filter(x=>x.g==="0000").length,histogram:Object.fromEntries([...new Set(amb.map(a=>a.w))].sort((a,b)=>a-b).map(w=>[w,amb.filter(a=>a.w===w).length])),logicalNonzero:amb.filter(x=>x.l!=="0000000000000000").length},null,2))
}
leading();

