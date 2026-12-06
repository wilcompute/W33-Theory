function repair(data,dist){
 const Q=data.quadricSupports.map(a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n)),Z=dist.dualSupports.map(a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n)),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n},par=x=>pop(x)%2,supp=x=>Array.from({length:130},(_,i)=>i).filter(i=>x>>BigInt(i)&1n),X=dist.axes.map(i=>Q[i]),B=new Map(),basis=[];
 function ins(M,x){while(x){let k=x.toString(2).length;if(M.has(k))x^=M.get(k);else{M.set(k,x);return true}}return false}for(let x of Q)if(ins(B,x))basis.push(x);
 const label=x=>basis.reduce((s,b,i)=>s|(BigInt(par(x&b))<<BigInt(i)),0n),raw=q=>X.reduce((s,x,i)=>s|(par(q&x)<<i),0),bad=Q.flatMap((q,i)=>{let m=raw(q),sy=0,w=0;for(let j=0;j<15;j++)if(m>>j&1){sy^=j+1;w++}return !sy&&w%2?[{i,m,l:label(q)}]:[]}),zl=Z.map(label),res=(b,z)=>{let x=b.l;for(let j=0;j<15;j++)if(b.m>>j&1)x^=z[j];return x},old=bad.filter(b=>!res(b,zl));
 let best=null;for(let i=0;i<Q.length&&!best;i++){let w=Q[i],m=raw(w);for(let j=0;j<15;j++)if(m>>j&1)w^=Z[j];let l=label(w);if(!l)continue;for(let j=0;j<15;j++){if(!old.every(b=>b.m>>j&1))continue;let a=zl.slice();a[j]^=l;if(bad.every(b=>res(b,a))){best={i,j,w};break}}}
 if(!best){ // two independent repairs if no common occupied bit
 let a=zl.slice(),w=Q[0];throw Error("no single repair "+JSON.stringify(old.map(x=>[x.i,x.m])))}
 Z[best.j]^=best.w;
 let candidates=[],seen=new Set();for(let i=0;i<Q.length;i++){let x=Q[i];for(let j=0;j<15;j++)if(par(Q[i]&Z[j]))x^=X[j];let key=x.toString();if(!x||seen.has(key))continue;seen.add(key);let covers=bad.flatMap((b,j)=>par(Q[b.i]&x)?[j]:[]);if(covers.length)candidates.push({i,x,w:pop(x),covers})}
 let remain=new Set(bad.map((_,i)=>i)),chosen=[];while(remain.size){let b=null,n=0;for(let c of candidates){let k=c.covers.reduce((s,i)=>s+ +remain.has(i),0);if(k&&(!b||k/c.w>n/b.w)){b=c;n=k}}if(!b)throw Error("coverage");for(let j of b.covers)remain.delete(j);chosen.push({i:b.i,weight:b.w,support:supp(b.x),newlyCovered:n})}
 if(!Z.every((z,i)=>X.every((x,j)=>par(z&x)===+(i===j))))throw Error("dual");
 if(!chosen.every(c=>Z.every(z=>!par(z&c.support.reduce((s,i)=>s|(1n<<BigInt(i)),0n)))))throw Error("spectator");
 return {oldInvisible:old.map(b=>({i:b.i,mask:b.m})),change:{quadric:best.i,axis:best.j,addedSupport:supp(best.w)},newDualSupports:Z.map(supp),newDualWeights:Z.map(pop),chosen,totalSpectatorWeight:chosen.reduce((s,x)=>s+x.weight,0),remaining:remain.size,note:"Changed one logical Z dual by vector in selected X annihilator; outer X masks unchanged. Need regenerate outer Z checks and prepare compatible spectator |+> basis. Covers all single native quadric Z bursts that are malignant for outer readout, not all logical errors or arbitrary multi-fault noise."}
}
const fs=require('fs'),path=require('path');const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,'../../data',n),'utf8'));console.log(JSON.stringify(repair(read('toe_20261206_collective_quadric.json'),read('toe_20261206_feedback_distill.json')),null,2));
