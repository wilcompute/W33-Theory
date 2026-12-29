// Local finite frame compensation, qutrit link dynamics and moving-source null test.
// Run node gravity.js; no dependencies.
const mod=x=>((x%3)+3)%3;
const assert=(p,m)=>{if(!p)throw Error(m)};
const eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
function gates(N){return [...Array.from({length:N/2},(_,i)=>({kind:'sum',i:2*i,j:(2*i+1)%N})),...Array.from({length:N/2},(_,i)=>({kind:'sum',i:2*i+1,j:(2*i+2)%N})),...Array.from({length:N},(_,i)=>({kind:'z',i,j:i}))]}
function W(N,x,s,inv=false){
 let [a,p]=[s[0].slice(),s[1]], g=gates(N);
 // W=U_last ... U_first, so forward applies list order
 const ids=Array.from({length:g.length},(_,i)=>i);if(inv)ids.reverse();
 for(const k of ids){let {kind,i,j}=g[k],v=inv?-x[k]:x[k];if(kind==='sum')a[j]=mod(a[j]+v*a[i]);else p=mod(p+v*a[i]);}return [a,p];
}
function edge(N,x,k,s){let y=x.slice();y[k]=mod(y[k]+1);return W(N,y,W(N,x,s,true))}
function digits(b,n){let a=[];for(let i=0;i<n;i++){a.push(b%3);b=Math.floor(b/3)}return a}
function same(s,t){return s[1]===t[1]&&eq(s[0],t[0])}
let cases=0;
const N=4,g=gates(N);
for(let b=0;b<3**g.length;b+=17){
 const x=digits(b,g.length);
 for(let k=0;k<g.length;k++)for(let l=k+1;l<g.length;l++){
 let y=x.slice(),z=x.slice();y[k]=mod(y[k]+1);z[l]=mod(z[l]+1);
 // basis zero plus linear basis suffices for monomial linear action with phase
 for(let s=-1;s<N;s++){
 let a=Array(N).fill(0);if(s>=0)a[s]=1;
 let state=[a,0];
 assert(same(edge(N,y,l,edge(N,x,k,state)),edge(N,z,k,edge(N,x,l,state))),'plaquette');cases++;
 }
 }
}
let locality=[];
for(let N of [4,8,16,32,64]){
 const g=gates(N);let max=0,maxClock=0;
 for(let k=0;k<g.length;k++){
 // compute suffix cone (spatial supports overlap), upper bound uniform over x
 let sup=new Set([g[k].i,g[k].j]),clocks=new Set([k]);
 for(let l=k+1;l<g.length;l++)if(sup.has(g[l].i)||sup.has(g[l].j)){sup.add(g[l].i);sup.add(g[l].j);clocks.add(l)}
 max=Math.max(max,sup.size);maxClock=Math.max(maxClock,clocks.size);
 }
 locality.push({N,maxMatterSites:max,maxClockSettings:maxClock});
 assert(max<=4&&maxClock<=7,'constant support');
}
function step(s,inv=false){let [a,b,y]=s;if(!inv){a=mod(a-y);b=mod(b+y);y=mod(y+b)}else{y=mod(y-b);a=mod(a+y);b=mod(b-y)}return [a,b,y]}
let linkCases=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let y=0;y<3;y++){
 const s=[a,b,y],t=step(s);assert(eq(step(t,true),s)&&mod(a+b)===mod(t[0]+t[1]),'link');linkCases++
}
// |1,0> matter and equal superposition y: distinct matter, distinct y -> entropy log2(3)
let ys=[0,1,2].map(y=>step([1,0,y]));
assert(new Set(ys.map(x=>x.slice(0,2).join(','))).size===3&&new Set(ys.map(x=>x[2])).size===3,'entangled link');
let boost=[];
for(let v of [-.8,-.6,0,.6,.8]){
 const U=1e-5,g2=1/(1-v*v),A=2*U*g2*(1+v*v),B=-4*U*g2*v;
 const root=Math.sqrt(B*B+(1+A)*(1-A)),cp=(-B+root)/(1+A),cm=(-B-root)/(1+A);
 const odd=cp+cm, prediction=8*U*g2*v;
 assert(Math.abs(odd-prediction)<1e-7,'moving metric');
 boost.push({v,h0x:B,plusSpeed:cp,minusSpeed:-cm,odd,prediction});
}
console.log(JSON.stringify({plaquetteBasisChecks:cases,locality,linkCases,ys,entropyBits:Math.log2(3),boost},null,2));

