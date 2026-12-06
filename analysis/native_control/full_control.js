function fullControl(data){
 const mask=a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n),par=x=>{let p=0;while(x){x&=x-1n;p^=1}return p},Q=data.quadricSupports.map(mask),ok=(x,s)=>{if(!x)throw Error(s)};
 let basis=[],E=new Map();for(let x of Q){let y=x;while(y){let k=y.toString(2).length;if(E.has(k))y^=E.get(k);else{E.set(k,y);basis.push(x);break}}}
 const nonzero=x=>basis.some(y=>par(x&y)),pairs=[[Q[0],Q[3]],[Q[1],Q[6]]],project=x=>{let y=x;for(let [u,v] of pairs){if(par(x&v))y^=u;if(par(x&u))y^=v}return y};
 let seedAttempts=[],steps=[],seed=false;
 function test(){let B=pairs.flat(),d=B.length;if(d>10)throw Error("no seed");let labels=[];for(let i=0;i<Q.length;i++)if(!nonzero(project(Q[i]))){let x=0;for(let j=0;j<d;j+=2){x|=par(Q[i]&B[j+1])<<j;x|=par(Q[i]&B[j])<<(j+1)}labels.push({i,x})}
 let g=labels.flatMap(({x})=>[x,x<<d]),swap=x=>((x&0x55555555)<<1)|((x&0xaaaaaaaa)>>>1),p=x=>{x^=x>>>16;x^=x>>>8;x^=x>>>4;return 0x6996>>(x&15)&1},dual=x=>(swap(x&((1<<d)-1))<<d)|swap(x>>d),D=g.map(dual),seen=new Set(g),queue=[...seen];for(let i=0;i<queue.length;i++)for(let j=0;j<g.length;j++)if(p(queue[i]&D[j])){let y=queue[i]^g[j];if(!seen.has(y)){seen.add(y);queue.push(y)}}
 seedAttempts.push({d,labels:labels.map(x=>x.i),closure:seen.size,target:2**(2*d)-1});return seen.size===2**(2*d)-1}
 seed=test();while(pairs.length<26){let i=Q.findIndex(x=>{let u=project(x);return nonzero(u)&&nonzero(x^u)});ok(i>=0,"mixed");let u=project(Q[i]),j=Q.findIndex(x=>par(u&x)),v=project(Q[j]);ok(par(u&v),"partner");let w=Q[i]^u,z=Q[j]^v;steps.push({i,j,mixed:true,partnerMixed:nonzero(z),oldPair:par(w&z)});pairs.push([u,v]);if(!seed)seed=test()}
 ok(seed,"seed");return {seedAttempts,steps,logicalDimension:104,pairs:pairs.map(p=>p.map(String))};
}
const fs=require('fs'),path=require('path');console.log(JSON.stringify(fullControl(JSON.parse(fs.readFileSync(path.join(__dirname,'../../data/toe_20261206_collective_quadric.json'),'utf8'))),null,2));
