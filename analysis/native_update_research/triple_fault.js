function tripleFault(){
 const n=13,ops=[{type:"H",q:[0]}];
 for(let i=1;i<n;i++)ops.push({type:"C",q:[0,i]});
 for(let i=0;i<n-1;i++){let a=n+i;ops.push({type:"P",q:[a]},{type:"C",q:[i,a]},{type:"C",q:[i+1,a]},{type:"Z",q:[a]})}
 for(let i=0;i<n;i++)ops.push({type:"C",q:[i,2*n+i]});
 for(let i=0;i<n;i++)ops.push({type:"X",q:[i]});
 let F=[];
 for(let loc=-n;loc<ops.length;loc++){let op=loc<0?{type:"P",q:[loc+n]}:ops[loc],np=op.q.length===2?15:3;
 for(let p=1;p<=np;p++){let x=Array(3*n).fill(0),z=x.slice(),flag=0,bit=0;
 const inject=(q,a)=>{x[q]^=a&1;z[q]^=a>>1};if(loc<0)inject(op.q[0],p);
 for(let j=0;j<ops.length;j++){let {type,q}=ops[j],a=q[0],b=q[1];if(type==="H")[x[a],z[a]]=[z[a],x[a]];if(type==="C"){x[b]^=x[a];z[a]^=z[b]}if(type==="P"){x[a]=0;z[a]=0}if(loc===j){inject(a,p&3);if(q.length===2)inject(b,p>>2)}if(type==="Z")flag^=x[a]<<(a-n);if(type==="X")bit^=z[a]}
 const mask=v=>v.reduce((s,x,i)=>s|(x<<i),0);F.push({loc,p,flag,bit,X:mask(x.slice(2*n)),Z:mask(z.slice(2*n))})
 }}
 const by=new Map(),counts=new Map();F.forEach((f,i)=>{if(!by.has(f.flag))by.set(f.flag,[]);by.get(f.flag).push(i);counts.set(f.loc,(counts.get(f.loc)||0)+1)});
 let total=0,pair=0,single=0;for(let a of counts.values()){total+=pair*a;pair+=single*a;single+=a}
 const pop=v=>{let k=0;while(v){v&=v-1;k++}return k},wt=(x,z)=>Math.min(pop(x|z),pop((x^8191)|z));let accept=0,hist={},max=0,witness=null;
 for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++){let a=F[i],b=F[j];if(a.loc===b.loc)continue;for(let k of by.get(a.flag^b.flag)||[]){if(k<=j||F[k].loc===b.loc)continue;let c=F[k];accept++;let w=wt(a.X^b.X^c.X,a.Z^b.Z^c.Z),key=[w,a.bit^b.bit^c.bit].join(",");hist[key]=(hist[key]||0)+1;if(w>max){max=w;witness=[a,b,c]}}}
 // Exact time-aware readout abstraction: fault record parity may flip at one round, data sign may change after round.
 // Last ideal full syndrome identifies net data sign shift, enabling majority after back-propagating each candidate change time.
 let observations=new Map();for(let initial=0;initial<2;initial++)for(let t=-1;t<5;t++)for(let f=0;f<2;f++)for(let d=0;d<2;d++){if(t<0&&(f||d))continue;let truth=initial,r=[];for(let j=0;j<5;j++){r.push(truth^(j===t?f:0));if(j===t)truth^=d}let key=r.join("")+":"+d;if(!observations.has(key))observations.set(key,new Set());observations.get(key).add(truth)}
 let ambiguous=[...observations].filter(([k,v])=>v.size>1).map(([k])=>k);
 return {total,accept,reject:total-accept,hist,max,witness,readout:{records:observations.size,ambiguous}};
}
console.log(JSON.stringify(tripleFault(),null,2));
