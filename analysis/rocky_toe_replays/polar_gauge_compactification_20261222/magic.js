
const assert = (x,m='assert')=>{if(!x)throw Error(m)};
const vs=Array.from({length:9},(_,i)=>[i%3,Math.floor(i/3)]);
const rook=(a,b)=>a!==b&&(vs[a][0]===vs[b][0]||vs[a][1]===vs[b][1]);
const E=[];for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)if(rook(i,j))E.push([i,j]);
const eidx=(a,b)=>E.findIndex(([i,j])=>i===Math.min(a,b)&&j===Math.max(a,b));
const count={},good=[],all=[],turnHist={};
for(let m=0;m<(1<<18);m++){
 const deg=Array(9).fill(0),adj=Array.from({length:9},()=>[]);
 for(let i=0;i<18;i++)if(m>>i&1){const[a,b]=E[i];deg[a]++;deg[b]++;adj[a].push(b);adj[b].push(a)}
 if(!deg.every(d=>d===2))continue;
 const seen=new Set(),part=[];for(let i=0;i<9;i++)if(!seen.has(i)){const q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let a of adj[q[j]])if(!seen.has(a)){seen.add(a);q.push(a)}part.push(q.length)}
 const key=part.sort((a,b)=>a-b).join('+');count[key]=(count[key]||0)+1;
 if(key!=='9')continue;
 all.push(m);
 const t=[0,0];for(let i=0;i<9;i++){const ax=adj[i].map(j=>+(vs[i][0]!==vs[j][0]));if(ax[0]===ax[1])t[ax[0]]++}
 const sig=t.slice().sort((a,b)=>a-b).join(',');turnHist[sig]=(turnHist[sig]||0)+1;
 if(t[0]*t[1]===0)good.push(m)
}
assert(count['9']===48&&count['3+6']===18&&count['3+3+3']===2&&Object.keys(count).length===3);
assert(good.length===12&&turnHist['0,3']===12&&turnHist['1,2']===36);
const mod=x=>(x%3+3)%3;
const canonical=Array.from({length:9},(_,n)=>mod(n%3-Math.floor(n/3))+3*Math.floor(n/3));
const orbit=new Set();const aff=[];
for(let a of[1,2])for(let b of[1,2])for(let c=0;c<3;c++)for(let d=0;d<3;d++)for(let sw=0;sw<2;sw++){
 const map=i=>{let[x,y]=vs[i];if(sw)[x,y]=[y,x];return mod(a*x+c)+3*mod(b*y+d)};
 const p=canonical.map(map);const m=p.reduce((r,v,i)=>r|1<<eidx(v,p[(i+1)%9]),0);orbit.add(m);aff.push([a,b,c,d,sw,m])
}
assert(orbit.size===12&&good.every(m=>orbit.has(m)));
function nbits(x){let n=0;while(x){x&=x-1;n++}return n}
const dist={};for(let i=0;i<good.length;i++)for(let j=i+1;j<good.length;j++){let d=nbits(good[i]^good[j]);dist[d]=(dist[d]||0)+1}
assert(Math.min(...Object.keys(dist).map(Number))===6);

const ori=(m)=>{let s=[0,0];for(let i=0;i<9;i++){let adj=[];for(let e=0;e<18;e++)if(m>>e&1&&E[e].includes(i))adj.push(E[e][0]===i?E[e][1]:E[e][0]);let ax=adj.map(j=>+(vs[i][0]!==vs[j][0]));if(ax[0]===ax[1])s[ax[0]]++}return s[0]?0:1};
const distJoint={},adjGood=good.map(x=>[]);for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){
 let d=nbits(good[i]^good[j])+(ori(good[i])!==ori(good[j]));distJoint[d]=(distJoint[d]||0)+1;
 if(d===7){assert(ori(good[i])!==ori(good[j]));adjGood[i].push(j);adjGood[j].push(i)}
}
assert(adjGood.every(a=>a.length===2));
const seen=new Set(),components=[];for(let i=0;i<12;i++)if(!seen.has(i)){let s=[i];seen.add(i);for(let k=0;k<s.length;k++)for(let j of adjGood[s[k]])if(!seen.has(j)){seen.add(j);s.push(j)}components.push(s)}
assert(components.length===2&&components.every(s=>s.length===6));
const cross={};for(let i of components[0])for(let j of components[1]){let d=nbits(good[i]^good[j])+(ori(good[i])!==ori(good[j]));cross[d]=(cross[d]||0)+1}
assert(cross[8]===18&&cross[11]===18);

// rigorous fixed-point bounds for radicals at selector and probe h=Delta=1
const D=10n**15n,Z=x=>BigInt(x)*D;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b));
const sc=(a,n)=>n>=0?[a[0]*BigInt(n),a[1]*BigInt(n)]:neg(sc(a,-n));
const half=a=>[a[0]>=0?a[0]/2n:(a[0]-1n)/2n,a[1]>=0?(a[1]+1n)/2n:a[1]/2n];
const exact=n=>[Z(n),Z(n)];
function isqrt(x){if(x<2n)return x;let t=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let u=(t+x/t)>>1n;if(u>=t)return t;t=u}}
const sq=a=>[isqrt(a[0]*D),isqrt(a[1]*D)+1n];
const poly=x=>8n*x*x*x-6n*x*D*D+D*D*D;
function isolate(l,h){let a=BigInt(l)*10n**8n,b=BigInt(h)*10n**8n;assert(poly(a)*poly(b)<0n);return[a,b]}
const c=[isolate(7660444,7660445),isolate(1736481,1736482),[-D/2n,-D/2n],isolate(-9396927,-9396926)];
const radicals=c.map(x=>sq(sub(exact(9),sc(x,8))));
let E9=exact(4);for(let r of radicals)E9=sub(E9,r);
const E36=half(sub(sub(sub(exact(7),sc(sq(exact(5)),2)),sc(sq(exact(13)),4)),sq(exact(17))));
const E333=sc(sub(exact(1),sq(exact(13))),3);
const probe9=half(sub(exact(1),radicals[3]));
const probe36=half(sub(exact(1),sq(exact(17))));
const probe333=half(sub(exact(1),sq(exact(13))));
const d36=sub(add(E36,probe36),add(E9,probe9)),d333=sub(add(E333,probe333),add(E9,probe9));
const probeGap=sub(probe333,probe9);
assert(d36[0]>D*84n/1000n&&d333[0]>D/2n&&probeGap[0]>D*229n/1000n);
const nums=a=>a.map(x=>Number(x)/Number(D));
console.log(JSON.stringify({twoFactors:count,hamiltonTurns:turnHist,affineOrbit:orbit.size,affineMapsChecked:aff.length,selectorHammingDistance:dist,jointHammingDistance:distJoint,minimalMoveComponents:components.map(s=>s.length),interComponentDistance:cross,rigorousE9:nums(E9),rigorousLoop36:nums(sub(E36,E9)),rigorousCombined36Gap:nums(d36),rigorousCombined333Gap:nums(d333),rigorousProbeGap:nums(probeGap),jointGroundDegeneracy:24,conservativeGlobalGap:.084,validity:{U:45,g:.1,selectorH:1,selectorDelta:1,probeH:1,probeDelta:1}},null,2));
