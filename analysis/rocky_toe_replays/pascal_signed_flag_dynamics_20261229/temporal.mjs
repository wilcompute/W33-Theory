// Seven protected coherent flags, native four-qutrit code. Exact modular checks.
const assert=(v,s)=>{if(!v)throw Error(s)},m=x=>((x%3)+3)%3;
const pts=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),idx=(x,y)=>3*m(x)+m(y);
const vec=Array.from({length:81},(_,i)=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)%3,Math.floor(i/27)%3]);
const h=[1,2,2,1],u=[0,1,0,1],v=[0,0,1,1],dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0));
const cw=(z,a)=>u.map((x,i)=>m(a+x*z[0]+v[i]*z[1]));
const same=(a,b)=>a.every((x,i)=>x===b[i]);
let singleChecks=0;
for(let lost=0;lost<4;lost++)for(let z of pts)for(let zp of pts){
let M=Array(9).fill(0);for(let a=0;a<3;a++)for(let ap=0;ap<3;ap++){
let x=cw(z,a),y=cw(zp,ap);if(x.every((t,i)=>i===lost||t===y[i]))M[3*x[lost]+y[lost]]++}
assert(M.every((x,i)=>x===(same(z,zp)&&i%4===0?1:0)),"erasure cross trace");singleChecks+=9}
let indicatorChecks=0;
const pairDirections=[[[0,1],[1,0]],[[0,2],[0,1]],[[0,3],[1,1]],[[1,2],[2,1]]];
for(let z of pts)for(let zp of pts)for(let a=0;a<3;a++){
let b=cw(z,a),n=0;
for(let [[i,j],r] of pairDirections){assert(m(b[j]-b[i])===dot(r,z),"pair difference");n+=+(m(b[j]-b[i])===dot(r,zp))}
assert(n-1===(same(z,zp)?3:0),"logical projector");indicatorChecks++;
}
let map={},physicalNormalizerCount=0;
for(let s of vec)if(dot(s,h)===0)for(let t of vec)if(m(t.reduce((a,b)=>a+b,0))===0){
let w=s.filter((x,i)=>x||t[i]).length;if(w>2)continue;physicalNormalizerCount++;
let d=[m(s[1]-s[0]),m(s[2]-s[0])],p=[dot(t,u),dot(t,v)],key=d.join('');
(map[key]??={})[p.join('')]??={s,t,w};
}
assert(Object.values(map).reduce((a,x)=>a+Object.keys(x).length,0)===33,"logical normalizer span");
let controlChecks=0,controls=[];
for(let [d,pm] of Object.entries(map)){if(d==="00")continue;let D=[...d].map(Number),pr=Object.keys(pm).find(k=>k!=="00"),P=[...pr].map(Number),{s,t}=pm[pr];assert(Object.keys(pm).length===3,"phase rays");let pair=s.map((x,i)=>x||t[i]?i:-1).filter(i=>i>=0);assert(pair.length===2,"pair support");
for(let c=0;c<3;c++){let edges=[];for(let z of pts){let active=dot(P,z)===c;for(let a=0;a<3;a++){let b=cw(z,a);assert((dot(t,b)===c)===active,"physical selector");if(active){let bp=b.map((x,i)=>m(x+s[i])),zp=z.map((x,i)=>m(x+D[i]));assert(same(bp,cw(zp,m(a+s[0]))),"physical pair shift")}controlChecks++}if(active)edges.push([idx(...z),idx(z[0]+D[0],z[1]+D[1])])}controls.push({d,pr,c,pair,s,t,edges})}
}
let del=[];
for(let a=0;a<9;a++)for(let b=a+1;b<9;b++){
let missing=new Set([a,b]),use=controls.filter(q=>!q.edges.some(([i,j])=>missing.has(i)!==missing.has(j))).map(q=>({...q,edges:q.edges.filter(([i])=>!missing.has(i))})).filter(q=>q.edges.length),edges=use.flatMap(q=>q.edges),left=new Set(pts.map((_,i)=>i).filter(i=>!missing.has(i))),comps=[];
while(left.size){let first=left.values().next().value,seen=new Set([first]),update=true;while(update){update=false;for(let [i,j] of edges)if(seen.has(i)!==seen.has(j)){seen.add(i);seen.add(j);update=true}}comps.push([...seen].sort((a,b)=>a-b));for(let i of seen)left.delete(i)}
let axial=pts[a].some((x,i)=>x===pts[b][i]);let sizes=comps.map(x=>x.length).sort((a,b)=>a-b);assert(sizes.join(",")===(axial?"7":"2,5"),"deletion class");
del.push({deleted:[a,b],axial,controlCount:use.length,edgeCount:new Set(edges.map(([a,b])=>[Math.min(a,b),Math.max(a,b)].join(','))).size,components:comps,hermitianLieDimension:sizes.reduce((s,x)=>s+x*x,0)})}
let splitChecks=0;for(let z of pts)for(let a=0;a<3;a++)for(let t=0;t<3;t++){
let b=cw(z,a),[x,y]=z;
// Fourier gauge exponent after opposite Fourier output t,-t is bS*t-bE*t.
assert(m(t*(b[0]-b[2]))===m(-t*y),"axial x");
assert(m(t*(b[0]-b[1]))===m(-t*x),"axial y");
let c=m(b[3]-b[0]),d=m(b[2]-b[1]);assert(c===m(x+y)&&d===m(y-x),"diagonal");
assert(m(t*(b[0]-b[1])+2*t*c-2*t*d)===0,"diagonal local phase correction");
splitChecks+=4;
}
console.log(JSON.stringify({singleChecks,indicatorChecks,physicalNormalizerCount,logicalNormalizer:map,controlChecks,controls,del,splitChecks},null,2));
