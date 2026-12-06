const assert=require('node:assert/strict');
const r=(x,s)=>s>0?(5+Math.sqrt(25-4*x))/2:2*x/(5+Math.sqrt(25-4*x));
function descendants(level){
  let out=[];
  for(let m=1;m<=level;m++){
    if(m>1)out=out.flatMap(([x,w])=>x===6?[[r(x,1),w]]:[[r(x,-1),w],[r(x,1),w]]);
    if(m===1)out.push([2,1]);
    out.push([5,(3**(m-1)+3)/2]);
    if(m>=2)out.push([6,(3**m-3)/2]);
  }
  return out;
}
function graph(level) {
 const N=2**level, cells=[];
 function split(x,y,n){if(n===1){cells.push([[x,y],[x+1,y],[x,y+1]]);return;}
   const d=n/2;split(x,y,d);split(x+d,y,d);split(x,y+d,d);
 }
 split(0,0,N);const ids=new Map(), adj=[];
 function idx(v){const k=v.join(',');if(!ids.has(k)){ids.set(k,ids.size);adj.push(new Set());}return ids.get(k);}
 for(const c of cells){const a=c.map(idx);for(let i=0;i<3;i++){adj[a[i]].add(a[(i+1)%3]);adj[a[(i+1)%3]].add(a[i]);}}
 const bd=new Set([[0,0],[0,N],[N,0]].map(idx));
 const inside=adj.map((_,i)=>i).filter(i=>!bd.has(i));
 assert.equal(inside.length,(3**(level+1)-3)/2);
 const loc=new Map(inside.map((x,i)=>[x,i]));
 const nb=inside.map(i=>{assert.equal(adj[i].size,4);return [...adj[i]].filter(j=>!bd.has(j)).map(j=>loc.get(j));});
 return nb;
}
for(let level=1;level<=5;level++){
 const nb=graph(level), d=descendants(level), n=nb.length,kmax=8;
 assert.equal(d.reduce((a,p)=>a+p[1],0),n);
 let traces=Array(kmax+1).fill(0);
 for(let i=0;i<n;i++){let v=new Float64Array(n);v[i]=1;
   for(let k=1;k<=kmax;k++){v=v.map((x,j)=>nb[j].reduce((a,jj)=>a-v[jj],4*x));traces[k]+=v[i];}}
 for(let k=1;k<=kmax;k++){
   assert(Number.isSafeInteger(traces[k]));
   assert(Math.abs(d.reduce((a,[x,w])=>a+w*x**k,0)-traces[k])<1e-4);
 }
 console.log(JSON.stringify({level,n,traces:traces.slice(1)}));
}
const a=Math.log(3)/Math.log(5), b=Math.log(5), ko=2*Math.PI/b;
function phi(x) {for(let j=0;j<28;j++)x=r(x,-1);return x*5**28;}
const assertP = x=>assert(x);
const dmax=18;
let nu=[[5,1/9]],d=[[5,1/9],[6,1/3]];
for(let k=0;k<=dmax;k++){
    for(const [x,w] of d) nu.push([r(x,1),w/3]);
    if(k<dmax) d=d.flatMap(([x,w])=>x===6?[[r(x,1),w/3]]:[[r(x,-1),w/3],[r(x,1),w/3]]);
}
let c0=0, rr=0,ii=0;
for(const [x,w] of nu){const p=phi(x),wt=w*p**(-a),v=ko*Math.log(p);c0+=wt;rr+=wt*Math.cos(v);ii+=wt*Math.sin(v);}
const tail=(5/18)*(2/3)**(dmax+1)*phi(3)**(-a);
const MellinRatio=Math.sin(Math.PI*a)/Math.hypot(Math.sin(Math.PI*a),Math.sinh(Math.PI*ko));
assertP(Math.hypot(rr,ii)>100*tail);
assertP(phi(5)/phi(3)<Math.sqrt(5));
console.log(JSON.stringify({a,wLogPeriod:-1+2*a/3,phi3:phi(3),phi5:phi(5),c0,rr,ii,tail,MellinRatio,firstRelativeCosineAmplitude:2*MellinRatio*Math.hypot(rr,ii)/c0},null,2));
