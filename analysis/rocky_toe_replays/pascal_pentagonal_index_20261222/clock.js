// Node.js: node clock.js
const run = ()=> {
const mod=x=>(x%3+3)%3, assert=(x,m)=>{if(!x)throw Error(m)};
const links=[[0,2],[2,1],[0,3],[3,1],[0,4],[4,1]];
const dv=(e,i)=>mod(links.reduce((s,[a,b],j)=>s+(+(a===i)-+(b===i))*e[j],0));
let B=[],mp=new Map, count=0; for(let u=0;u<729;u++){let e=links.map((_,j)=>Math.floor(u/3**j)%3);for(let x=0;x<5;x++)if(e.length&&Array.from({length:5},(_,i)=>dv(e,i)===mod(+(i===x)-+(i===0))).every(Boolean)){count++;for(let g=0;g<2;g++){mp.set([x,g,...e].join(),B.length);B.push([x,g,e])}}}
const n=B.length,zero=()=>Array.from({length:n},()=>Array(n).fill(0)), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),column=(a,i)=>a.map(r=>r[i]), mv=(A,x)=>A.map(r=>dot(r,x)); const cycles=[[1,1,2,2,0,0],[1,1,0,0,2,2]];
let G=zero(),W=zero(),P=zero(),checks=0;
const idx=(x,g,e)=>{let z=mp.get([x,g,...e].join());assert(z!==undefined,"Gauss");return z};
for(let i=0;i<n;i++){let [x,g,e]=B[i];G[i][i]=2*g-1; for(let k=0;k<2;k++) for(let d of [-1,1]) {let j=idx(x,g,e.map((v,l)=>mod(v+d*cycles[k][l]))); W[j][i]+=(1-2*k)/2;P[j][i]+=1/2;checks++}}
function diag(A){let Q=zero();for(let i=0;i<n;i++)Q[i][i]=1; for(let it=0;it<70;it++){let mx=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let d=A[p][q];mx=Math.max(mx,Math.abs(d));if(Math.abs(d)<1e-14)continue;let z=(A[q][q]-A[p][p])/(2*d),t=(z>=0?1:-1)/(Math.abs(z)+Math.hypot(1,z)),c=1/Math.hypot(1,t),s=t*c;A[p][p]-=t*d;A[q][q]+=t*d;A[p][q]=A[q][p]=0;for(let k=0;k<n;k++){if(k!==p&&k!==q){let a=A[k][p],b=A[k][q];A[k][p]=A[p][k]=c*a-s*b;A[k][q]=A[q][k]=s*a+c*b}let a=Q[k][p],b=Q[k][q];Q[k][p]=c*a-s*b;Q[k][q]=s*a+c*b}}if(mx<1e-13)break}return Array.from({length:n},(_,i)=>[A[i][i],column(Q,i)]).sort((a,b)=>a[0]-b[0])}
function solve(U,lam,gated){let H=zero();for(let i=0;i<n;i++){let [x,g,e]=B[i];H[i][i]=U/2*e.filter(Boolean).length; H[idx(x,1-g,e)][i]=-lam;for(let l=0;l<6;l++){let [a,b]=links[l];if(x!==a&&x!==b)continue;let ep=e.slice();ep[l]=mod(ep[l]+(x===a?-1:1));let band=l>>1;H[idx(x===a?b:a,g,ep)][i]=-((gated&&band===g+1)?1.5:0.7);checks++}for(let j=0;j<n;j++)H[j][i]-=.17*P[j][i]}
for(let i=0;i<n;i++)for(let j=0;j<n;j++)assert(H[i][j]===H[j][i],"hermitian");
const o=diag(H.map(r=>r.slice())),[e0,v]=o[0],gv=mv(G,v),wv=mv(W,v), rem=mv(H,v).map((x,i)=>x-e0*v[i]);let rows=o.slice(1).map(([e,w])=>{let a=dot(w,gv),b=dot(w,wv);return [e-e0,a*a,b*b,a*b]});let gw=dot(gv,wv)-dot(v,gv)*dot(v,wv);assert(Math.abs(rows.reduce((s,r)=>s+r[3],0)-gw)<1e-10,"sum");
return {U,lam,gated,groundResidual:Math.sqrt(dot(rem,rem)),cross:gw,top:rows.sort((a,b)=>Math.abs(b[3])-Math.abs(a[3])).slice(0,2),WilsonTotal:dot(wv,wv)-dot(v,wv)**2}}
const out=[solve(.6,.28,false),solve(.6,.28,true),solve(.6,.65,true),solve(1.3,.28,true)];assert(Math.abs(out[0].cross)<1e-12&&Math.abs(out[1].cross)>.01,"reciprocity");
return {count,n,checks,out};
};
console.log(JSON.stringify(run(),null,2));
