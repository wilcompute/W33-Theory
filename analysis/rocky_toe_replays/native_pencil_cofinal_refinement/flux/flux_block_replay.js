function run(L,nmax,steps,seed,alpha=.075,mu=.02,lam=[1.83,1.795,1.70],pivot=true,lift=true,method="blocks",fast=true){
let U=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;};
let start=Date.now(), cpu=process.cpuUsage();let V=L**3,M=3*V,Q=[],id=(x,y,z)=>((x%L)*L+y%L)*L+z%L;
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=[x,y,z],p=[...v],q=[...v];p[i]++;q[j]++;Q.push([3*id(...v)+i,3*id(...p)+j,3*id(...q)+i,3*id(...v)+j]);}
const dep=Array.from({length:M},()=>[]);
for(let j=0;j<M;j++)for(const i of Q[j])dep[i].push(j);
const touched=Q.map(q=>[...new Set(q.flatMap(i=>dep[i]))]);
let live=false;const F=new Float64Array(M+1);
let G=Array.from({length:5},(_,k)=>Math.exp(-alpha*(2*k-4))),a=new Int8Array(M),weight=new Float64Array(2*M),stack=new Int32Array(nmax),undoRatio=new Float64Array(nmax);
let pivots=0,pivotTries=0,deep=0, waits=new Float64Array(nmax+1), alt=new Float64Array(nmax+1);let w=0,n=0,e=0,switches=0,roundtrips=0,wide=false,grow=0,prune=0;let counts=Array.from({length:3},()=>Array.from({length:4},()=>new Int32Array(nmax+1))); 
function act(j,reverse=false){if(j<0)return;let [l,m,n,o]=Q[j>>1],d=(j&1?-1:1)*(reverse?-1:1);e+=4+2*d*(a[l]+a[m]-a[n]-a[o]);a[l]+=d;a[m]+=d;a[n]-=d;a[o]-=d;
if(fast&&live)for(const k of touched[j>>1])reweight(k);
}
function reset(){live=false;a.fill(0);for(let x=0;x<L;x++)for(let k=0;k<w;k++)a[3*id(x,k,0)]=1;e=w*L;}
function local(j){
 let [l,m,n,o]=Q[j],p=a[l],q=a[m],r=a[n],s=a[o],x=p+q-r-s;
 let b=(p<1&&q<1&&r>-1&&s>-1)?G[4+x]:0,c=(p>-1&&q>-1&&r<1&&s<1)?G[4-x]:0;
 let delta=b+c-weight[2*j]-weight[2*j+1];
 weight[2*j]=b; weight[2*j+1]=c; return delta;
}
function reweight(j){
 let delta=local(j);
 if(delta!==0)for(let k=j+1;k<=M;k+=k&-k)F[k]+=delta;
}
function rate(){
 let t=M-mu*e;
 if(!fast){for(let j=0;j<M;j++){local(j);t+=weight[2*j]+weight[2*j+1];}return t;}
 if(!live){F.fill(0);weight.fill(0);for(let j=0;j<M;j++)reweight(j);live=true;}
 for(let j=M;j;j-=j&-j)t+=F[j];return t;
}
function draw(r){
 if(r<0)return -1;
 if(!fast){let j=0;for(;j<weight.length-1&&r>=weight[j];j++)r-=weight[j];return j;}
 let idx=0;
 for(let k=2**Math.floor(Math.log2(M));k;k=k>>1)if(idx+k<=M&&r>=F[idx+k]){r-=F[idx+k];idx+=k;}
 if(idx>=M)throw Error("Fenwick drift exceeded draw range");
 return 2*idx+(r>=weight[2*idx]?1:0);
}
function tag(){
let dest=Math.floor(3*U());if(dest===w)return;
if(!n){switches++;w=dest;reset();return;}
if(!pivot)return;pivotTries++;let old=w, oldE=e, saved=a;w=dest;a=new Int8Array(M);reset();
let valid=true;for(let i=0;i<n;i++){let j=stack[i];if(j<0){alt[i+1]=alt[i]+Math.log1p(-mu*e/M);continue;}
let [l,m,r,o]=Q[j>>1],d=j&1?-1:1;
if(a[l]*d===1||a[m]*d===1||a[r]*d===-1||a[o]*d===-1){valid=false;break;}
act(j);alt[i+1]=alt[i];}
let logA=alt[n]-waits[n]-alpha*((e-w*L)-(oldE-old*L))+n*Math.log(lam[old]/lam[dest]);
if(valid&&Math.log(U())<logA){[alt,waits]=[waits,alt];undoRatio.fill(0,0,n);pivots++;deep+=n>=nmax/2;switches++;}
else {w=old;e=oldE;a=saved; live=false;}}

