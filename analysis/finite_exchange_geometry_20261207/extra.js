// node extra.js
function extra(){
const assert=(x,m)=>{if(!x)throw Error(m||"assert")},sum=a=>a.reduce((s,x)=>s+x,0),gcd=(a,b)=>b===0n?a:gcd(b,a%b);
function F(a,b=1n){if(b<0){a=-a;b=-b}let g=gcd(a<0?-a:a,b);return [a/g,b/g]}
const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),neg=x=>[-x[0],x[1]],div=(x,n)=>F(x[0],x[1]*BigInt(n)),str=x=>x[1]===1n?String(x[0]):x.join("/");
function run(name,n,edges,root,cap=1,order=12){
 let start=[root,...edges.map(()=>0)],states=[start],lookup=new Map([[start.join(","),0]]),nbr=[];
 for(let i=0;i<states.length;i++){let [q,...E]=states[i],row=[];for(let j=0;j<edges.length;j++){let [u,v]=edges[j],s=q===u?-1:q===v?1:0;if(!s||Math.abs(E[j]+s)>cap)continue;let x=E.slice();x[j]+=s;let next=[s===-1?v:u,...x],key=next.join(","),k=lookup.get(key);if(k===undefined){k=states.length;lookup.set(key,k);states.push(next)}row.push(k)}nbr.push(row)}
 let d=states.map(([q,...E])=>sum(E.map(x=>x*x)));assert(d.filter(x=>!x).length===1);assert(nbr.every((r,i)=>r.every(j=>nbr[j].includes(i))));
 const z=()=>F(0n),V=[states.map((_,i)=>F(BigInt(i===0)))],a=[z()];
 for(let l=1;l<=order;l++){let b=states.map((_,j)=>nbr[j].reduce((s,k)=>add(s,V[l-1][k]),z()));a.push(neg(b[0]));assert(l%2===0||a[l][0]===0n);V.push(states.map((_,j)=>{if(!j)return z();let x=b[j];for(let s=1;s<=l;s++)x=add(x,mul(a[s],V[l-s][j]));return div(x,d[j])}))}
 let deg=v=>edges.filter(e=>e.includes(v)).length,D=deg(root),W=sum(edges.filter(e=>e.includes(root)).map(e=>deg(e[0]===root?e[1]:e[0])-1));assert(str(a[2])===String(-D));assert(str(a[4])===str(F(BigInt(2*D*D-W),2n)));return {name,n,cap,dimension:states.length,coefficients:a.map(str),rootDegree:D,twoStep:W}
}
let rows=[];
for(let cap of [1,2]){rows.push(run("star3",3,[[0,1],[0,2]],0,cap));rows.push(run("triangle",3,[[0,1],[0,2],[1,2]],0,cap));for(let l of [3,4,5,6])rows.push(run("cycle"+l,l,Array.from({length:l},(_,i)=>[i,(i+1)%l]),0,cap))}
rows.push(run("long_path",15,Array.from({length:14},(_,i)=>[i,i+1]),7,1));
let ref=rows.at(-1).coefficients;let differences=rows.filter(r=>r.name.startsWith("cycle")||r.name==="triangle").map(r=>({name:r.name,cap:r.cap,firstDifference:r.coefficients.findIndex((x,i)=>x!==ref[i])}));
// Parallel local gates: exact analytic product probabilities; time vs gate count.
let parallel=[];for(let k of [2,6,14,42,123,366]){let h=.2,t=Math.PI/(2*h),single=Math.sin(h*t)**2;assert(Math.abs(single**k-1)<1e-12);parallel.push({k,minimumElementaryCount:k,parallelDepth:1,simultaneousPulseTime:t,sequentialPulseTime:k*t,success:single**k})}
return {rows,differences,parallel};
}
console.log(JSON.stringify(extra(),null,2));
