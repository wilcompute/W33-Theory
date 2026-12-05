function repairedCat(){
 const n=13,ops=[{type:"H",q:[0]}];for(let i=1;i<n;i++)ops.push({type:"C",q:[0,i]});
 for(let r=0;r<3;r++)for(let i=0;i<n-1;i++){let a=n+i;ops.push({type:"P",q:[a]},{type:"C",q:[i,a]},{type:"C",q:[i+1,a]},{type:"Z",q:[a],flag:12*r+i})}
 for(let i=0;i<n;i++)ops.push({type:"C",q:[i,2*n+i]});for(let i=0;i<n;i++)ops.push({type:"X",q:[i]});
 let F=[];for(let loc=-n;loc<ops.length;loc++){let op=loc<0?{type:"P",q:[loc+n]}:ops[loc],np=op.q.length===2?15:3;
 for(let p=1;p<=np;p++){let x=Array(3*n).fill(0),z=x.slice(),flag=0n,bit=0;const inj=(q,a)=>{x[q]^=a&1;z[q]^=a>>1};if(loc<0)inj(op.q[0],p);
 for(let j=0;j<ops.length;j++){let {type,q}=ops[j],a=q[0],b=q[1];if(type==="H")[x[a],z[a]]=[z[a],x[a]];if(type==="C"){x[b]^=x[a];z[a]^=z[b]}if(type==="P"){x[a]=0;z[a]=0}if(loc===j){inj(a,p&3);if(q.length===2)inj(b,p>>2)}if(type==="Z"&&x[a])flag^=1n<<BigInt(ops[j].flag);if(type==="X")bit^=z[a]}
 const mask=v=>v.reduce((s,x,i)=>s|(x<<i),0);F.push({loc,p,flag,bit,X:mask(x.slice(2*n)),Z:mask(z.slice(2*n))})
 }}
 // Aggregate equivalent signatures per fault location and count all accepted triples via syndrome match.
 const by=new Map(),counts=new Map();F.forEach((f,i)=>{if(!by.has(f.flag))by.set(f.flag,[]);by.get(f.flag).push(i);counts.set(f.loc,(counts.get(f.loc)||0)+1)});
 const pop=v=>{let n=0;while(v){v&=v-1;n++}return n},wt=(x,z)=>Math.min(pop(x|z),pop((x^8191)|z));let max=0,accepted=0,seed=1984,samples=0,hist={};
 function rand(k){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*k)}
 for(let t=0;t<200000;t++){let a=F[rand(F.length)],b=F[rand(F.length)],c=F[rand(F.length)];if(a.loc===b.loc||a.loc===c.loc||b.loc===c.loc)continue;samples++;if(a.flag^b.flag^c.flag)continue;accepted++;let w=wt(a.X^b.X^c.X,a.Z^b.Z^c.Z);max=Math.max(max,w);hist[w]=(hist[w]||0)+1}
 if(max>3)throw Error("spread");
 let old=F.filter(f=>[[5,1],[12,1],[33,1]].some(([l,p])=>f.loc===l&&f.p===p));let oldFlag=old.reduce((s,f)=>s^f.flag,0n);
 return {locations:ops.length+n,singleFaultSignatures:F.length,randomDraws:200000,distinctLocationSamples:samples,accepted,max,hist,oldWitnessVerificationMask:oldFlag.toString(16),oldWitnessRejected:oldFlag!==0n};
}
console.log(JSON.stringify(repairedCat(),null,2));