const jump=method.startsWith("anchor")?Number(method.slice("anchor".length)):0;
const anchors=new Set([0,nmax,Math.floor(nmax/4),Math.floor(nmax/2),Math.floor(3*nmax/4)]);
if(jump){for(let i=0;i<nmax;i+=jump)anchors.add(i);}
const sorted=[...anchors].sort((a,b)=>a-b);
const bound=new Map(sorted.map((v,i)=>[v,[v-(sorted[i-1]??v-1), (sorted[i+1]??v+1)-v]]));
const Ks=["single","refresh"].includes(method)?[1]:method==="short"?[1,4,16]:[1,4,16,64];
const moves=Ks.map(k=>[k,0,0,0,0]);
let work=0,jumps={};
function fill(j){
  let dia=M-mu*e,t=rate(); work++;
  let m=draw(U()*t-dia);
  undoRatio[j]=t/M/lam[w];stack[j]=m;
  waits[j+1]=waits[j]+(m<0?Math.log1p(-mu*e/M):0);
  act(m);return Math.log(undoRatio[j]);
}
const backup=new Int32Array(nmax),buRatio=new Float64Array(nmax),buWait=new Float64Array(nmax+1);
let refreshTry=0,refreshAccept=0;
function refresh(k){if(n<k)return;refreshTry++;
 const begin=n-k; let logOld=0,logNew=0;
 for(let j=n-1;j>=begin;j--){
   backup[j]=stack[j];buWait[j+1]=waits[j+1];act(stack[j],true);
   if(!undoRatio[j]){undoRatio[j]=rate()/M/lam[w];work++;}
   buRatio[j]=undoRatio[j];logOld+=Math.log(undoRatio[j]);
 }
 for(let j=begin;j<n;j++)logNew+=fill(j);
 if(Math.log(U())<logNew-logOld){refreshAccept++;return;}
 for(let j=n-1;j>=begin;j--)act(stack[j],true);
 for(let j=begin;j<n;j++){
   stack[j]=backup[j];waits[j+1]=buWait[j+1];undoRatio[j]=buRatio[j];act(stack[j]);
 }
}
function up(k){if(n+k>nmax)return false;
  let A=0;for(let j=n;j<n+k;j++)A+=fill(j);
  if(Math.log(U())<A){n+=k;grow+=k;return true;}
  for(let j=n+k-1;j>=n;j--)act(stack[j],true);
  return false;
}
function down(k){if(n<k)return false;
  let A=0;
  for(let j=n-1;j>=n-k;j--){
    act(stack[j],true);
    if(!undoRatio[j]){undoRatio[j]=rate()/M/lam[w];work++;}
    A-=Math.log(undoRatio[j]);
  }
  if(Math.log(U())<A){n-=k;prune+=k;return true;}
  for(let j=n-k;j<n;j++)act(stack[j]);return false;
}
let dir=1;let burn=Math.floor(steps/10);
for(let i=0;i<steps;i++){
let u=U();
if(u<.1)tag();
else if(method==="refresh"&&u<.20)refresh([4,16,64][Math.floor(U()*3)]);
else {
 let v=U(), j=Ks.length===4?(v<.30?0:v<.50?1:v<.75?2:3):Math.floor(v*Ks.length);
 let d=lift?dir:((u<.55)?1:-1), k=Ks[j], col=d===1?1:3;
 moves[j][col]++;
 let size=jump?bound.get(n)[d===1?1:0]:k;
 let ok=d===1?up(size):down(size); const row=jumps[size]??=[0,0]; row[0]++;row[1]+=ok;
 if(ok)moves[j][col+1]++;
 else if(lift)dir=-dir;
}
if(i<burn)continue;if(n===nmax)wide=true;if(n===0&&wide){roundtrips++;wide=false;}
counts[w][Math.min(3,Math.floor(4*(i-burn)/(steps-burn)))][n]++;
}
let ans=[];for(let n of [...new Set([0,Math.floor(nmax/4),Math.floor(nmax/2),Math.floor(3*nmax/4),nmax])]){let C=counts.map(q=>q.map(b=>b[n])), totals=C.map(u=>u.reduce((x,y)=>x+y)),logR=totals.map((x,w)=>Math.log(x/totals[0])+n*Math.log(lam[w]/lam[0]));ans.push({n,totals,logR,blocks:C});}
return {L,nmax,steps,lambda:lam,pivot,lift,method,fast,anchorCount:jump?sorted.length:nmax+1,refreshTry,refreshAccept,pivotTries,pivots,deep,switches,roundtrips,grow,prune,moves,jumps,work,ans,ms:Date.now()-start,cpu:process.cpuUsage(cpu)};
}

const [L,steps,seed,method,lift,customN,impl]=process.argv.slice(2);
const cases={
2:[32,.075,[1.83,1.795,1.70]],
3:[102,.2,[1.755,1.75,1.73]],
4:[242,.227,[1.75,1.748,1.743]],
5:[474,.227,[1.75,1.748,1.743]],
};
const [N,a,lam]=cases[L];
console.log(JSON.stringify(run(+L,+customN||N,+steps,+seed,a,.02,lam,true,lift!=="rev",method,impl!=="global")));
