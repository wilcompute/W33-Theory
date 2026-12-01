const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=x=>x.reduce((a,b)=>a+b,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},W=C.weights;
let P=[10,11].map(k=>new Set(C.triples.filter(x=>x.t.includes(k)).flatMap(x=>x.t.filter(j=>j!==k)))),p=I(27).map(i=>+P[0].has(i)+ +P[1].has(i));
const G=[I(27).map(()=>1),...I(6).map(j=>W.map(w=>j<5?w[j]/2:sum(w.slice(5))/(2*Math.sqrt(3))))];
function solve(A,b){let n=b.length,M=A.map((r,i)=>[...r,b[i]]);for(let i=0;i<n;i++){let k=i;for(let j=i+1;j<n;j++)if(Math.abs(M[j][i])>Math.abs(M[k][i]))k=j;[M[i],M[k]]=[M[k],M[i]];let d=M[i][i];ok(Math.abs(d)>1e-12,"inverse");M[i]=M[i].map(x=>x/d);for(let j=0;j<n;j++)if(i!==j){let d=M[j][i];M[j]=M[j].map((v,k)=>v-d*M[i][k])}}return M.map(r=>r[n])}
function energy(a,l,restricted){let h=W.map(w=>dot(w.slice(0,5),a)/2),b=h.map(x=>x*x),D=p.map(x=>1/(1+l*x)),u=b.map((x,i)=>x*D[i]);if(restricted){let gram=G.map(g=>G.map(k=>sum(g.map((v,i)=>v*k[i]*D[i])))),lag=solve(gram,G.map(g=>dot(g,u)));u=u.map((x,i)=>x-D[i]*sum(G.map((g,j)=>g[i]*lag[j])));ok(Math.max(...G.map(g=>Math.abs(dot(g,u))))<1e-10,"650 orthogonal")}
return -dot(b,u)}
let pat=[{name:"3+2",a:[2,2,2,-3,-3].map(x=>x/Math.sqrt(30))},{name:"4+1",a:[1,1,1,1,-4].map(x=>x/Math.sqrt(20))},{name:"2+1+2",a:[-.5,-.5,0,.5,.5]}];let seed=1234;function rnd(){seed=(1664525*seed+1013904223)>>>0;return seed/2**32}
let rows=[];for(let l of [0,.01,.1,.5,1,2,4,10,100])for(let restricted of [false,true]){let v=pat.map(x=>({name:x.name,q:sum(x.a.map(y=>y**4)),E:energy(x.a,l,restricted)})),slope=(v[1].E-v[0].E)/(v[1].q-v[0].q),base=v[0].E-slope*v[0].q,err=0;for(let k=0;k<100;k++){let a=I(5).map(()=>rnd()-.5),m=sum(a)/5;a=a.map(x=>x-m);let n=Math.sqrt(dot(a,a));a=a.map(x=>x/n);err=Math.max(err,Math.abs(energy(a,l,restricted)-base-slope*sum(a.map(x=>x**4))))}ok(err<1e-10,"quartic");rows.push({l,restricted,base,slope,err,patterns:v})}
const CA=12,T27=3,C27=26/3,T650=150,C650=18;function beta(fields){let b0=11*CA/3,b1=34*CA*CA/3;for(let {kind,T,C,n} of fields){if(kind==="W"){b0-=n*2*T/3;b1-=n*(10*CA/3+2*C)*T}else{let f=kind==="R"?.5:1;b0-=n*f*T/3;b1-=n*f*(2*CA/3+4*C)*T}}return {b0,b1,alphaStar:b1<0?-4*Math.PI*b0/b1:null}}
let base=[{kind:"C",T:T27,C:C27,n:2},{kind:"R",T:12,C:12,n:1},{kind:"W",T:T27,C:C27,n:3}];return {rows,beta:{base:beta(base),only650:beta([...base,{kind:"R",T:T650,C:C650,n:1}]),full729:beta([...base,{kind:"R",T:T650,C:C650,n:1},{kind:"R",T:12,C:12,n:1}])}}
}
console.log(JSON.stringify(run(C),null,2));
