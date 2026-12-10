"use strict";
const T={"support":[[0,0,0,0,0,0],[0,0,1,1,3,2],[0,0,2,2,1,1],[0,0,3,3,2,3],[0,1,0,2,2,2],[0,1,1,3,1,0],[0,1,2,0,3,3],[0,1,3,1,0,1],[0,2,0,3,3,1],[0,2,1,2,0,3],[0,2,2,1,2,0],[0,2,3,0,1,2],[0,3,0,1,1,3],[0,3,1,0,2,1],[0,3,2,3,0,2],[0,3,3,2,3,0],[1,0,0,1,2,1],[1,0,1,0,1,3],[1,0,2,3,3,0],[1,0,3,2,0,2],[1,1,0,3,0,3],[1,1,1,2,3,1],[1,1,2,1,1,2],[1,1,3,0,2,0],[1,2,0,2,1,0],[1,2,1,3,2,2],[1,2,2,0,0,1],[1,2,3,1,3,3],[1,3,0,0,3,2],[1,3,1,1,0,0],[1,3,2,2,2,3],[1,3,3,3,1,1],[2,0,0,2,3,3],[2,0,1,3,0,1],[2,0,2,0,2,2],[2,0,3,1,1,0],[2,1,0,0,1,1],[2,1,1,1,2,3],[2,1,2,2,0,0],[2,1,3,3,3,2],[2,2,0,1,0,2],[2,2,1,0,3,0],[2,2,2,3,1,3],[2,2,3,2,2,1],[2,3,0,3,2,0],[2,3,1,2,1,2],[2,3,2,1,3,1],[2,3,3,0,0,3],[3,0,0,3,1,2],[3,0,1,2,2,0],[3,0,2,1,0,3],[3,0,3,0,3,1],[3,1,0,1,3,0],[3,1,1,0,0,2],[3,1,2,3,2,1],[3,1,3,2,1,3],[3,2,0,0,2,3],[3,2,1,1,1,1],[3,2,2,2,3,2],[3,2,3,3,0,0],[3,3,0,2,0,1],[3,3,1,3,3,3],[3,3,2,0,1,0],[3,3,3,1,2,2]]};
function verify(T){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const gen=[1,2,4,8,16,32].map(x=>T.support.find(r=>r[0]+4*r[1]+16*r[2]===x));
function rank(arr){let P=new Map();for(let x of arr)while(x){let k=x.toString(2).length-1;if(P.has(k))x^=P.get(k);else{P.set(k,x);break}}return P.size}
function network(n,edges,twists){
 let ports=Array(n).fill(0),ed=edges.map(([u,v],i)=>[u,ports[u]++,v,ports[v]++,i]);let bd=Array.from({length:n},(_,i)=>Array.from({length:6-ports[i]},(_,j)=>ports[i]+j));let N=bd.reduce((s,x)=>s+x.length,0),offset=bd.map((_,i)=>bd.slice(0,i).reduce((s,x)=>s+x.length,0));let P=new Map(),rows=[];
 for(let v=0;v<n;v++)for(const r of gen){let inner=0n,outer=0n,bond=0n;for(const [a,i,b,j,e] of ed){if(twists.includes(e)){if(v===a)bond^=BigInt(r[i])<<BigInt(4*e);if(v===b)bond^=BigInt(r[j])<<BigInt(4*e+2)}else {if(v===a)inner^=BigInt(r[i])<<BigInt(2*e);if(v===b)inner^=BigInt(r[j])<<BigInt(2*e)}}
 for(let j=0;j<bd[v].length;j++)outer|=BigInt(r[bd[v][j]])<<BigInt(2*(offset[v]+j));
 while(inner){let k=inner.toString(2).length-1;if(!P.has(k)){P.set(k,[inner,outer,bond]);break}let [a,b,c]=P.get(k);inner^=a;outer^=b;bond^=c}if(!inner)rows.push([outer,bond])}
 const k=rank(rows.map(x=>x[0]));if(k!==rows.length)return {noninjective:true,N,k,rows:rows.length};
 function proj(mask){let P=new Map(),ker=[];for(let [o,b] of rows){let x=o&mask;while(x){let k=x.toString(2).length-1;if(!P.has(k)){P.set(k,[x,b]);break}let [y,c]=P.get(k);x^=y;b^=c}if(!x)ker.push(b)}return {rank:P.size,ker}}
 function q(b){let z=0;for(let e of twists){let x=Number(b>>BigInt(4*e)&15n),u=x&3,v=x>>2;z^=(pop(u&v)+(u&1)*(u>>1))%2}return z}
 let hist={},example=null,full=(1n<<BigInt(2*N))-1n;
 for(let m=0;m<1<<N;m++){let a=0n;for(let i=0;i<N;i++)if(m>>i&1)a|=3n<<BigInt(2*i);let A=proj(a),B=proj(full^a),s=A.rank+B.rank-k;let mixed=A.ker.map(x=>B.ker.reduce((r,y,j)=>r|(BigInt(q(x^y)^q(x)^q(y))<<BigInt(j)),0n));s+=rank(mixed);let cut=N,leaf=bd.map((x,i)=>pop((m>>offset[i])&((1<<x.length)-1)));for(let side=0;side<1<<n;side++){let c=leaf.reduce((s,l,i)=>s+(side>>i&1?bd[i].length-l:l),0)+edges.filter(([u,v])=>((side>>u^side>>v)&1)).length;cut=Math.min(cut,c)}let d=2*cut-s;ck(d>=0,"bound");hist[d]=(hist[d]||0)+1;if(d&&!example)example={m,entropy:s,cut};}
 return {N,k,tests:1<<N,hist,example};
}
const nets=[];for(const [name,n,e,tw] of [["triple",2,[[0,1],[0,1],[0,1]],[1,2]],["doubletriangle",3,[[0,1],[1,2],[2,0],[0,1]],[2,3]],["squareDiagonal",4,[[0,1],[1,2],[2,3],[3,0],[0,2]],[3,4]],["K4",4,[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],[3,4,5]]]){nets.push({name,unmodified:network(n,e,[]),treeComplement:network(n,e,tw)});}
const clock=[];for(let D of [0,0.25,1,2,4,8,16]){let g=1, m=12;
 function root(k){let lo=0,hi=100;for(let j=0;j<100;j++){let x=(lo+hi)/2,t=D+x;let f=x-2*g*g*m/t-4*g**4*k/(t*(t*t-2*g*g));if(t<=Math.sqrt(2)*g||f<0)lo=x;else hi=x}return -(lo+hi)/2}
 let E=root(12),E1=root(11),t=D-E;let norm=1+2*m*(g*t/(t*t-2*g*g))**2+m*(2*g*g/(t*t-2*g*g))**2;
 clock.push({Delta:D,E,E1,gap:E1-E,rootProbability:1/norm});ck(E1>E,"gap")}
const reps=[];for(let p=0;p<=12;p++)for(let q=0;q<=12;q++){let d=(p+1)*(q+1)*(p+q+2)/2,T2=d*(p*p+q*q+p*q+3*p+3*q)/12,A=d*(p-q)*(p+2*q+3)*(2*p+q+3)/60;if(T2<=15&&T2)reps.push({p,q,d,T2,A})}
let dp=Array.from({length:16},()=>new Set());dp[0].add(0);for(let i=1;i<=15;i++)for(let r of reps)if(r.T2<=i)for(let a of dp[i-r.T2])dp[i].add(a+r.A);
ck(dp.slice(0,15).every(x=>!x.has(-27))&&dp[15].has(-27),"anomaly");
const thermal=[];for(let d of [16,64,256]){let A=1,M=30;for(let t of [1,3,5,6,10,30,100]){let r0=1,r1=16;let z0=r0+(d-r0)*Math.exp(-M/t),z1=r1+(d-r1)*Math.exp(-M/t),F=15*A-t*Math.log(z1/z0);thermal.push({d,T:t,deltaF:F,nontrivialPerSector:F<0})}}
const gauss=[];for(let p of [31,61,127,251,509,1021]){let delta=Math.sqrt(2*Math.PI/p),J=(p-1)/2,a=Array.from({length:p},(_,i)=>Math.exp(-(((i-J)*delta)**2)/2)),norm=Math.sqrt(a.reduce((s,x)=>s+x*x,0));a=a.map(x=>x/norm);let err=0,e=0;for(let i=0;i<p;i++){let x=(i-J)*delta,h=(4*a[i]-a[(i+1)%p]-a[(i+p-1)%p]-2*Math.cos(delta*x)*a[i])/(2*delta**2);e+=a[i]*h;err+=(h-a[i]/2)**2}
 let shear=[];for(let k of [2,(p+1)/2]){let re=0,im=0;for(let i=0;i<p;i++){let j=i-J,phi=2*Math.PI*k*j/p;re+=a[i]*a[(i+1)%p]*Math.cos(phi);im+=a[i]*a[(i+1)%p]*Math.sin(phi)}shear.push({k,shiftOverlap:Math.hypot(re,im)})}
 gauss.push({p,energy:e,residual:Math.sqrt(err),shear});}
return {nets,clock,reps,anomaly:{minT:7.5,b0Upper:-3,b1ForDecuplet:-234},thermal,gauss};
}
console.log(JSON.stringify(verify(T),null,2));
