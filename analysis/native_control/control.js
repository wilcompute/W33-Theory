function control(data){
 const mask=a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n),par=x=>{let p=0;while(x){x&=x-1n;p^=1}return p},Q=data.quadricSupports.map(mask),S=new Map(Q.map((x,i)=>[x,i])),ok=(x,s)=>{if(!x)throw Error(s)};
 let a=Q[0],b,c;for(let x of Q)if(x!==a&&S.has(a^x)){b=x;break}
 if(!b)return {noDirectTriple:true};
 let d=Q.find(x=>par(a&x)&&!par(b&x)),e=Q.find(x=>!par(a&x)&&par(b&x)&&!par(d&x));ok(d&&e,"dual pair");
 let seed=[a,b,d,e],B=seed.map(x=>seed.map(y=>par(x&y))),labels=[1,2,4,8,3],g=labels.flatMap(x=>[x,x<<4]),pair=(x,y)=>{let s=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++)s^=B[i][j]*(((x>>i&1)*(y>>(j+4)&1))^((x>>(i+4)&1)*(y>>j&1)));return s};
 let seen=new Set(g),queue=[...seen];for(let i=0;i<queue.length;i++)for(let j=0;j<i;j++)if(pair(queue[i],queue[j])){let x=queue[i]^queue[j];if(!seen.has(x)){seen.add(x);queue.push(x)}}
 // Grow nondegenerate label span by projecting through symplectic pairs; no radical coordinates needed.
 let pairs=[[a,d],[b,e]],chosen=new Set(seed),steps=[];const project=x=>{let y=x;for(let [u,v] of pairs){if(par(x&v))y^=u;if(par(x&u))y^=v}return y};
 // zero in quotient iff all pairings with spanning Q vanish. Check on prior 52 basis or all Q.
 let basis=data.quadricSupports.map(mask).slice(0,0);let E=new Map();for(let x of Q){let y=x;while(y){let k=y.toString(2).length;if(E.has(k))y^=E.get(k);else{E.set(k,y);basis.push(x);break}}}const nonzero=x=>basis.some(y=>par(x&y));
 while(pairs.length<26){let idx=Q.findIndex(x=>{let u=project(x);return nonzero(u)&&nonzero(x^u)});ok(idx>=0,"mixed extension");let u=project(Q[idx]),j=Q.findIndex(x=>par(u&x));ok(j>=0,"partner");let v=project(Q[j]);ok(par(u&v),"projected pairing");steps.push({mixed:idx,partner:j,oldComponentNonzero:true});pairs.push([u,v])}
 return {seedIndices:seed.map(x=>S.get(x)),sumIndex:S.get(a^b),seedGram:B,seedPauliClosure:seen.size,steps,pairs:pairs.map(p=>p.map(String)),basisRank:basis.length};
}
const fs=require('fs'),path=require('path');console.log(JSON.stringify(control(JSON.parse(fs.readFileSync(path.join(__dirname,'../../data/toe_20261206_collective_quadric.json'),'utf8'))),null,2));
