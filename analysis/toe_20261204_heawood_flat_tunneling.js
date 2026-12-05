// Standalone Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),wt=x=>{let n=0;for(;x;x&=x-1)n++;return n},assert=(x,s)=>{if(!x)throw Error(s||"assertion")},count=(a,k)=>a[k]=(a[k]||0)+1;
 const flat=[0,1713,3060,3426,4524,5993,6725,7335,9048,9658,10390,11859,12957,13323,14670,16383],S=new Set(flat),weights={},dist={};
 for(let x of flat){count(weights,wt(x));for(let y of flat)if(x<y)count(dist,wt(x^y))}
 const linear=flat.every(x=>flat.every(y=>S.has(x^y)));
 const t=[0,6,4],lab=R(21).map(i=>[Math.floor(i/3),i%3]),L=(m,d)=>(m+t[d])%7,ix=(m,d)=>3*((m%7+7)%7)+d;
 const P=lab.map(([m,d])=>ix(m,(d+1)%3)),Q=lab.map(([m,d])=>ix(L(m,d)-t[(d+1)%3],(d+1)%3)),inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 function genus(bits){let p=P.map((x,i)=>(bits>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(bits>>(7+L(...lab[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),f=0;
  for(let i=0;i<21;i++)if(!seen[i]){let j=i;while(!seen[j]){seen[j]=1;j=c[j]}f++}return (9-f)/2}
 const gs=R(16384).map(genus);assert(flat.every(x=>gs[x]===1)&&gs.filter(x=>x===1).length===16);
 // exact shortest monotone bit paths between flat geometry masks; denominator weight for each virtual genus.
 let pathStats={},examples=[];
 for(let a of flat)for(let b of flat)if(a<b){
  let diff=a^b,k=wt(diff),dp=new Map([[0,[1,1,1]]]); // count all shortest paths, genus<=2, weighted resolvent sum with unit genus gap
  for(let i=1;i<=k;i++)for(let s=diff;s;s=(s-1)&diff)if(wt(s)===i){
   let val=[0,0,0];for(let c=s;c;c&=c-1){let bit=c&-c,p=dp.get(s^bit);val=val.map((x,j)=>x+p[j])}
   let g=gs[a^s];if(i<k){if(g===1){val[2]=0}else val[2]/=(g-1);if(g>2)val[1]=0}
   dp.set(s,val)
  }
  let v=dp.get(diff),key=`${k}:${v[1]}:${v[2].toFixed(9)}`;count(pathStats,key);if(examples.length<4)examples.push({a,b,k,paths:v})
 }
 // complement pairs give same face checks; distinct flat code spaces orthogonal complement in cycle space
 let quotient=flat.filter(x=>x<8192);let qdist={};for(let a of quotient)for(let b of quotient)if(a<b)count(qdist,Math.min(wt(a^b),14-wt(a^b)));
 return {linear,weights,pair_distances:dist,quotient_distances:qdist,pathStats,examples,scope:"Genus-only orientation energy with unit gap, shortest monotone paths. Weighted sums are selected irreducible paths, not full high-order effective Hamiltonian when other flat states intervene."}
}
console.log(JSON.stringify(run(),null,2));
