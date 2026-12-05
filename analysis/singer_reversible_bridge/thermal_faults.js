function faultThermo(){
 const ok=(x,s)=>{if(!x)throw Error(s)},n=13,ops=[{type:"H",q:[0]}];
 for(let i=1;i<n;i++)ops.push({type:"C",q:[0,i]});
 for(let i=0;i<n-1;i++){let a=n+i;ops.push({type:"P",q:[a]},{type:"C",q:[i,a]},{type:"C",q:[i+1,a]},{type:"Z",q:[a]})}
 for(let i=0;i<n;i++)ops.push({type:"C",q:[i,2*n+i]});
 for(let i=0;i<n;i++)ops.push({type:"X",q:[i]});
 let signatures=[];
 for(let loc=-n;loc<ops.length;loc++){
 let op=loc<0?{type:"P",q:[loc+n]}:ops[loc],paulis=op.q.length===2?15:3;
 for(let p=1;p<=paulis;p++){let x=Array(3*n).fill(0),z=x.slice(),flag=0,bit=0;
 const inject=(q,a)=>{x[q]^=a&1;z[q]^=a>>1};
 if(loc<0)inject(op.q[0],p);
 for(let j=0;j<ops.length;j++){let {type,q}=ops[j],a=q[0],b=q[1];if(type==="H")[x[a],z[a]]=[z[a],x[a]];if(type==="C"){x[b]^=x[a];z[a]^=z[b]}if(type==="P"){x[a]=0;z[a]=0}if(loc===j){inject(a,p&3);if(q.length===2)inject(b,p>>2)}if(type==="Z")flag^=x[a]<<(a-n);if(type==="X")bit^=z[a]}
 const mask=v=>v.reduce((s,x,i)=>s|(x<<i),0);signatures.push({loc,p,flag,bit,X:mask(x.slice(2*n)),Z:mask(z.slice(2*n))})
 }}
 const pop=v=>{let k=0;while(v){v&=v-1;k++}return k},wt=(x,z)=>Math.min(pop(x|z),pop((x^8191)|z));let count=0,accept=0,hist={},max=0,witness=null;
 for(let i=0;i<signatures.length;i++)for(let j=i+1;j<signatures.length;j++){
 let a=signatures[i],b=signatures[j];if(a.loc===b.loc)continue;count++;if(a.flag!==b.flag)continue;accept++;let w=wt(a.X^b.X,a.Z^b.Z),key=[w,a.bit^b.bit].join(",");hist[key]=(hist[key]||0)+1;if(w>max){max=w;witness=[a,b]}}
 // inherited data Pauli, cat control CNOT gives ancilla Z if inherited Z, no propagation to other data.
 let inherited={tests:0,max:0};for(let a of signatures)if(!a.flag)for(let i=0;i<n;i++)for(let p=1;p<=3;p++){inherited.tests++;let x=a.X^((p&1)<<i),z=a.Z^((p>>1)<<i);inherited.max=Math.max(inherited.max,wt(x,z))}
 const bin=(n,k)=>{if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a};
 function ring(n){let A=Array.from({length:n+1},()=>new Map());A[0].set(0,1n);A[n].set(0,1n);for(let k=1;k<n;k++)for(let r=1;r<=Math.min(k,n-k);r++)A[k].set(2*r,BigInt(n)*bin(k-1,r-1)*bin(n-k-1,r-1)/BigInt(r));return A}
 function distribution(lengths,k){let D=Array.from({length:k+1},()=>new Map());D[0].set(0,1n);for(let n of lengths){let B=ring(n),E=Array.from({length:k+1},()=>new Map());for(let i=0;i<=k;i++)for(let j=0;j<=Math.min(n,k-i);j++)for(let [a,u] of D[i])for(let [b,v] of B[j])E[i+j].set(a+b,(E[i+j].get(a+b)||0n)+u*v);D=E}return D[k]}
 let therm=[];for(let L of [10,40,80]){let lens=[L,L,L,Math.floor(L/4)],D=distribution(lens,L),tot=[...D.values()].reduce((s,x)=>s+x,0n);ok(tot===bin(lens.reduce((s,x)=>s+x,0),L),"census");let g=D.get(0);ok(g===3n,"ground");let probs=[0,.5,1,2,3,4,5,6,8].map(beta=>[beta,Number(g)/[...D].reduce((s,[e,c])=>s+Number(c)*Math.exp(-beta*e),0)]);therm.push({L,lengths:lens,total:tot.toString(),energyCounts:Object.fromEntries([...D].sort((a,b)=>a[0]-b[0]).map(([e,c])=>[e,c.toString()])),probs})}
 return {twoFault:{count,accept,rejected:count-accept,hist,max,witness},inherited,therm};
}
console.log(JSON.stringify(faultThermo(),null,2));
