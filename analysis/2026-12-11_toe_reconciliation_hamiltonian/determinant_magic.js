const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_native_tensor_exchange/native_tensor_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mul=(a,b)=>{let z=(b&1?a:0)^(b&2?a<<1:0);return z&4?z^7:z},det=v=>mul(v&3,(v>>6)&3)^mul((v>>2)&3,(v>>4)&3),f=R(256).map(x=>Number(det(x)===0)),pc=x=>{let n=0;while(x){x&=x-1;n++}return n},anf=f.slice();for(let i=0;i<8;i++)for(let j of R(256))if(j>>i&1)anf[j]^=anf[j^(1<<i)];
let hist={};for(let [i,x] of anf.entries())if(x)hist[pc(i)]=(hist[pc(i)]||0)+1;
let moment=0,walsh={};for(let a of R(256)){let W=R(256).map(x=>(f[x]^f[x^a])?-1:1);for(let j=1;j<256;j*=2)for(let i=0;i<256;i+=2*j)for(let k=i;k<i+j;k++){let x=W[k],y=W[k+j];W[k]=x+y;W[k+j]=x-y}for(let w of W){moment+=w**4;walsh[Math.abs(w)]=(walsh[Math.abs(w)]||0)+1}}
let masks=[[]];for(let k=1;k<=4;k++){let prev=masks.filter(x=>x.length===k-1);for(let v of prev)for(let i=(v.at(-1)??-1)+1;i<36;i++)masks.push(v.concat(i))}
let global=new Uint8Array(masks.length),linear=0,coeffs={},frames=d[0].transportFrames.map(f=>f.map(x=>BigInt("0x"+x))),individualDegree=[],piv=new Map(),rows=[];
const bits=masks.map(v=>v.reduce((s,j)=>s|1n<<BigInt(j),0n)),idx=new Map(bits.map((x,i)=>[x,i])),subs=bits.map((x,i)=>{let a=[];for(let y=x;;y=(y-1n)&x){a.push(idx.get(y));if(!y)break}return a});
for(let B of frames){let v=R(36).map(i=>B.reduce((s,x,j)=>s|mul(Number(x>>BigInt(2*(i>>1))&3n),1<<(i&1))<<(2*j),0)),values=Uint8Array.from(masks,t=>Number(det(t.reduce((s,i)=>s^v[i],0))===0)),A=Uint8Array.from(subs,L=>L.reduce((s,i)=>s^values[i],0));let h=[0,0,0,0,0];for(let [i,x] of A.entries())if(x){global[i]^=1;h[masks[i].length]++}individualDegree.push(h);let row=0n;for(let i=A.length-1;i>=0;i--)if(masks[i].length>=3&&A[i])row|=1n<<BigInt(i);while(row){let k=row.toString(2).length-1;if(piv.has(k))row^=piv.get(k);else{piv.set(k,row);break}}}
for(let [i,x] of global.entries())if(x)coeffs[masks[i].length]=(coeffs[masks[i].length]||0)+1;
return {localNegativePhases:f.reduce((s,x)=>s+x,0),localANFHistogram:hist,localANFMonomials:anf.flatMap((x,i)=>x?[i]:[]),localWalshAbsoluteHistogram:walsh,momentNumerator:moment,momentDenominator:256**5,stabilizerRenyi2:-Math.log2(moment/256**5),globalPhaseANFHistogram:coeffs,highDegreeSpanRank:piv.size,globalPhaseIsClifford:!coeffs[3]&&!coeffs[4],globalANFMonomials:global.reduce((a,x,i)=>{if(x)a.push(masks[i]);return a},[]),individualDegreeFirst:individualDegree[0],latentPointsTested:masks.length};
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
