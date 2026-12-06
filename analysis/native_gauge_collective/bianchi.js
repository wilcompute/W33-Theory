function bianchi(){
 const mod=(x,n)=>(x%n+n)%n,ok=(x,s)=>{if(!x)throw Error(s)},pairs=[[0,1],[0,2],[1,2]];
 function rank(rows){let B=new Map();for(let r of rows){let a=new Map(r);while(a.size){let i=Infinity;for(let k of a.keys())i=Math.min(k,i);let v=a.get(i);if(!B.has(i)){if(v===2)for(let [j,x] of a)a.set(j,mod(2*x,3));B.set(i,a);break}for(let [j,x] of B.get(i)){let y=mod((a.get(j)||0)-v*x,3);if(y)a.set(j,y);else a.delete(j)}}}return B.size}
 let rows=[];for(let [N,a] of [[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]]){let move=(x,j)=>mod(x+a[j],N),edge=(x,j)=>3*x+j,face=(x,i,j)=>3*x+pairs.findIndex(p=>p[0]===i&&p[1]===j),d1=Array.from({length:N*3},(_,e)=>{let x=Math.floor(e/3),j=e%3;return [[x,2],[move(x,j),1]]}),d2=Array.from({length:N*3},(_,f)=>{let x=Math.floor(f/3),[i,j]=pairs[f%3];return [[edge(x,i),1],[edge(move(x,i),j),1],[edge(move(x,j),i),2],[edge(x,j),2]]}),d3=Array.from({length:N},(_,x)=>[[face(move(x,0),1,2),1],[face(x,1,2),2],[face(move(x,1),0,2),2],[face(x,0,2),1],[face(move(x,2),0,1),1],[face(x,0,1),2]]);
 function compose(A,B){for(let a of A){let c=new Map();for(let [j,v] of a)for(let [i,w] of B[j])c.set(i,mod((c.get(i)||0)+v*w,3));ok([...c.values()].every(x=>x===0),"boundary squared")}}
 compose(d2,d1);compose(d3,d2);let r=[rank(d1),rank(d2),rank(d3)];let b=[N-r[0],3*N-r[0]-r[1],3*N-r[1]-r[2],N-r[2]];ok(b.join()==="1,3,3,1","torus");rows.push({N,axes:a,ranks:r,betti:b,localBianchiChecks:N,plaquetteGaussChecks:3*N,cycleSpace:3*N-r[0],magneticShiftRank:r[1],pureGaugeHilbertDimensionExponent:3*N-r[0],independentGlobalElectricFluxTrits:3})}
 return rows;
}
console.log(JSON.stringify(bianchi(),null,2));
