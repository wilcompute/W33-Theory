"use strict";
const B=[393,1554,2324,1121,588,2210,368,3077,1176,771,2600,198];
function verify(B){
const I=n=>Array.from({length:n},(_,i)=>i),pc=x=>{let n=0;while(x){x&=x-1n;n++}return n},pop=x=>pc(BigInt(x)),cells=[];for(let i=0;i<12;i++)for(let j=0;j<12;j++)if(B[i]>>j&1)cells.push([i,j]);
let rows=I(12).map(i=>I(48).filter(k=>cells[k][0]===i)),cols=I(12).map(j=>I(48).filter(k=>cells[k][1]===j)),mask=a=>a.reduce((s,x)=>s|1n<<BigInt(x),0n),bonds=a=>a.flatMap(l=>l.flatMap((x,i)=>l.slice(i+1).map(y=>mask([x,y])))),XX=bonds(rows),ZZ=bonds(cols),cm=cols.map(mask),ker=I(4096).filter(v=>B.every(x=>!(pop(x&v)%2))),piv=new Map();
for(let v of ker){let x=cm.reduce((s,c,i)=>v>>i&1?s^c:s,0n),q=1<<piv.size;while(x){let k=x.toString(2).length-1;if(piv.has(k)){x^=piv.get(k).x;q^=piv.get(k).q}else{piv.set(k,{x,q});break}}}
if(piv.size!==6)throw Error("center");let pks=[...piv.keys()].sort((a,b)=>b-a);function canon(x){let s=0;for(let k of pks)if(x>>BigInt(k)&1n){x^=piv.get(k).x;s^=piv.get(k).q}return [x,s]}
let V=[0n],seen=new Map([[0n,0]]);function add(x){let [a]=canon(x);if(!seen.has(a)){seen.set(a,V.length);V.push(a)}}
for(let v of ker.filter(x=>pop(x)===4)){let a=[];for(let row of rows){let q=row.filter(k=>v>>cells[k][1]&1);if(q.length===2)a.push(mask(q));else if(q.length)throw Error("matching")}if(a.length!==8)throw Error("eight");for(let s=0;s<256;s++)add(a.reduce((x,y,i)=>s>>i&1?x^y:x,0n))}
let core=V.length;for(let x of XX)add(x);
let d=V.map(x=>-ZZ.length+2*ZZ.reduce((s,z)=>s+pc(x&z)%2,0)),edges=V.map(v=>{let a=[];for(let x of XX){let [y,q]=canon(v^x),j=seen.get(y);if(j!==undefined)a.push([j,q])}return a});
let n=V.length;for(let i=0;i<n;i++)for(let [j,q] of edges[i])if(!edges[j].some(([k,p])=>k===i&&p===q))throw Error("symmetry");
function ritz(g,c,lim){let a=new Float64Array(n),b=new Float64Array(n),alpha=[],beta=[],prev=0;a[0]=1;let adj=edges.map(l=>l.map(([j,q])=>[j,pop(q&c)%2?g:-g]));for(let k=0;k<lim;k++){let w=new Float64Array(n),v=0;for(let i=0;i<n;i++){let s=d[i]*a[i]-prev*b[i];for(let [j,h] of adj[i])s+=h*a[j];w[i]=s;v+=a[i]*s}alpha.push(v);let norm=0;for(let i=0;i<n;i++){w[i]-=v*a[i];norm+=w[i]*w[i]}prev=Math.sqrt(norm);if(prev<1e-12)break;beta.push(prev);b=a;a=w.map(x=>x/prev)}
let lo=-150*(1+g),hi=0;for(let it=0;it<70;it++){let x=(lo+hi)/2,t=alpha[0]-x,count=+(t<0);for(let i=1;i<alpha.length;i++){if(Math.abs(t)<1e-14)t=t<0?-1e-14:1e-14;t=alpha[i]-x-beta[i-1]**2/t;count+=+(t<0)}if(count)hi=x;else lo=x}return (lo+hi)/2}
let data=[];for(let g of [.25,.5,1]){let e=[0,1,2,63].map(c=>({c,E:ritz(g,c,60)}));data.push({g,variational:e,relative:e.map(x=>x.E-e[0].E),rigorousLower:-72*Math.sqrt(1+g*g)})}
return {core,dimension:n,edges:edges.reduce((s,x)=>s+x.length,0),data};
}
console.log(JSON.stringify(verify(B),null,2));
