function run(){
const q=3,A=q,B=q+1,N=80,T=250;
function rng(seed){return ()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}}
function gate(x,key,i,j){let p=x[i],b=x[j];if(p<q)return;let fuel=p===A?0:key[j];if(b===fuel)x[j]=p;else if(b===p)x[j]=fuel;}
function step(x,k,jobs,rev=false){for(let h=0;h<jobs.length;h++){let [i,j]=jobs[rev?jobs.length-1-h:h];gate(x,k,i,j);}}
function count(x){return [x.filter(v=>v===A).length,x.filter(v=>v===B).length];}
const stats={};
for(const mode of ['correlated','mixed','anticorrelated','bothSame']){
 const data=[];for(let seed=1;seed<=128;seed++){
  const rand=rng(seed), key=Array.from({length:N},()=>Math.floor(q*rand())), indep=Array.from({length:N},()=>Math.floor(q*rand()));
  let x=key.map((a,i)=>mode==='correlated'?a:mode==='anticorrelated'?(a+1)%q:indep[i]);
  let pos=Array.from({length:N},(_,i)=>i);for(let i=N-1;i>0;i--){let j=Math.floor((i+1)*rand());[pos[i],pos[j]]=[pos[j],pos[i]];}
  for(let i=0;i<8;i++)x[pos[i]]=i<4?A:B;
  const initial=x.slice(),jobs=Array.from({length:T},()=>Array.from({length:N},()=>{let i=Math.floor(N*rand());let s=rand()<.5?1:-1;return [i,(i+s+N)%N];}));
  const k=mode==='bothSame'?Array(N).fill(0):key;
  let rows=[count(x)],wins=[0,0];
  for(let t=0;t<T;t++){step(x,k,jobs[t]);rows.push(count(x));} 
  for(let t=T-1;t>=0;t--)step(x,k,jobs[t],true);
  if(x.join()!==initial.join())throw Error('inverse');
  data.push(rows);
 }
 stats[mode]={};for(let t of [0,1,2,4,8,16,32,64,128,250]){let rows=data.map(x=>x[t]),m=[0,1].map(j=>rows.reduce((s,v)=>s+v[j],0)/rows.length), diff=rows.map(v=>v[1]-v[0]);let d=m[1]-m[0];stats[mode][t]={mean:m,diff:d,se:Math.sqrt(diff.reduce((s,v)=>s+(v-d)**2,0)/(diff.length*(diff.length-1))),wins:diff.filter(x=>x>0).length,losses:diff.filter(x=>x<0).length};}
}
return stats;
}
console.log(JSON.stringify(run(),null,2));
