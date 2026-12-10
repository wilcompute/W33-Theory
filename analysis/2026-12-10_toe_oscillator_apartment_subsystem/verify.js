"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sum=a=>a.reduce((s,x)=>s+x,0);
function osc(D,q){let W=Math.sqrt(q*(1-q/4)),theta=2*Math.asin(Math.sqrt(q)/2);
function apply(v,alpha,sg){let [r,i]=v,steps=Math.ceil(Math.abs(alpha)*D/1.5),t=alpha/steps;for(let s=0;s<steps;s++){let ar=r.slice(),ai=i.slice(),br=r.slice(),bi=i.slice();for(let k=1;k<=24;k++){let cr=new Float64Array(D),ci=new Float64Array(D);for(let j=0;j<D;j++){let rr=(j+.5)*br[j],ii=(j+.5)*bi[j];if(j>=2){let c=sg*Math.sqrt(j*(j-1))/2;rr+=c*br[j-2];ii+=c*bi[j-2]}if(j+2<D){let c=sg*Math.sqrt((j+1)*(j+2))/2;rr+=c*br[j+2];ii+=c*bi[j+2]}cr[j]=t*ii/k;ci[j]=-t*rr/k;ar[j]+=cr[j];ai[j]+=ci[j]}br=cr;bi=ci}r=ar;i=ai}return [r,i]}
let vec=n=>[Float64Array.from({length:D},(_,j)=>+(j===n)),new Float64Array(D)],u=vec(0),v=vec(1),rows=[];
for(let n=1;n<=20;n++){for(let f of [[q/(4*W),1],[W/2,-1],[q/(4*W),1]]){u=apply(u,...f);v=apply(v,...f)}if([1,5,20].includes(n)){let re=0,im=0;for(let j=0;j<D;j++){let rr=0,ii=0;if(j){rr+=Math.sqrt(j/2)*v[0][j-1];ii+=Math.sqrt(j/2)*v[1][j-1]}if(j+1<D){rr+=Math.sqrt((j+1)/2)*v[0][j+1];ii+=Math.sqrt((j+1)/2)*v[1][j+1]}re+=u[0][j]*rr+u[1][j]*ii;im+=u[0][j]*ii-u[1][j]*rr}let c=Math.SQRT2*im,target=-Math.sin(n*theta);rows.push({n,commutatorImag:c,target,error:Math.abs(c-target),vacuumLeakage:1-u[0][0]**2-u[1][0]**2,normError:Math.abs(sum(Array.from(u[0],(x,j)=>x*x+u[1][j]**2))-1)})}}return {D,q,rows}}
let oscillator=[];for(let q of [.25,2,8/3])for(let D of [8,16,32,64])oscillator.push(osc(D,q));
let G=Array.from({length:12},(_,i)=>{let x=0b101011100011<<i;return x|((pop(x)%2)<<23)}); // polynomial x11+x9+x7+x6+x5+x+1 = 0xAE3
function words(g){return Array.from({length:1<<g.length},(_,m)=>g.reduce((x,y,i)=>x^((m>>i&1)?y:0),0))}
let W=words(G),hist={};for(let x of W)hist[pop(x)]=(hist[pop(x)]||0)+1;ck(hist[8]===759&&hist[12]===2576&&hist[16]===759&&hist[24]===1,"Golay");
let sys=G.slice();for(let i=0;i<12;i++){let j=sys.findIndex((x,k)=>k>=i&&(x>>i&1));ck(j>=0,"sys");[sys[i],sys[j]]=[sys[j],sys[i]];for(let k=0;k<12;k++)if(k!==i&&(sys[k]>>i&1))sys[k]^=sys[i]}
let cols=Array.from({length:24},(_,i)=>sys.reduce((x,y,j)=>x|((y>>i&1)<<j),0));
function make(M){return cols.map(c=>{let x=M.reduce((a,b,i)=>a^((c>>i&1)?b:0),0);return cols.reduce((a,b,i)=>a|((pop(x&b)%2)<<i),0)})}
let M=Array.from({length:12},(_,i)=>1<<i),best=make(M),bestM=M.slice(),cost=best.reduce((s,x)=>s+pop(x),0),initial=cost,seed=18421;
let rng=()=>seed=(Math.imul(seed,1664525)+1013904223)>>>0;for(let restart=0;restart<20;restart++){M=bestM.slice();let cur=best.reduce((s,x)=>s+pop(x),0);for(let it=0;it<4000;it++){let a=rng()%12,b=rng()%12;if(a===b)continue;M[a]^=M[b];let A=make(M),n=sum(A.map(pop)),temp=2*(1-it/4000)+.05;if(n<=cur||rng()/2**32<Math.exp((cur-n)/temp)){cur=n;if(n<cost){cost=n;best=A;bestM=M.slice()}}else M[a]^=M[b]}}
function rank(rows){let p=Array(24).fill(0),r=0;for(let x of rows)while(x){let k=31-Math.clz32(x);if(p[k])x^=p[k];else{p[k]=x;r++;break}}return r}
let bc=Array.from({length:24},(_,i)=>best.reduce((s,x,j)=>s|((x>>i&1)<<j),0));ck(rank(best)===12&&rank(bc)===12&&[...best,...bc].every(x=>W.includes(x)),"code");
let geometry=[];function tr(L,shift){let c=shift.map(s=>Array.from({length:L},(_,i)=>2*Math.cos(2*Math.PI*(i+s/2)/L))),s=0;for(let x of c[0])for(let y of c[1])for(let z of c[2])s+=Math.sqrt(Math.max(0,6-x-y-z));return s/L**3}
let bulk1=tr(128,[0,0,0]),bulk2=tr(256,[0,0,0]),bulk=(256*bulk2-16*bulk1)/240; // corrected below via standard Richardson ratio16
bulk=(16*bulk2-bulk1)/15;
for(let L of [8,12,16,24,32,48,64]){let sc=tr(L,[0,0,0]),fcc=(sc+tr(L,[1,1,1]))/2,bcc=(sc+3*tr(L,[1,1,0]))/4;geometry.push({L,SC:Math.PI**2*L**4*(bulk-sc),FCC:Math.PI**2*(2*L**3)**(4/3)*(bulk-fcc),BCC:Math.PI**2*(4*L**3)**(4/3)*(bulk-bcc)})}
let invariant=[];for(let a=1;a<8;a++){let b=[a&1,a>>1&1,a>>2&1];if(b.every(x=>x===b[0]))invariant.push(a)}ck(invariant.join()==="7","index two");
return {oscillator,golay:{hist,initial,optimized:cost,rows:best,transform:bestM,rank:rank(best),d:8,gaugeQubits:cost-36,stabilizers:24,lowerBound:192},geometry:{bulk,rows:geometry,invariantIndex2:invariant},susy:{bE:36-3*7-12,bFamilyMinN:14,bExceptionalMaxN:7}};
}
console.log(JSON.stringify(verify(),null,2));
