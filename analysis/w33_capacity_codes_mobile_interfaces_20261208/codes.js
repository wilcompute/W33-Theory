// node codes.js > codes_results.json
function codes(){
const R=n=>Array.from({length:n},(_,i)=>i),pop=x=>{let c=0;while(x){x&=x-1;c++}return c},par=x=>pop(x)%2,assert=(x,m)=>{if(!x)throw Error(m||"assert")};
function css(n,gens){let words=R(2**gens.length).map(k=>gens.reduce((a,x,i)=>a^(k>>i&1?x:0),0)),all=(1<<n)-1,sets=[words,words.map(w=>w^all)],encode=w=>R(n).reduce((s,i)=>s+((w>>i)&1)*3**i,0),psi=sets.map(a=>a.map(encode)),errors=[[-1,0,0],...R(n).flatMap(i=>R(3).flatMap(a=>R(3).map(b=>[i,a,b])))],maps=errors.map(([i,a,b])=>psi.map(v=>new Set(v.flatMap(x=>i<0?[x]:Math.floor(x/3**i)%3===b?[x+(a-b)*3**i]:[]))));let checks=0;function ov(a,b){let n=0;for(let x of a)if(b.has(x))n++;return n}for(let A of maps)for(let B of maps){assert(ov(A[0],B[0])===ov(A[1],B[1])&&ov(A[0],B[1])===0&&ov(A[1],B[0])===0);checks++}let weights=sets.map(a=>[...new Set(a.map(pop))].sort((x,y)=>x-y)),zdist=Infinity,xdist=Math.min(...sets[1].map(pop));for(let w=1;w<=all;w++)if(par(w)&&gens.every(x=>!par(w&x)))zdist=Math.min(zdist,pop(w));return {n,wordsPerLogicalState:words.length,weights,errorBasis:errors.length,KLchecks:checks,xDistance:xdist,zDistance:zdist}}
let steane=css(7,[15,51,85]),rm=css(15,R(4).map(d=>R(15).reduce((s,i)=>s|(((i+1)>>d&1)<<i),0)));assert(steane.xDistance===3&&steane.zDistance===3&&rm.xDistance===7&&rm.zDistance===3&&rm.weights[0].every(w=>w%8===0)&&rm.weights[1].every(w=>w%8===7));
return {steane,reedMuller:rm,transversalPhysicalGate:"T dagger on each of 15 active qubits",logicalGate:"T",minimumPathQutrits:29}
}
console.log(JSON.stringify(codes(),null,2));
