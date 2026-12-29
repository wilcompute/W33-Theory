function run(){
const N=64,n=4,ell=4,T=n+ell+1,end=T+2,p=1/(1+Math.exp(1));
const rng=s=>()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/2**32};
function update(s,i,a,mode){
 const idx=j=>(j+N)%N,prev=idx(i-1),next=idx(i+1),active=j=>s.x[j]>=0;
 const busy=j=>{if(s.c[j]>0&&s.c[j]<end)return true;for(let h of [idx(j-1),idx(j+1)])if(s.c[h]>0&&s.c[h]<end&&idx(h+s.d[h])===j)return true;return false;};
 let c=s.c[i],d=s.d[i],j=idx(i+d);
 if(a<2){let dir=a===0?-1:1,h=idx(i+dir);if(c===0&&!active(i)&&active(h)&&!busy(i)&&!busy(h)){s.c[i]=1;s.d[i]=dir;return true;}if(c===1&&d===dir){s.c[i]=0;s.d[i]=0;return true;}return false;}
 function gate(t){let gene=s.x[j],key=gene===0||mode==='same'?0:s.k[i]+gene-1,r=(s.R[i]-key+n)%n;
 if(t<n){if(s.L[i]===0&&r===0&&s.b[i][t]){s.L[i]=1;r=t;s.b[i][t]=0;}else if(s.L[i]===1&&r===t&&!s.b[i][t]){s.L[i]=0;r=0;s.b[i][t]=1;}s.R[i]=(r+key)%n;}
 else if(t<n+ell){if(s.L[i])s.g[i]^=s.g[j]&(1<<(t-n));}
 else {if(s.x[i]<0&&s.L[i]){s.x[i]=gene;s.L[i]=0;}else if(s.x[i]===gene&&!s.L[i]){s.x[i]=-1;s.L[i]=1;}}}
 if(a===2&&c>=1&&c<end){if(c<=T)gate(c-1);s.c[i]++;return true;}
 if(a===3&&c>=2){if(c===end&&(!active(j)||busy(i)||busy(j)))return false;if(c<=T+1)gate(c-2);s.c[i]--;return true;}
 return false;
}
const out={},raw={};for(let mode of ['aligned','shifted','mixed','same']){
let all=[];for(let seed=1;seed<=40;seed++){
let r=rng(seed),k=Array.from({length:N},()=>Math.floor(r()*n)),noise=Array.from({length:N},()=>Math.floor(r()*n)),s={k,R:k.map((a,i)=>mode==='mixed'?noise[i]:(a+(mode==='shifted'?1:0))%n),b:Array.from({length:N},()=>Array.from({length:n},()=>+(r()<p))),x:Array(N).fill(-1),g:Array(N).fill(0),L:Array(N).fill(0),c:Array(N).fill(0),d:Array(N).fill(0)},pos=Array.from({length:N},(_,i)=>i);for(let i=N-1;i>0;i--){let j=Math.floor(r()*(i+1));[pos[i],pos[j]]=[pos[j],pos[i]];}for(let i=0;i<12;i++){let j=pos[i];s.x[j]=Math.floor(i/4);s.g[j]=s.x[j]+4*(i%4);}
let serial=()=>JSON.stringify(s),initial=serial(),energy=()=>s.x.filter(v=>v>=0).length+s.L.reduce((x,y)=>x+y,0)+s.b.flat().reduce((x,y)=>x+y,0),E=energy(),ops=[],rows=[];
function sum(){let a=[0,0,0];for(let j=0;j<N;j++)if(s.x[j]>=0){if((s.g[j]&3)!==s.x[j])throw Error('inherit');a[s.x[j]]++;}return [...a,s.L.reduce((x,y)=>x+y,0),s.b.flat().reduce((x,y)=>x+y,0),s.c.filter(c=>c===end).length];}
for(let sweep=0;sweep<=4000;sweep++){
if([0,50,200,1000,4000].includes(sweep))rows.push(sum());if(energy()!==E)throw Error('E');if(sweep===4000)break;
for(let e=0;e<N;e++){let i=Math.floor(r()*N),a=Math.floor(r()*4);if(update(s,i,a,mode))ops.push([i,a]);}
}for(let [i,a] of ops.reverse())if(!update(s,i,a<2?a:5-a,mode))throw Error('inverse disabled');
if(serial()!==initial)throw Error('inverse mismatch');all.push(rows);
}raw[mode]=all;out[mode]=[0,50,200,1000,4000].map((t,i)=>({t,mean:Array.from({length:6},(_,j)=>all.reduce((x,r)=>x+r[i][j],0)/all.length)}));}
return {out,raw};
}
function quantum(){
let out=[];for(let arms of [1,2]){let L=11,N=arms===1?L+1:2*L+1,root=arms===1?0:L,ends=arms===1?[L]:[0,N-1],rows=[],best={t:0,p:0};
function amp(i,t){let re=0,im=0;for(let m=1;m<=N;m++){let th=Math.PI*m/(N+1),w=2/(N+1)*Math.sin((i+1)*th)*Math.sin((root+1)*th),phase=2*Math.cos(th)*t;re+=w*Math.cos(phase);im-=w*Math.sin(phase);}return re*re+im*im;}
for(let z=0;z<=10000;z++){let t=z/100,p=ends.reduce((s,i)=>s+amp(i,t),0);if(p>best.p)best={t,p};if(z%1000===0)rows.push({t,p,norm:Array.from({length:N},(_,i)=>amp(i,t)).reduce((a,b)=>a+b,0)});}
let average=ends.reduce((s,i)=>s+Array.from({length:N},(_,m)=>{let th=Math.PI*(m+1)/(N+1);return (2/(N+1)*Math.sin((i+1)*th)*Math.sin((root+1)*th))**2;}).reduce((a,b)=>a+b,0),0);
out.push({arms,N,L,best,average,rows});}return out;}
console.log(JSON.stringify({population:run(),quantum:quantum()},null,2));
