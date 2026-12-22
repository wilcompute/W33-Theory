console.log(JSON.stringify((()=>{
// q-Pascal binary-field edge partition and torus components.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
function primitive(m){let n=(1<<m)-1,top=1<<m;for(let poly=top+1;poly<2*top;poly+=2){let x=1,log=new Int32Array(n+1).fill(-1),exp=[];while(x&&log[x]===-1){log[x]=exp.length;exp.push(x);x<<=1;if(x&top)x^=poly;}if(x===1&&exp.length===n)return {n,poly,log,exp};}throw Error("no primitive");}
let out=[];
for(let m=2;m<=12;m++){
const {n,poly,log,exp}=primitive(m),cl=new Map();
for(let a=1;a<n;a++){const b=log[exp[a]^1],dir=x=>Math.min((x+n)%n,(n-x)%n);let ds=[dir(a),dir(b),dir(b-a)].sort((x,y)=>x-y),key=ds.join();if(!cl.has(key))cl.set(key,{a,b,ds,count:0});cl.get(key).count++;}
let dirs=new Set(),comps={},layers=0,special=0,sum=0,check=0;
for(let {a,b,ds,count} of cl.values()){
 let u=new Set(ds);for(let d of u){if(d===0||dirs.has(d))throw Error("direction partition");dirs.add(d);}
 if(u.size===1){if(m%2||ds[0]!==n/3||count!==2)throw Error("special");special++;continue;}
 if(u.size!==3||count!==6)throw Error("orbit");
 let c=gcd(n,gcd(a,b));comps[c]=(comps[c]??0)+1;sum+=c;layers++;
 // Vertex link from actual translated faces and their negatives.
 const mod=x=>(x%n+n)%n;let pairs=[[a,b],[-a,b-a],[-b,a-b]].flatMap(([x,y])=>[[mod(x),mod(y)],[mod(-x),mod(-y)]]);
 let adj=new Map();for(let [x,y] of pairs){if(!adj.has(x))adj.set(x,[]);if(!adj.has(y))adj.set(y,[]);adj.get(x).push(y);adj.get(y).push(x);}
 if(adj.size!==6||Array.from(adj.values()).some(v=>v.length!==2))throw Error("link");
 let seen=new Set(),todo=[adj.keys().next().value];while(todo.length){let x=todo.pop();if(!seen.has(x)){seen.add(x);todo.push(...adj.get(x));}}
 if(seen.size!==6)throw Error("not torus");check++;
}
if(dirs.size!==(n-1)/2||layers!==Math.floor((n-1)/6)||special!==+(m%2===0))throw Error("count");
let E=n*(n-1)/2,B2=2*n*layers-sum+(special?n/3:0),K=E-n+1-B2;
out.push({m,n,poly,layers,special,comps,totalTori:sum,logicalK:K,torusHandles:2*sum,interlayer:K-2*sum,linkChecks:check});
}return out;
})(),null,2));
