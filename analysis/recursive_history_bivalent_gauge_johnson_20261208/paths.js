function paths(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let out=[];
for(let L of [2,4,6,8]){
let V=L**3,coord=i=>[i%L,Math.floor(i/L)%L,Math.floor(i/(L*L))],shift=(i,d)=>{let p=coord(i);p[d]=(p[d]+1)%L;return p[0]+L*p[1]+L*L*p[2]},faces=[];for(let i=0;i<V;i++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)faces.push([3*i+a,3*shift(i,a)+b,3*shift(i,b)+a,3*i+b]);let inc=R(3*V).map(()=>[]);faces.forEach((f,i)=>f.forEach(j=>inc[j].push(i)));let near=faces.map(f=>[...new Set(f.flatMap(e=>inc[e]))]),C=R(3*V).map(j=>{let d=j%3,x=coord(Math.floor(j/3))[0],a=Math.cos(2*Math.PI*x/L)/(2*Math.sqrt(V)),b=Math.sin(2*Math.PI*x/L)/(2*Math.sqrt(V));return d===1?[a,b,0,0]:d===2?[0,0,a,b]:[0,0,0,0]}),M=faces.length;
let reps=[];for(let rep=0;rep<2;rep++){let seed=(92771+L*935+rep*8741)>>>0,rand=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return ((seed>>>0)+.5)/4294967296},E=Int8Array.from(R(3*V),j=>{let p=coord(Math.floor(j/3)),d=j%3;return (p[(d+1)%3]+p[(d+2)%3]+rep)%2?-1:1}),fl=f=>{let [a,b,c,d]=f;return E[a]===E[b]&&E[c]===E[d]&&E[a]===-E[c]},degree=sum(faces.map(f=>+fl(f))),O=R(4).map(m=>sum(R(3*V).map(j=>E[j]*C[j][m]))),flips=0;
function step(){let i=Math.floor(rand()*M),f=faces[i];if(!fl(f))return;for(let j of near[i])degree-=+fl(faces[j]);for(let e of f){for(let m=0;m<4;m++)O[m]-=2*E[e]*C[e][m];E[e]*=-1}for(let j of near[i])degree+=+fl(faces[j]);flips++}
for(let j=0;j<800*M;j++)step();
let specs=[{beta:0,tau:.25},{beta:0,tau:.5},{beta:0,tau:1},{beta:.5,tau:.25},{beta:.5,tau:.5},{beta:.5,tau:1},{beta:1,tau:.5},{beta:1,tau:1}],times=[0,.25,.5,.75,1,1.25,1.5,2,2.5,3],samples=R(specs.length).map(()=>[]);
for(let trial=0;trial<1000;trial++){for(let j=0;j<3*M;j++)step();let vals=[O.slice()],integrals=[0],t=0,integ=0,next=-Math.log(rand())/M;for(let stop of times.slice(1)){while(next<stop){integ+=(next-t)*degree;t=next;step();next=t-Math.log(rand())/M}integ+=(stop-t)*degree;t=stop;vals.push(O.slice());integrals.push(integ)}
for(let i of R(specs.length)){let {beta,tau}=specs[i],u=vals[times.indexOf(beta)],v=vals[times.indexOf(beta+tau)],a=integrals[times.indexOf(2*beta+tau)],dot=(u,v)=>sum(u.map((x,j)=>x*v[j]));samples[i].push({num:dot(u,v)/2,n1:dot(u,u)/2,n2:dot(v,v)/2,a})}}
assert(degree===sum(faces.map(f=>+fl(f))));let err=Math.max(...R(4).map(m=>Math.abs(O[m]-sum(R(3*V).map(j=>E[j]*C[j][m])))));assert(err<1e-8);
let results=specs.flatMap((s,i)=>[1,.95,.9,.5].map(v=>{let z=samples[i],max=Math.max(...z.map(x=>(1-v)*x.a)),w=z.map(x=>Math.exp((1-v)*x.a-max)),W=sum(w),av=k=>sum(z.map((x,j)=>x[k]*w[j]))/W,c=av("num")/Math.sqrt(av("n1")*av("n2")),ess=W*W/sum(w.map(x=>x*x));return {...s,v,c,effective:c>0?-Math.log(c)/s.tau:null,ess,structure:av("n1")}}));reps.push({rep,flips,incrementalResidual:err,results})}
out.push({L,k:2*Math.sin(Math.PI/L),samplesPerReplica:1000,replicas:reps})}
return out
}
console.log(JSON.stringify(paths(),null,2));
