function topology(){
 const m3=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},co=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),en=v=>v.reduce((s,x,i)=>s+m3(x)*3**i,0),sc=(x,a)=>en(co(x).map(v=>v*a)),su=(x,y)=>en(co(x).map((v,i)=>v+co(y)[i])),ca=x=>sc(x,co(x).find(Boolean)),dot=(x,y)=>m3(co(x).reduce((s,v,i)=>s+v*co(y)[i],0));
 let P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))].sort((a,b)=>a-b),lm=new Map();
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],u=[a,b,ca(su(a,b)),ca(su(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
 let L=[...lm.values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]||a[3]-b[3]),N=L.length,all=Array.from({length:N},(_,i)=>i),mask=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n);
 let A=P.map(p=>L.map(u=>+u.includes(p))),G=P.map(p=>L.map(u=>+u.every(x=>dot(p,x)===0)));
 function basis(rows){let B=new Map();for(let v of rows){while(v){let i=v.toString(2).length-1;if(B.has(i))v^=B.get(i);else{B.set(i,v);break}}}return B}
 const red=(v,B)=>{while(v){let i=v.toString(2).length-1;if(!B.has(i))return v;v^=B.get(i)}return 0n};
 let BA=basis(A.map(mask)),BG=basis(G.map(mask)),step=x=>{let t=Math.floor(x/27),y=x%27;return en([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])},perm=L.map(u=>{let s=u.map(x=>ca(step(x))).sort((a,b)=>a-b).join(",");return L.findIndex(v=>v.join(",")===s)});
 let rem=new Set(all),O=[];while(rem.size){let j=rem.values().next().value,orb=[];while(rem.has(j)){rem.delete(j);orb.push(j);j=perm[j]}O.push(orb)}O.sort((a,b)=>b.length-a.length);
 let pairs=[];const contact=(i,j)=>i!==j&&L[i].some(x=>L[j].includes(x)),energy=occ=>all.reduce((s,i)=>s+ +(occ.has(i)!==occ.has(perm[i])),0);
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
  let shifts=Array.from({length:40},(_,k)=>k).filter(k=>contact(O[i][0],O[j][k])),paths=[],preserves=0,rankHist={};
  for(let k of shifts){let p=all.slice(),occ=new Set(O[i]),es=[energy(occ)];for(let t=0;t<40;t++){let a=O[i][t],b=O[j][(t+k)%40];ok(contact(a,b),"matching");p[a]=b;p[b]=a;occ.delete(a);occ.add(b);es.push(energy(occ))}
   ok(es.slice(1,-1).every(x=>x===4)&&es.at(-1)===0,"barrier");
   let a=A.map(v=>mask(p.map(i=>v[i]))),g=G.map(v=>mask(p.map(i=>v[i]))),ra=a.filter(v=>red(v,BA)===0n).length,rg=g.filter(v=>red(v,BG)===0n).length;
   if(ra===40&&rg===40)preserves++;rankHist[`${ra},${rg}`]=(rankHist[`${ra},${rg}`]||0)+1;paths.push({shift:k,maxEnergy:Math.max(...es),unchangedPointRows:ra,unchangedPlaneRows:rg})
  }
  pairs.push({orbits:[i,j],contactPerfectMatchings:shifts.length,preservesCode:preserves,rankHist,paths})
 }
 // Exact resource cost comparison, all stabilizer incidences plus selected root edges.
 const gb=(n,k,q)=>{let a=1n,b=1n,Q=BigInt(q);for(let i=0;i<k;i++){a*=Q**BigInt(n-i)-1n;b*=Q**BigInt(k-i)-1n}return a/b};
 let resource=[];for(let m of [2,3,4])for(let q of [3,5,7,9,11,13]){
  let Q=BigInt(q),N=gb(2*m,m,q),K=1n;for(let j=1;j<=m;j++)K*=Q**BigInt(2*j-1)-1n;
  let a=(Q**BigInt(m)-1n)/(Q-1n),S=(Q**BigInt(2*m)-1n)/(Q-1n),C=2n*N*a+S*Q*(Q+1n)/2n;
  resource.push({m,q,N:N.toString(),K:K.toString(),cost:C.toString(),logicalPerIncidenceAndEdge:Number(K)/Number(C)})
 }
 let best=[2,3,4].map(m=>resource.filter(v=>v.m===m).sort((a,b)=>b.logicalPerIncidenceAndEdge-a.logicalPerIncidenceAndEdge)[0]);ok(best[0].q===5&&best[1].q===3&&best[2].q===3,"cost objective");
 // 4-dimensional Wilson bulk degree from all corners; test gap bound on a grid.
 let corners=[],degree=0;for(let b=0;b<16;b++){let h=b.toString(2).replace(/0/g,"").length,m=-.5+2*h,sign=(-1)**h;corners.push({corner:b,mass:m,orientation:sign});if(m>0)degree+=sign}
 let min=Infinity;for(let a=0;a<=10;a++)for(let b=0;b<=10;b++)for(let c=0;c<=10;c++)for(let d=0;d<=10;d++){let t=[a,b,c,d].map(x=>x*Math.PI/10),v=Math.sqrt(t.reduce((s,x)=>s+Math.sin(x)**2,0)+(-.5+t.reduce((s,x)=>s+1-Math.cos(x),0))**2);min=Math.min(min,v)}
 ok(degree===-1&&Math.abs(min-.5)<1e-12,"bulk");
 let anomaly={SM:{mixedGravitational:6-12+6-6+6,cubic:6-192+24-54+216,SU3SquaredY:2-4+2,SU2SquaredY:3-3,SU3Cubic:2-1-1,SU2Doublets:4},E6branch:{linear:16-20+4,cubic:16-80+64,SO10SquaredU1:2-2}};
 ok(Object.entries(anomaly.SM).every(([k,v])=>k==="SU2Doublets"?v%2===0:v===0)&&Object.values(anomaly.E6branch).every(x=>x===0),"anomaly");
 return {geometryTransitions:pairs,resource,best,bulk:{degree,min,corners},anomaly};
}
console.log(JSON.stringify(topology(),null,2));
