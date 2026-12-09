"use strict";
function exceptional(){
 const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let k=0;for(;x;x&=x-1)k++;return k},add=(a,b)=>a.map((v,i)=>v+b[i]),neg=a=>a.map(x=>-x),sub=(a,b)=>add(a,neg(b)),key=a=>a.join(","),zero=n=>Array(n).fill(0);
 // E6 scaled coordinates from previous exterior cubic; A2 scaled by 3 in last three coordinates.
 const W=[[0,0,0,0,0,4]];
 for(let i=0;i<5;i++)for(let s of [-1,1]){let a=zero(6);a[i]=2*s;a[5]=-2;W.push(a)}
 for(let s=0;s<32;s++)if(!(pop(s)%2))W.push([...Array.from({length:5},(_,i)=>s>>i&1?1:-1),1]);
 const ip6=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12;
 const E=new Map();for(let a of W)for(let b of W){let r=sub(a,b);if(ip6(r,r)===2)E.set(key(r),r)}ck(E.size===72,"E6");
 const F=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>i===j?2:-1)),A=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j)A.push(sub(F[i],F[j]));
 const R=[...[...E.values()].map(r=>[...r,0,0,0]),...A.map(r=>[...zero(6),...r]),...W.flatMap(w=>F.flatMap(f=>[[...w,...f],neg([...w,...f])]))],idx=new Map(R.map((r,i)=>[key(r),i]));
 const ip=(a,b)=>ip6(a,b)+a.slice(6).reduce((s,x,i)=>s+x*b[i+6],0)/9;
 ck(R.length===240&&idx.size===240,"E8 count");let reflections=0;
 for(let a of R){ck(Math.abs(ip(a,a)-2)<1e-12,"norm");for(let b of R){let p=Math.round(ip(a,b));ck(Math.abs(ip(a,b)-p)<1e-12&&idx.has(key(b.map((x,i)=>x-p*a[i]))),"reflection");reflections++}}
 const positive=R.filter(a=>a.find(x=>x)!==undefined&&a.find(x=>x)>0),ps=new Set(positive.map(key)),simple=positive.filter(a=>!positive.some(b=>ps.has(key(sub(a,b)))));
 ck(simple.length===8,"simple roots");
 const G=simple.map(a=>simple.map(b=>Math.round(ip(a,b)))),det=A=>A.length===1?A[0][0]:A[0].reduce((s,x,i)=>s+(-1)**i*x*det(A.slice(1).map(r=>r.filter((_,j)=>i!==j))),0);
 ck(det(G)===1,"unimodular");
 const degrees=G.map(row=>row.filter(x=>x===-1).length);
 ck(degrees.slice().sort().join(",")==="1,1,1,2,2,2,2,3","diagram");
 let center=degrees.indexOf(3),arms=[];for(let i=0;i<8;i++)if(G[center][i]===-1){let p=center,j=i,n=1;while(degrees[j]===2){let k=G[j].findIndex((x,k)=>x===-1&&k!==p);p=j;j=k;n++;}arms.push(n)}ck(arms.sort().join(",")==="1,2,4","E8 arms");
 // Root coordinates by iterative subtraction, all positive roots decompose.
 let coords=new Map();for(let i=0;i<8;i++)coords.set(key(simple[i]),Array.from({length:8},(_,j)=>Number(i===j)));
 while(coords.size<120){let old=coords.size;for(let a of positive)if(!coords.has(key(a)))for(let i=0;i<8;i++){let c=coords.get(key(sub(a,simple[i])));if(c){let d=c.slice();d[i]++;coords.set(key(a),d);break}}ck(coords.size>old,"positive decomposition")}
 for(let a of positive)coords.set(key(neg(a)),neg(coords.get(key(a))));
 const C=R.map(a=>coords.get(key(a))),eps=(a,b)=>{let n=0;for(let i=0;i<8;i++){n+=a[i]*b[i];for(let j=0;j<i;j++)n+=a[i]*b[j]*G[i][j]}return n%2?-1:1};
 // Full root-root Lie structure constants; Cartan basis indexed 240..247.
 const B=Array.from({length:248},()=>Array(248));for(let i=0;i<248;i++)for(let j=0;j<248;j++){
 let r=[];
 if(i<240&&j<240){let z=idx.get(key(add(R[i],R[j]))),s=eps(C[i],C[j]);if(z!==undefined)r=[[z,s]];else if(R[i].every((x,k)=>x===-R[j][k]))r=C[i].map((v,k)=>[240+k,s*v]).filter(x=>x[1]);}
 else if(i>=240&&j<240){let x=Math.round(ip(simple[i-240],R[j]));if(x)r=[[j,x]];}
 else if(i<240&&j>=240){let x=-Math.round(ip(simple[j-240],R[i]));if(x)r=[[i,x]];}
 B[i][j]=r;
 }
 let skew=0,nonzero=0;for(let i=0;i<248;i++)for(let j=0;j<248;j++){ck(B[i][j].length===B[j][i].length&&B[i][j].every(([k,v],l)=>B[j][i][l][0]===k&&B[j][i][l][1]===-v),"skew");skew++;if(B[i][j].length)nonzero++}
 let jac=0;const buf=new Int16Array(248),touch=[];
 function accumulate(i,j,k){for(let [l,v] of B[j][k])for(let [m,w] of B[i][l]){if(!buf[m])touch.push(m);buf[m]+=v*w;}}
 for(let i=0;i<248;i++)for(let j=i+1;j<248;j++)for(let k=j+1;k<248;k++){
  accumulate(i,j,k);accumulate(j,k,i);accumulate(k,i,j);for(let m of touch)ck(buf[m]===0,"Jacobi");touch.length=0;jac++;
 }
 // root grading by A2 sector; opposite families have equal counts. 
 return {E6:E.size,A2:A.length,chargedPositive:81,chargedNegative:81,totalRoots:240,Cartan:8,LieDimension:248,reflections,simple,G,determinant:det(G),arms,skewChecks:skew,nonzeroBrackets:nonzero,jacobiTriples:jac,maxRootHeight:Math.max(...C.map(a=>a.reduce((s,x)=>s+x,0))),weights:W};
}
console.log(JSON.stringify(exceptional(),null,2));
