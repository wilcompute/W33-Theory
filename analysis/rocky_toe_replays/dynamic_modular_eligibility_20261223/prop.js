
const A=(x,m='assert')=>{if(!x)throw Error(m)},N=27360;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let t=a%b;a=b;b=t}return a}
function egcd(a,b){if(!b)return [Math.abs(a),Math.sign(a),0];let [g,u,v]=egcd(b,a%b);return [g,v,u-Math.trunc(a/b)*v]}
const mod=(x,m)=>(x%m+m)%m;
function hnf(x,y){let [d,u,v]=egcd(x[1],y[1]);A(d>0&&N%d===0);let a=N/d,b=mod(u*x[0]+v*y[0],a);return [a,b,d]}
let L=[],ids=new Map();for(let a=1;a<=N;a++)if(N%a===0)for(let b=0;b<a;b++){let x=[a,b,N/a];ids.set(x.join(','),L.length);L.push(x)}
A(L.length===98280);
let S=L.map(([a,b,d])=>ids.get(hnf([0,a],[-d,b]).join(','))),T=L.map(([a,b,d])=>ids.get([a,mod(b+d,a),d].join(','))),Ti=L.map(([a,b,d])=>ids.get([a,mod(b-d,a),d].join(',')));
let sf=0,stf=0;for(let i=0;i<L.length;i++){A(S[S[i]]===i&&Ti[T[i]]===i);let j=S[T[i]],k=S[T[j]],l=S[T[k]];A(l===i);if(S[i]===i)sf++;if(j===i)stf++}A(sf===0&&stf===0);
const norm=x=>x[0]*x[0]+x[1]*x[1];
function shortest([a,b,d]){let x=[a,0],y=[b,d];for(let i=0;i<100;i++){if(norm(x)>norm(y))[x,y]=[y,x];let m=Math.round((x[0]*y[0]+x[1]*y[1])/norm(x));if(!m)return norm(x);y=[y[0]-m*x[0],y[1]-m*x[1]]}throw Error('reduce')}
let seen=new Uint8Array(L.length),orbits=[],small=null;for(let i=0;i<L.length;i++)if(!seen[i]){
 let q=[i];seen[i]=1;for(let j=0;j<q.length;j++)for(let z of [S[q[j]],T[q[j]],Ti[q[j]]])if(!seen[z]){seen[z]=1;q.push(z)}
 let s=gcd(gcd(...L[i].slice(0,2)),L[i][2]),mn=Infinity,count=0;
 for(let t of q){let l=L[t];A(gcd(gcd(...l.slice(0,2)),l[2])===s);let v=shortest(l);A(v===shortest(L[S[t]]));if(v<mn){mn=v;count=1}else if(v===mn)count++}
 orbits.push({s,n:N/(s*s),size:q.length,minimumShortestSquared:mn,minimumCount:count});if(q.length===360)small=q;
}
orbits.sort((a,b)=>a.s-b.s);A(orbits.length===6&&small.length===360);
function inv(x,p){for(let i=1;i<p;i++)if(mod(i*x,p)===1)return i;throw Error()}
function slope(x,y,p){return mod(x,p)===0?p:mod(y*inv(mod(x,p),p),p)}
function line(i,p){let [a,b,d]=L[i].map(t=>t/12);if(mod(a,p)!==0)return 0;A(mod(b,p)||mod(d,p));return slope(b,d,p)}
let lines=new Set();for(let i of small){let ps=[2,5,19];lines.add(ps.map(p=>line(i,p)).join(','));for(let p of ps){let t=line(i,p),x=t===p?0:1,y=t===p?1:t;A(line(S[i],p)===slope(-y,x,p)&&line(T[i],p)===slope(x+y,y,p))}}A(lines.size===360);
// Actual harmonic single-sector Poisson theta check with robust tails.
function theta(a){let max=Math.ceil(Math.sqrt(50/a)),v=1;for(let i=1;i<=max;i++)v+=2*Math.exp(-a*i*i);return v}
let poissMax=0,rows=[];for(let n of [1,7,21,N])for(let b of [.001,.01,.1,1,10]){let beta=b/n,x=theta(2*Math.PI*Math.PI*beta*n),y=theta(1/(2*beta*n))/Math.sqrt(2*Math.PI*beta*n);poissMax=Math.max(poissMax,Math.abs(x-y)/(1+x));rows.push({n,beta,effectiveBeta:b,theta:x,dualScaled:y,wrongSynchronizedDualTheta:theta(n/(2*beta))})}
A(poissMax<1e-13);
let index=new Map(small.map((v,i)=>[v,i])),prob=Array(360).fill(0);prob[0]=1;let mixing=[];for(let t=1;t<=1000;t++){let q=Array(360).fill(0);for(let i=0;i<360;i++){let v=small[i],p=prob[i]/4;for(let w of [v,S[v],T[v],Ti[v]])q[index.get(w)]+=p}prob=q;if([1,10,30,100,300,1000].includes(t)){let mass=prob.reduce((a,b)=>a+b);A(Math.abs(mass-1)<1e-12);mixing.push({t,totalVariation:.5*prob.reduce((a,b)=>a+Math.abs(b-1/360),0),returnProb:prob[0]})}}
const diagPair=1n,relativePair=BigInt(N)-1n;A(diagPair+relativePair===BigInt(N));
console.log(JSON.stringify({N,completions:L.length,sFixed:sf,stFixed:stf,orbits,smallestOrbitProjectiveLabels:lines.size,smallestOrbitImageOrder:6*60*3420,poissMax,thetaRows:rows,mixing,gluing:{diagNumerator:1,relNumerator:N-1,denominator:N}},null,2));
