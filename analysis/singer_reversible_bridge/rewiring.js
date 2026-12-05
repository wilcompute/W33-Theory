function run(){
const mod=x=>(x%3+3)%3,ok=(v,s)=>{if(!v)throw Error(s)},c=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),e=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0),sc=(x,a)=>e(c(x).map(v=>v*a)),su=(x,y)=>e(c(x).map((v,i)=>v+c(y)[i])),ca=x=>sc(x,c(x).find(Boolean)),dot=(x,y)=>mod(c(x).reduce((s,v,i)=>s+v*c(y)[i],0));
let P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))].sort((a,b)=>a-b),lm=new Map();
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],u=[a,b,ca(su(a,b)),ca(su(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
let L=[...lm.values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]||a[3]-b[3]),N=L.length,all=Array.from({length:N},(_,i)=>i),mask=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n),wt=v=>{let k=0;while(v){v&=v-1n;k++}return k},inn=(a,b)=>wt(a&b)%2;
let A=P.map(p=>mask(L.map(u=>+u.includes(p)))),G=P.map(p=>mask(L.map(u=>+u.every(x=>dot(p,x)===0))));
function basis(rows){let B=new Map();for(let v of rows){while(v){let i=v.toString(2).length-1;if(B.has(i))v^=B.get(i);else{B.set(i,v);break}}}return B}
const rk=a=>basis(a).size,red=(v,B)=>{while(v){let i=v.toString(2).length-1;if(!B.has(i))return v;v^=B.get(i)}return 0n},pair=(a,b)=>rk(a.map(v=>mask(b.map(w=>inn(v,w)))));
const step=x=>{let t=Math.floor(x/27),y=x%27;return e([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])},perm=L.map(u=>{let s=u.map(x=>ca(step(x))).sort((a,b)=>a-b).join(",");return L.findIndex(v=>v.join(",")===s)});
let rem=new Set(all),O=[];while(rem.size){let j=rem.values().next().value,orb=[];while(rem.has(j)){rem.delete(j);orb.push(j);j=perm[j]}O.push(orb)}O.sort((a,b)=>b.length-a.length);
const contact=(i,j)=>i!==j&&L[i].some(x=>L[j].includes(x)),pm=(v,p)=>mask(p.map(i=>Number(v>>BigInt(i)&1n))),BA=basis(A),BG=basis(G);
let hist={},records=[],roundtrip={};
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let k=0;k<40;k++)if(contact(O[i][0],O[j][k])){
 let p=all.slice();for(let t=0;t<40;t++){let a=O[i][t],b=O[j][(t+k)%40];p[a]=b;p[b]=a}
 let B=A.map(v=>pm(v,p)),D=G.map(v=>pm(v,p)),ix=78-rk([...A,...B]),iz=78-rk([...G,...D]),r=pair(A,D)+pair(G,B),leak=78-ix-iz-r;
 let key=[ix,iz,r,leak].join(",");hist[key]=(hist[key]||0)+1;records.push({i,j,k,intersectionX:ix,intersectionZ:iz,anticommutationRank:r,logicalMeasurements:leak,preserved:52-leak});
}
 // one SWAP = physical Clifford conjugation; pair of swaps can build projective transvection
let swapStats={};for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(contact(i,j)){
 let p=all.slice();p[i]=j;p[j]=i;let B=A.map(v=>pm(v,p)),D=G.map(v=>pm(v,p)),ix=78-rk([...A,...B]),iz=78-rk([...G,...D]),r=pair(A,D)+pair(G,B),leak=78-ix-iz-r;let key=[ix,iz,r,leak].join(",");swapStats[key]=(swapStats[key]||0)+1;
}
 // Logical action of native Singer automorphism. Rank of T^k-I on logical label space.
function ker(rows){let a=rows.slice(),p=[],r=0;for(let j=0;j<N;j++){let b=1n<<BigInt(j),i=a.findIndex((v,k)=>k>=r&&!!(v&b));if(i<0)continue;[a[i],a[r]]=[a[r],a[i]];for(let k=0;k<a.length;k++)if(k!==r&&(a[k]&b))a[k]^=a[r];p.push(j);r++}
return all.filter(i=>!p.includes(i)).map(i=>p.reduce((v,j,k)=>a[k]>>BigInt(i)&1n?v|(1n<<BigInt(j)):v,1n<<BigInt(i)))}
let Z=ker(A),shifts=[],p=all.slice();for(let k=1;k<=40;k++){p=p.map(i=>perm[i]);if(40%k===0){let r=rk([...G,...Z.map(v=>v^pm(v,p))])-39;shifts.push({power:k,rankMinusIdentity:r,fixed:52-r})}}
ok(shifts.at(-1).fixed===52,"order");
 // exact ideal fault measurement decoding: three observations, one accepted faulty round, possibly inherited Pauli.
 // parity error can persist after data anticommutation. compare final frame syndrome, correct with measured X gauge partner.
let outcomes={},ambiguous=0,tests=0;for(let initial=0;initial<2;initial++)for(let t=-1;t<3;t++)for(let flip=0;flip<2;flip++)for(let err=0;err<2;err++)if(t>=0||!(flip||err)){
 let truth=initial,obs=[];for(let j=0;j<3;j++){obs.push(truth^(j===t?flip:0));if(j===t)truth^=err}
 let maj=+(obs.reduce((a,b)=>a+b,0)>=2),res=truth^maj;tests++;let key=[t,flip,err,res].join(",");outcomes[key]=(outcomes[key]||0)+1;if(res)ambiguous++;
}
return {histogram:hist,records,singleContactSwap:swapStats,singerLogical:shifts,threeRoundGauge:{tests,residualGaugeMismatch:ambiguous,outcomes}};
}
console.log(JSON.stringify(run(),null,2));
