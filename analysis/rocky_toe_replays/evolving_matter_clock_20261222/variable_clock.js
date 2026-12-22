console.log(JSON.stringify((()=>{
const clone=x=>JSON.parse(JSON.stringify(x));let forward=0,merges=0,backward=0,short=0,long=0;
for(let n=3;n<=5;n++)for(let seed=0;seed<12;seed++){
const init={t:Array(n).fill(0),ph:Array(n).fill(0),mem:Array(n).fill(null),m:Array.from({length:n},(_,i)=>(seed+i*i)%3),p:Array.from({length:n},(_,i)=>[[[0,(seed+i)%3]],[[0,((seed/3|0)+i)%3]]])};
const key=s=>s.t.join()+":"+s.ph.join();
const q=(s,i)=>[[s.p[(i+n-1)%n][1],s.p[(i+1)%n][0]],[s.p[i][0],s.p[i][1]]];
const pred=a=>a.reduce((x,y)=>x+y)%3===1;
const swap=(a,i,j)=>{[a[i],a[j]]=[a[j],a[i]];};
const finish=(s,i,a,O)=>{++s.t[i];for(let j=0;j<2;j++)O[j].push([s.t[i],a[j]]);s.m[i]=a[2];s.mem[i]=null;s.ph[i]=0;};
const f=(s,i)=>{
 let [I,O]=q(s,i),ph=s.ph[i];
 if(ph===0){if(s.t[i]>=2||I.some(r=>!r.length||r[0][0]!==s.t[i])||O.some(r=>r.length===2))return false;
 let a=[I[0].shift()[1],I[1].shift()[1],s.m[i]];
 if(!pred(a)){finish(s,i,a,O);short++;}else{s.mem[i]=a;s.m[i]=null;s.ph[i]=1;long++;}
 }else if(ph===1){swap(s.mem[i],0,2);s.ph[i]=2;}
 else{swap(s.mem[i],0,1);finish(s,i,s.mem[i],O);}
 return true;
};
const g=(s,i)=>{
 let [I,O]=q(s,i),ph=s.ph[i];
 const unreserve=a=>{for(let j=0;j<2;j++)I[j].unshift([s.t[i],a[j]]);s.m[i]=a[2];s.mem[i]=null;s.ph[i]=0;};
 if(ph===1)unreserve(s.mem[i]);else if(ph===2){swap(s.mem[i],0,2);s.ph[i]=1;}else{
 if(s.t[i]===0||O.some(r=>!r.length||r.at(-1)[0]!==s.t[i]))return false;
 let a=[O[0].pop()[1],O[1].pop()[1],s.m[i]];--s.t[i];
 if(!pred(a))unreserve(a);else{swap(a,0,1);s.ph[i]=2;s.m[i]=null;s.mem[i]=a;}
 }
 if([...I,...O].some(r=>r.length>2))throw Error("queue capacity");
 return true;
};
const seen=new Map([[key(init),init]]),todo=[init];
for(let s of todo)for(let i=0;i<n;i++){
 let y=clone(s);if(!f(y,i))continue;forward++;
 if(y.p.some(z=>z.some(r=>r.length>2)))throw Error("overflow");
 let z=clone(y);if(!g(z,i)||JSON.stringify(z)!==JSON.stringify(s))throw Error("inverse");
 let k=key(y);if(seen.has(k)){merges++;if(JSON.stringify(y)!==JSON.stringify(seen.get(k)))throw Error("schedule dependence");}
 else{seen.set(k,y);todo.push(y);}
}
for(let s of todo)for(let i=0;i<n;i++){let y=clone(s);if(g(y,i)){backward++;if(JSON.stringify(y)!==JSON.stringify(seen.get(key(y))))throw Error("noncanonical reverse");}}
}
return {forward,merges,backward,short,long};
})(),null,2));
