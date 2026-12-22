console.log(JSON.stringify((()=>{
// Queue-count locking and a supplied matter-dependent internal refinement.
// Exhaust all schedules with bounded communication rounds and local internal ticks.
// For a connected ring, communication counts differ by at most graph distance.
let states=0,edges=0,merges=0,maxDiff=0;
for(const L of [[1,2,3],[2,3,2,1],[1,3,2,2,1]]){
 const n=L.length,limit=3;
 const init=Array(n).fill(0),seen=new Set([init.join()]),queue=[init];
 for(let s of queue){
  states++;const c=s.map((x,i)=>Math.floor(x/L[i])),p=s.map((x,i)=>x%L[i]);
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){let d=Math.min((i-j+n)%n,(j-i+n)%n);if(Math.abs(c[i]-c[j])>d)throw Error('communication lock');maxDiff=Math.max(maxDiff,Math.abs(c[i]-c[j]));}
  for(let i=0;i<n;i++){
    if(c[i]===limit)continue;
    const ok=p[i]<L[i]-1||(c[(i+n-1)%n]>=c[i]&&c[(i+1)%n]>=c[i]);
    if(!ok)continue;let y=s.slice();y[i]++;edges++;let key=y.join();
    if(seen.has(key))merges++;else{seen.add(key);queue.push(y);}
  }
 }
 if(!seen.has(L.map(x=>limit*x).join()))throw Error('no synchronous completion');
}
return {states,edges,merges,maxDiff};
})(),null,2));
