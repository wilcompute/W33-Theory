function monitor(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},ops=[];
 function macro(target,changes){let W=changes.filter(([i])=>i!==target).map(([b,s])=>({type:"SUM",a:target,b,s}));ops.push(...W.map(o=>({...o,s:-o.s})).reverse(),{type:"F",a:target,s:1},{type:"P",a:target,s:1},{type:"F",a:target,s:-1},...W)}
 for(let i=0;i<4;i++)macro(4+i,[[4+i,1],[i,1],[(i+1)%4,-1]]);macro(4,[[4,1],[5,1],[6,1],[7,1]]);for(let i=4;i<8;i++)ops.push({type:"P",a:i,s:1});
 function step(x,z,o){let a=o.a,b=o.b,s=o.s;if(o.type==="SUM"){x[b]=m(x[b]+s*x[a]);z[a]=m(z[a]-s*z[b])}else if(o.type==="F"){let y=x[a];x[a]=m(-s*z[a]);z[a]=m(s*y)}else z[a]=m(z[a]+2*s*x[a])}
 const inverse=ops.slice().reverse().map(o=>({...o,s:-o.s})),zero=()=>Array(8).fill(0),check=[];
 for(let b=0;b<8;b++)for(let pol=0;pol<2;pol++){let x=zero(),z=zero();(pol?z:x)[b]=1;let f=[...x,...z];for(let o of inverse)step(x,z,o);let p=[...x,...z];for(let o of ops)step(x,z,o);ok([...x,...z].every((v,i)=>v===f[i]),"inverse");check.push({b,pol,preimage:p,weight:p.slice(0,8).filter((v,i)=>v||p[i+8]).length})}
 let stages=[],total=0,max=0;for(let c=0;c<9;c++){let row=Math.floor(c/3),future=3*row+2-c,weights=check.map(a=>3-future+future*a.weight);let sum=weights.reduce((a,b)=>a+b,0);total+=sum;max=Math.max(max,...weights);stages.push({column:c,weights,totalControlledPauli:sum,maxWeight:Math.max(...weights)})}
 let patterns=new Map(),n=0;
 for(let i=0;i<ops.length;i++){let o=ops[i],sites=o.type==="SUM"?[o.a,o.b]:[o.a];for(let f=1;f<9**sites.length;f++){let x=zero(),z=zero();sites.forEach((a,j)=>{let b=Math.floor(f/9**j)%9;x[a]=b%3;z[a]=Math.floor(b/3)});for(let j=i+1;j<ops.length;j++)step(x,z,ops[j]);let read=check.map(({b,pol})=>pol?m(-x[b]):z[b]),recovered=Array.from({length:8},(_,b)=>[m(-read[2*b+1]),read[2*b]]);ok(recovered.every(([a,b],i)=>a===x[i]&&b===z[i])&&read.some(Boolean),"record");let k=read.join("");patterns.set(k,(patterns.get(k)||0)+1);n++}}
 // A monitored row syndrome is cumulative; subtract predicted prior columns in that row.
 let seed=1837,rand=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/2**32*n)},keys=[...patterns.keys()],trials=10000;
 for(let r=0;r<trials;r++){let accum=Array.from({length:3},()=>Array(16).fill(0)),prev=accum.map(a=>a.slice());for(let c=0;c<9;c++){let e=rand(3)?Array(16).fill(0):keys[rand(keys.length)].split("").map(Number),row=Math.floor(c/3);accum[row]=accum[row].map((v,i)=>m(v+e[i]));let diff=accum[row].map((v,i)=>m(v-prev[row][i]));ok(diff.every((x,i)=>x===e[i]),"history");prev[row]=accum[row].slice()}}
 // Minimal first-column memory in a sorted two-fault stream, by exhaustive color assignment.
 const color=(i,j)=>Math.floor(i/3)===Math.floor(j/3)?Math.floor(i/3):i%3,A=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>i!==j&&Array.from({length:8-Math.max(i,j)},(_,k)=>k+1+Math.max(i,j)).some(k=>color(i,k)!==color(j,k))));
 function solve(k){let a=Array(8).fill(-1);function dfs(i,used){if(i===8)return true;for(let c=0;c<Math.min(k,used+1);c++)if(A[i].every((v,j)=>!v||a[j]!==c)){a[i]=c;if(dfs(i+1,Math.max(used,c+1)))return true;a[i]=-1}return false}return dfs(0,0)?a:null}
 let memory=null;for(let k=1;k<=8;k++){let a=solve(k);if(a){memory={k,classes:a};break}}
 return {macroGates:ops.length,patterns:n,unique:patterns.size,checksPerStage:16,stages,totalControlledPauli:total,maxCheckWeight:max,idealCatAncillaCarriers:total,check,historyTrials:trials,firstEventMemory:memory,notes:"Ideal exact Pauli check measurements at column boundaries, using inverse future circuit pullback. Cat ancilla measurement circuit can implement them; cat preparation, measurement faults, and faults during monitoring not covered."};
}
console.log(JSON.stringify(monitor(),null,2));
