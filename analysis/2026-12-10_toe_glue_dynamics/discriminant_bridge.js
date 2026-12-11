// Actual Golay basis and canonical octads from commit 38336d7995a0c8f98581d2250302f6a30d0f6831.
// Coordinates x/sqrt(8). Local cosets: parity, residue modulo allones, sum mod8.
// E and F are explicit aligned hyperbolic bases; twist is absorbed on first block.
// All 4096 normal-form words checked; 64 intermediate words frozen by replay.
// Norm-four counts use prior short-class multiplicities 1,2,16 for norms 0,1,2.
// No physical family selection or continuous gauge dynamics is implied.
function leech(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},pc=x=>{let n=0;while(x){x&=x-1;n++}return n},mod=(x,n)=>(x%n+n)%n,words=A=>{let W=[0];for(const a of A)W.push(...W.map(x=>x^a));return W};
const oct=[15946,6012944,10748325],blocks=oct.map(o=>R(24).filter(i=>o>>i&1)),basis=[7973,8559,117786,1884576,10748325,4653488,659438,2247874,2887037,2130549,675120,2673296],G=words(basis),S=words(basis.slice(0,6));
ck(new Set(G).size===4096&&G.every(x=>pc(x)%4===0)&&oct.every(x=>S.includes(x)),"Golay");
const key=x=>{let p=mod(x[0],2);ck(x.every(y=>mod(y,2)===p),"parity");let c=x.reduce((a,y,i)=>a|(mod((y-p)/2,2)<<i),0),s=mod(x.reduce((a,b)=>a+b,0),8);ck(pc(c)%2===0&&s%4===0,"dual");return p*256+Math.min(c,c^255)*2+s/4};
const reps=new Map();for(let p=0;p<2;p++)for(let c=0;c<128;c++)if(pc(c)%2===0)for(let s of [0,4]){let x=R(8).map(i=>p+2*(c>>i&1));x[0]+=mod(s-x.reduce((a,b)=>a+b,0),8);reps.set(key(x),x)}
ck(reps.size===256,"local classes");
const dot=(x,y)=>x.reduce((a,t,i)=>a+t*y[i],0),bil=(x,y)=>{let a=dot(reps.get(x),reps.get(y));ck(a%4===0,"bil");return mod(a/4,2)},q=x=>{let a=dot(reps.get(x),reps.get(x));ck(a%8===0,"q");return mod(a/8,2)},add=(x,y)=>key(reps.get(x).map((v,i)=>v+reps.get(y)[i])),all=[...reps.keys()];
ck(all.filter(x=>q(x)===1).length===120&&all.every(x=>add(x,x)===0),"form");
function glue(W){let out=new Map();for(let c of W)for(let s of [0,3,5,6])for(let p of [0,1]){let x=R(24).map(i=>2*(c>>i&1));for(let j=0;j<3;j++)if(s>>j&1)x[blocks[j][0]]+=4;if(p)for(let i=0;i<24;i++)x[i]+=i===0?-3:1;ck(mod(x.reduce((a,b)=>a+b,0),8)===4*p,"Leech sum");let z=blocks.map(b=>key(b.map(i=>x[i])));out.set(z.join(","),z)}return [...out.values()]}
const C=glue(G),T=glue(S);ck(C.length===4096&&T.length===64&&C.every(z=>z.reduce((a,x)=>a^q(x),0)===0),"glue counts");
const K=C.filter(z=>z[2]===0),K02=new Map(C.filter(z=>z[1]===0).map(z=>[z[0],z[2]]));let e=[[],[],[]],span=[0];for(let z of K){if(span.includes(z[0]))continue;for(let j=0;j<3;j++)e[j].push(j===2?K02.get(z[0]):z[j]);span=span.concat(span.map(x=>add(x,z[0])))}ck(e.every(x=>x.length===4),"basis");
let f=e.map(E=>{let F=[];for(let i=0;i<4;i++){let x=all.find(x=>q(x)===0&&E.every((y,j)=>bil(x,y)===Number(i===j))&&F.every(y=>bil(x,y)===0));ck(x!==undefined,"complement");F.push(x)}return F});
const bits=(x,B)=>B.reduce((a,y,i)=>a|(bil(x,y)<<i),0),coords=z=>z.map((x,j)=>[bits(x,f[j]),bits(x,e[j])]);let twist=new Map();
for(let z of C){let c=coords(z),b=c[0][1],a=c[0][0]^c[1][0]^c[2][0];ck(c.every(y=>y[1]===b),"shared b");ck(!twist.has(b)||twist.get(b)===a,"twist");twist.set(b,a)}
ck(twist.size===16&&R(16).every(a=>R(16).every(b=>twist.get(a^b)===(twist.get(a)^twist.get(b)))),"linear twist");
const normal=z=>{let c=coords(z);c[0][0]^=twist.get(c[0][1]);ck((c[0][0]^c[1][0]^c[2][0])===0,"normal form");return c};
ck(new Set(C.map(z=>normal(z).flat().join())).size===4096,"intertwiner");
const typ=x=>x===0?0:q(x)?1:2;let profiles={},norm4=720;for(let z of T){let k=z.map(typ).sort().join("");profiles[k]=(profiles[k]||0)+1;if(z.reduce((a,x)=>a+typ(x),0)===4)norm4+=z.reduce((a,x)=>a*[1,2,16][typ(x)],1)}
const normalT=T.map(z=>normal(z).flat()),kernel=normalT.filter(z=>z[1]===0).length;
const perm=[0,2,4,1,19,9,16,20,5,15,14,10,3,17,13,12,6,11,22,7,21,8,18,23],sourceOct=[251944,272084,16253187],sourceBasis=[15926288,15747712,14427648,14321696,15741024,15601792,13770890,12616037,12862616,14689413,12984372,4195755],src=sourceOct.map(o=>R(24).filter(i=>o>>i&1)),inv=R(24).map(i=>perm.indexOf(i)),reorder=src.map((b,j)=>blocks[j].map(i=>b.indexOf(inv[i]))),local=reorder.map(p=>new Map(all.map(x=>[x,key(p.map(i=>reps.get(x)[i]))])));let checks=0;for(let j of R(3))for(let x of all){ck(q(x)===q(local[j].get(x)),"q");for(let y of all){ck(bil(x,y)===bil(local[j].get(x),local[j].get(y)),"bil");checks++}}
let sourceWords=words(sourceBasis),sc=new Map();for(let c of sourceWords)for(let s of [0,3,5,6])for(let p of [0,1]){let x=R(24).map(i=>2*(c>>i&1));for(let j of R(3))if(s>>j&1)x[src[j][0]]+=4;if(p)for(let i of R(24))x[i]+=i===0?-3:1;let z=src.map(b=>key(b.map(i=>x[i])));sc.set(z.join(),z)}
let target=new Set(C.map(z=>z.join())),inter=new Set(T.map(z=>z.join())),pulled=[],normals=[];for(let z of sc.values()){let y=z.map((x,j)=>local[j].get(x));ck(target.has(y.join()),"glue image");let n=normal(y).flat();normals.push(n);if(inter.has(y.join()))pulled.push(z)}
ck(sc.size===4096&&new Set(normals.map(x=>x.join())).size===4096&&pulled.length===64,"full glue");
let Ssource=S.map(c=>R(24).reduce((a,i)=>a|((c>>perm[i]&1)<<i),0)),same=Ssource.filter(c=>((c>>22)^(c>>23))%2===0),markedC=sourceWords.filter(c=>((c>>22)^(c>>23))%2===0),c22=markedC.map(c=>c&((1<<22)-1)),intermediateC22=same.map(c=>c&((1<<22)-1)),quotient=new Set(intermediateC22.map(x=>Math.min(x,x^((1<<22)-1))));return {coordinatePermutation:perm,sourceBlocks:src,localReorder:reorder,localQuadraticChecks:3*256,localBilinearChecks:checks,normalFormWords:normals.length,pulledIntermediateWords:pulled,intermediateGolayMasks:Ssource,markedPairEqualCodeSize:markedC.length,intermediateMarkedPairEqualSize:same.length,intermediateCupQuotientSize:quotient.size,blocks,localDiscriminantClasses:reps.size,glue:C.length,intermediate:T.length,hyperbolicE:e.map(B=>B.map(x=>reps.get(x))),hyperbolicF:f.map(B=>B.map(x=>reps.get(x))),twist:R(16).map(b=>twist.get(b)),intermediateProfiles:profiles,intermediateNorm4:norm4,intermediateBzero:kernel,intermediateBprojection:64/kernel,intermediateNormalWords:normalT};
}
console.log(JSON.stringify(leech(),null,2));
