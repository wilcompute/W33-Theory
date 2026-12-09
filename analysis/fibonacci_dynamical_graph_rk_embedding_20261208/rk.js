// node rk.js > rk_results.json
function rk(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let out=[];for(let L of [2,4,6,8]){let V=L**3,coord=i=>[i%L,Math.floor(i/L)%L,Math.floor(i/(L*L))],shift=(i,d)=>{let p=coord(i);p[d]=(p[d]+1)%L;return p[0]+L*p[1]+L*L*p[2]},faces=[];for(let i=0;i<V;i++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)faces.push({e:[3*i+a,3*shift(i,a)+b,3*shift(i,b)+a,3*i+b],a,b});let cs=R(V).map(i=>Math.cos(2*Math.PI*coord(i)[0]/L)),sn=R(V).map(i=>Math.sin(2*Math.PI*coord(i)[0]/L)),results=[];
for(let rep=0;rep<3;rep++){let seed=(12345+L*935+rep*8741)>>>0,rand=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296},E=Int8Array.from(R(3*V),j=>{let p=coord(Math.floor(j/3)),d=j%3;return (p[(d+1)%3]+p[(d+2)%3]+rep)%2?-1:1}),flips=0,obs=[],mom=[];function fl(f){let [a,b,c,d]=f.e;return E[a]===E[b]&&E[c]===E[d]&&E[a]===-E[c]}function measure(){let re=0,im=0,fp=0;for(let i=0;i<V;i++){re+=.5*E[3*i+1]*cs[i];im+=.5*E[3*i+1]*sn[i]}for(let f of faces)if(f.a===0&&f.b===1&&fl(f))fp++;obs.push([re/Math.sqrt(V),im/Math.sqrt(V)]);mom.push(fp/V*2*Math.sin(Math.PI/L)**2)}
for(let sweep=0;sweep<3000;sweep++){for(let j=0;j<faces.length;j++){let f=faces[Math.floor(rand()*faces.length)];if(fl(f)){for(let e of f.e)E[e]*=-1;flips++}}if(sweep>=1000&&sweep%5===0)measure()}
for(let i=0;i<V;i++)assert(sum(R(3).map(d=>{let p=coord(i);p[d]=(p[d]+L-1)%L;let j=p[0]+L*p[1]+L*L*p[2];return E[3*i+d]-E[3*j+d]}))===0);
let re=sum(obs.map(x=>x[0]))/obs.length,im=sum(obs.map(x=>x[1]))/obs.length,variance=sum(obs.map(([x,y])=>(x-re)**2+(y-im)**2))/obs.length,num=sum(mom)/mom.length;assert(variance>0);results.push({rep,flips,samples:obs.length,variance,numerator:num,firstMoment:num/variance})}
out.push({L,vertices:V,linkCount:3*V,k:2*Math.sin(Math.PI/L),replicas:results,meanFirstMoment:sum(results.map(x=>x.firstMoment))/3,meanVariance:sum(results.map(x=>x.variance))/3})}
return out
}
console.log(JSON.stringify(rk(),null,2));
