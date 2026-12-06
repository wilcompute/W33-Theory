function jointML(part=0,parts=1){ const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},ops=[];
 function macro(target,changes){let W=changes.filter(([i])=>i!==target).map(([b,s])=>({type:"SUM",a:target,b,s}));ops.push(...W.map(o=>({...o,s:-o.s})).reverse(),{type:"F",a:target,s:1},{type:"P",a:target,s:1},{type:"F",a:target,s:-1},...W)}
 for(let i=0;i<4;i++)macro(4+i,[[4+i,1],[i,1],[(i+1)%4,-1]]);macro(4,[[4,1],[5,1],[6,1],[7,1]]);for(let i=4;i<8;i++)ops.push({type:"P",a:i,s:1});
 function step(x,z,o){let a=o.a,b=o.b,s=o.s;if(o.type==="SUM"){x[b]=m(x[b]+s*x[a]);z[a]=m(z[a]-s*z[b])}else if(o.type==="F"){let y=x[a];x[a]=m(-s*z[a]);z[a]=m(s*y)}else z[a]=m(z[a]+2*s*x[a])}
 let map=new Map(),n=0;for(let i=0;i<ops.length;i++){let o=ops[i],sites=o.type==="SUM"?[o.a,o.b]:[o.a];for(let f=1;f<9**sites.length;f++){let x=Array(8).fill(0),z=x.slice();sites.forEach((a,j)=>{let b=Math.floor(f/9**j)%9;x[a]=b%3;z[a]=Math.floor(b/3)});for(let j=i+1;j<ops.length;j++)step(x,z,ops[j]);let a=x.map((v,i)=>v+3*z[i]),k=a.join("");if(!map.has(k))map.set(k,{a,n:0});map.get(k).n++;n++}}
 let U=[...map.values()];ok(n===1912,"fault count");
 const H=[];for(let i=0;i<3;i++)H.push(Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)));H.push([0,1,2,0,1,2,0,1,2]);let l=[0,0,0,0,1,2,0,2,1],syn=v=>H.flatMap(h=>[m(h.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(h.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))]).join(""),log=v=>[m(l.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(l.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))];

let noisyLossScaled=0; const weights=Array.from({length:81},(_,pp)=>Array.from({length:81},(_,q)=>{let k=1,p=pp;for(let i=0;i<4;i++){k*=p%3===q%3?98:1;p=Math.floor(p/3);q=Math.floor(q/3);}return k;})); const bins=new Map(); const witnessA=Array(9).fill(0),witnessB=Array(9).fill(0);witnessA[0]=witnessA[4]=witnessB[1]=witnessB[3]=3;
ok(map.has('30000000')&&syn(witnessA)==='01010001'&&syn(witnessB)===syn(witnessA)&&log(witnessA)[1]===1&&log(witnessB)[1]===0,'irreducible phase ambiguity');
let counted=0,max=0,maxG=0,ambigu=0,phaseAmbigu=0;
const G=l=> {const x=[];for(let k=0;k<8;k++){ x.push(l%3);l=Math.floor(l/9); }return x.slice(0,4).reduce((a,b,i)=>a+3**i*m(x[4+i]-x[4+(i+3)%4]-b),0);};
const A=U.map(r=>Uint8Array.from(r.a)),N=U.map(r=>r.n),len=N.length;
for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){
const s=[],l=[]; for(let b=0;b<81;b++){let v=Array(9).fill(0);v[i]=b%9;v[j]=Math.floor(b/9); s[b]=parseInt(syn(v),3);let [x,z]=log(v);l[b]=x+3*z;}
ok(new Set(s).size===81,"known locations must be injective");
for(let a=0;a<len;a++)for(let b=0;b<len;b++){
const u=A[a],v=A[b], k0=u[0]+9*v[0],k1=u[1]+9*v[1],k2=u[2]+9*v[2],k3=u[3]+9*v[3],k4=u[4]+9*v[4],k5=u[5]+9*v[5],k6=u[6]+9*v[6],k7=u[7]+9*v[7];
if(((s[k0]*211+s[k1]*373+s[k2]*421+s[k3]*541+s[k4]*571+s[k5]*587+s[k6]*601+s[k7]*619)%parts)!==part)continue;
const label=l[k0]+9*(l[k1]+9*(l[k2]+9*(l[k3]+9*(l[k4]+9*(l[k5]+9*(l[k6]+9*l[k7])))))), w=N[a]*N[b], key=String.fromCharCode(s[k0],s[k1],s[k2],s[k3],s[k4],s[k5],s[k6],s[k7]), old=bins.get(key);counted+=w;
if(old===undefined){bins.set(key,label*134217728+w);continue}
if(typeof old==="number"){const pre=Math.floor(old/134217728);if(pre===label) bins.set(key,old+w);else bins.set(key,new Map([[pre,old%134217728],[label,w]]));}else old.set(label,(old.get(label)||0)+w);
}}
for(const x of bins.values()){ if(typeof x==="number"){const c=x%134217728;max+=c;maxG+=c;continue;} ambigu++;let a=0;const g=new Map();for(const [l,c] of x){a=Math.max(a,c);const y=G(l);g.set(y,Math.max(c,g.get(y)||0));}
const scaled=g=>g*100000000;const entries=[...x].map(([l,c])=>[G(l),c]);const mass=entries.reduce((s,p)=>s+p[1],0);let gain=0;for(let y=0;y<81;y++){let best=0;for(const [g,c] of entries)best=Math.max(best,weights[g][y]*c);gain+=best;}noisyLossScaled+=scaled(mass)-gain;
max+=a;maxG+=[...g.values()].reduce((x,y)=>x+y,0);if(g.size<x.size) phaseAmbigu++;
}
return {part,parts,counted,max,maxG,ambigu,phaseAmbigu,noisyLossScaled,syndromes:bins.size};}

const shard=+(process.argv[2]??0),shards=+(process.argv[3]??1);
if (!Number.isInteger(shard)||!Number.isInteger(shards)||shard<0||shard>=shards||shards<1||shards>16) throw Error("choose 0 <= shard < shards <= 16");
for(let i=shard;i<16;i+=shards) console.log(JSON.stringify(jointML(i,16)));

