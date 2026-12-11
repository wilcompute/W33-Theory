function catFault(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},bit=i=>1n<<BigInt(i),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
return [2,12,22].flatMap(w=>["X","Z"].map(kind=>{
let cat=R(w),data=R(w).map(i=>w+i),v=2*w,ops=[],prep=q=>ops.push({t:"prep",q:[q]}),h=q=>ops.push({t:"H",q:[q]}),cx=(a,b)=>ops.push({t:"CX",q:[a,b]}),cz=(a,b)=>ops.push({t:"CZ",q:[a,b]}),measure=(q,flag)=>ops.push({t:"M",q:[q],flag});for(let q of cat)prep(q);h(0);for(let q of cat.slice(1))cx(0,q);for(let i of R(w-1)){prep(v);cx(i,v);cx(i+1,v);measure(v,true)}for(let i of R(w))(kind==="X"?cx:cz)(i,data[i]);for(let i of cat){h(i);measure(i,false)}
let dm=data.reduce((s,i)=>s|bit(i),0n),faults=0,accepted=0,rejected=0,reportFlips=0,maxHook=0;
function run(at,fx,fz,flip){let x=0n,z=0n,flag=false,report=0;for(let i=0;i<ops.length;i++){let op=ops[i],a=bit(op.q[0]),b=op.q.length===2?bit(op.q[1]):0n;if(op.t==="prep"){x&=~a;z&=~a}else if(op.t==="H"){let k=!!(x&a)!==!!(z&a);if(k){x^=a;z^=a}}else if(op.t==="CX"){if(x&a)x^=b;if(z&b)z^=a}else if(op.t==="CZ"){if(x&a)z^=b;if(x&b)z^=a}else if(op.t==="M"){let m=Number(!!(x&a))^(i===at?flip:0);if(op.flag&&m)flag=true;else if(!op.flag)report^=m;x&=~a;z&=~a}if(i===at){x^=fx;z^=fz}if(flag)break}
faults++;if(flag){rejected++;ck(!(x&dm)&&!(z&dm),"reject before contact");return}accepted++;reportFlips+=report;let dx=x&dm,dz=z&dm,wt=pop(dx|dz),alt=pop((kind==="X"?dx^dm:dx)|(kind==="Z"?dz^dm:dz));maxHook=Math.max(maxHook,Math.min(wt,alt));ck(Math.min(wt,alt)<=1,"accepted hook")}
for(let [i,o] of ops.entries()){if(o.t==="M"){run(i,0n,0n,1);continue}let n=o.q.length;for(let p=1;p<4**n;p++){let x=0n,z=0n;for(let j of R(n)){if(p>>(2*j)&1)x|=bit(o.q[j]);if(p>>(2*j+1)&1)z|=bit(o.q[j])}run(i,x,z,0)}}
// idle faults on cat/data/verifier only when alive. Reset and measured qubits ignored; idle data anywhere valid.
let live=new Set(data),idle=0;for(let [i,o] of ops.entries()){if(o.t==="prep")live.add(o.q[0]);if(o.t==="M")live.delete(o.q[0]);for(let q of live)if(!o.q.includes(q)){for(let p of [1,2,3]){run(i,p&1?bit(q):0n,p&2?bit(q):0n,0);idle++}}}
return {weight:w,kind,locations:ops.length,faults,accepted,rejected,reportFlips,maxAcceptedHookModuloCheck:maxHook,idleFaults:idle}
}))
}
console.log(JSON.stringify(catFault(),null,2));
