// Node.js: node manyclock.js
const run=()=>{
const assert=(x,m)=>{if(!x)throw Error(m)}, Ax=(v,d)=>d===0?0:d===1?v[0]&1:(v[0]+v[1])&1;
const chi=(v,d)=>d===2?0:d===1?v[2]&1:(v[1]+v[2])&1;
let counts=[4,8,12].map(L=>{
let add=(v,d)=>v.map((a,i)=>(a+(i===d?1:0))%L), inv=v=>v.map(a=>(L-a)%L), n=0,checks=0,negate=0;
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)for(let d=0;d<3;d++)for(let r=0;r<2;r++){
 let v=[x,y,z],w=add(v,d),q=r^Ax(v,d);n++;
 for(let t=0;t<3;t++){let v1=add(v,t),w1=add(w,t),r1=r^chi(v,t),q1=q^chi(w,t);assert(w1.join()===add(v1,d).join()&&q1===(r1^Ax(v1,d)),"translation relabel");checks++}
 let u=inv(w),s=inv(v); assert(add(u,d).join()===s.join()&&(q^Ax(u,d))===r,"inversion relabel");negate++;
}
return {L,n,checks,negate};
});
const pop=p=>(p&1)+((p>>1)&1)+((p>>2)&1);
const sym=Array.from({length:4},(_,d)=>Array.from({length:8},(_,p)=>{let v=[p&1,(p>>1)&1,p>>2];return d<3?[p^(1<<d),1-2*(v[d]^chi(v,d))]:[p,1-2*(pop(p)&1)]}));
const apply=(a,b,p)=>[a[b[p][0]][0],b[p][1]*a[b[p][0]][1]];
for(let p=0;p<8;p++){for(let i=0;i<3;i++){let [q,s]=apply(sym[i],sym[i],p);assert(q===p&&s===-1,"square");for(let j=i+1;j<4;j++){let a=apply(sym[i],sym[j],p),b=apply(sym[j],sym[i],p);assert(a[0]===b[0]&&a[1]===-b[1],"anti");}}}
let adj=Array.from({length:64},()=>[]);for(let i=0;i<8;i++)for(let j=0;j<8;j++){let id=8*i+j;adj[id].push([8*j+i,1]);for(let a of sym){let [p,s]=a[i],[q,t]=a[j];adj[id].push([8*p+q,s*t]);}}
let vis=Array(64).fill(0),free=[],forced=[];for(let i=0;i<64;i++)if(!vis[i]){let q=[i];vis[i]=1;let ok=true;for(let j of q)for(let [k,t] of adj[j]){let x=vis[j]*t;if(!vis[k]){q.push(k);vis[k]=x;}else if(vis[k]!==x)ok=false;} (ok?free:forced).push(q.length);}
assert(free.length===1&&free[0]===8,"commutant");
return {counts,sym,realSymmetricCommutant:free.length,free,forced};
};
console.log(JSON.stringify(run(),null,2));
