const basis=[15926288,15747712,14427648,14321696,15741024,15601792,13770890,12616037,12862616,14689413,12984372,4195755];
function leech(basis){
let R=n=>Array.from({length:n},(_,i)=>i),pop=x=>{let n=0;while(x){x&=x-1;n++}return n},ck=(x,m)=>{if(!x)throw Error(m)},C=[0];for(let b of basis)C=C.concat(C.map(x=>x^b));let S=new Set(C),O=C.filter(x=>pop(x)===8).sort((a,b)=>a-b),all=(1<<24)-1,os=new Set(O),trios=[],pairs=0;
for(let i of R(O.length))for(let j of R(i))if(!(O[i]&O[j])){pairs++;let c=all^O[i]^O[j];ck(os.has(c),"third octad");if(c>O[i])trios.push([O[j],O[i],c])}
ck(trios.length===3795&&pairs===11385,"trio census");
let selected=trios[0],proj=selected.map(mask=>new Set(C.map(c=>c&mask)).size),kernels=selected.map(mask=>C.filter(c=>!(c&mask)).length),profile={sameBlock:0,separateBlocks:0};for(let T of trios)profile[T.some(x=>(x&(3<<22))===(3<<22))?"sameBlock":"separateBlocks"]++;
let v0=R(24).map(i=>i===0?-3:1),mem=x=>{let p=((x[0]%2)+2)%2;if(x.some(v=>((v%2)+2)%2!==p))return false;let a=x.map((v,i)=>v-p*v0[i]),c=a.reduce((s,v,i)=>s|(((v/2)%2+2)%2<<i),0);return S.has(c)&&a.reduce((s,v)=>s+v,0)%8===0},seen=new Set(),counts={};
function add(x,type){ck(mem(x)&&x.reduce((s,v)=>s+v*v,0)===32,"minimal vector membership");let k=x.join();ck(!seen.has(k),"duplicate");seen.add(k);counts[type]=(counts[type]||0)+1}
for(let i of R(24))for(let j of R(i))for(let a of [-4,4])for(let b of [-4,4])add(R(24).map(k=>k===i?a:k===j?b:0),"44");
for(let o of O){let p=R(24).filter(i=>o>>i&1);for(let k of R(256))if(pop(k)%2===0){let x=Array(24).fill(0);p.forEach((i,j)=>x[i]=k>>j&1?-2:2);add(x,"2^8")}}
for(let i of R(24))for(let c of C)add(R(24).map(j=>(j===i?-3:1)*(c>>j&1?-1:1)),"31^23");
return {minimalVectors:seen.size,counts,trioCount:trios.length,disjointOctadPairs:pairs,selectedOctadTrio:selected,projectionSizes:proj,pairSupportedSubcodeSizes:kernels,markedPairTrioCensus:profile,rootlessEvenUnimodularConstruction:true,covolume:1}
}
console.log(JSON.stringify(leech(basis),null,2));
