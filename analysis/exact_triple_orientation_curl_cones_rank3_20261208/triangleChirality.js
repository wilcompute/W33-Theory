function triangleChirality(){
const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,assert=(x,m)=>{if(!x)throw Error(m||"assert")},pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))],v=pts.map(s=>s.split("").map(Number)),adj=(a,b)=>a!==b&&mod(v[a][0]*v[b][2]+v[a][1]*v[b][3]-v[a][2]*v[b][0]-v[a][3]*v[b][1])===0;
let tris=[];for(let a of R(40))for(let b=a+1;b<40;b++)if(adj(a,b))for(let c=b+1;c<40;c++)if(adj(a,c)&&adj(b,c))tris.push([a,b,c]);assert(tris.length===160);
let P=[1,0,2],Q=[0,2,1],C=R(3).map(i=>R(3).map(j=>+(i===P[Q[j]])-+(i===Q[P[j]]))),mul=(a,b)=>a.map(r=>R(3).map(j=>r.reduce((s,x,k)=>s+x*b[k][j],0))),C2=mul(C,C),I=R(3).map(i=>R(3).map(j=>+(i===j)));assert(C2.every((r,i)=>r.every((x,j)=>x===1-3*I[i][j])));
let exp=(a,p,t)=>a.map(([x,y],i)=>[Math.cos(t)*x+Math.sin(t)*a[p[i]][1],Math.cos(t)*y-Math.sin(t)*a[p[i]][0]]),rows=[];
for(let e of [.2,.1,.05,.025]){let t=e*e,w=Math.sqrt(3),target=I.map((r,i)=>r.map((x,j)=>x-Math.sin(w*t)/w*C[i][j]+(1-Math.cos(w*t))/3*C2[i][j])),err=0;for(let j of R(3)){let a=R(3).map(i=>[+(i===j),0]);for(let [p,x] of [[Q,-e],[P,-e],[Q,e],[P,e]])a=exp(a,p,x);for(let i of R(3))err+=(a[i][0]-target[i][j])**2+a[i][1]**2}rows.push({e,error:Math.sqrt(err),scaled:Math.sqrt(err)/e**3})}
let first=tris[0],clique=R(40).find(i=>first.every(j=>adj(i,j)));assert(clique!==undefined);return {triangles:tris.length,example:first.map(i=>pts[i]),clique:[...first,clique].map(i=>pts[i]),C,C2,rows,scope:"oriented permutation commutator, timed exchange pulses, not autonomous static chirality selection"}
}
console.log(JSON.stringify(triangleChirality(),null,2));
