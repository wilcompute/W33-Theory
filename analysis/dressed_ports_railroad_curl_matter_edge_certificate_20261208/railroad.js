function railroad(){
const R=n=>Array.from({length:n},(_,i)=>i),assert=(x,m)=>{if(!x)throw Error(m||"assert")},out=[];
for(let n of [2,3,5,8]){let d=2**n,edges=[],levels=[[0]],C=1,cur=0,steps=0,ops=[];
let add=(a,b,fn,tag)=>edges.push({a,b,fn,tag,step:steps}),newLevel=k=>{let z=R(k).map(()=>C++);levels.push(z);return z},H=(bit,a)=>[[a,((a>>bit&1)?-1:1)/Math.sqrt(2)],[a^(1<<bit),1/Math.sqrt(2)]],id=a=>[[a,1]],gateH=bit=>{let [next]=newLevel(1);add(cur,next,a=>H(bit,a),"H"+bit);cur=next;steps++;ops.push({type:"H",bit})},cx=(c,t)=>{let [a,b]=newLevel(2);for(let z of [0,1])add(cur,[a,b][z],x=>((x>>c&1)===z)?[[x,1]]:[],"select"+z);steps++;let [aa,bb]=newLevel(2);add(a,aa,id,"I");add(b,bb,x=>[[x^(1<<t),1]],"X"+t);steps++;let [next]=newLevel(1);for(let z of [0,1])add([aa,bb][z],next,x=>((x>>c&1)===z)?[[x,1]]:[],"merge"+z);steps++;cur=next;ops.push({type:"CNOT",c,t})};
gateH(0);for(let j=1;j<n;j++)cx(0,j);gateH(n-1);
let history=[Float64Array.from({length:C*d},(_,i)=>i===0?1:0)];
let err=0;for(let s=0;s<steps;s++){let prev=history.at(-1),next=new Float64Array(C*d),back=new Float64Array(C*d);for(let e of edges.filter(e=>e.step===s))for(let a of R(d))for(let [b,w] of e.fn(a)){next[e.b*d+b]+=w*prev[e.a*d+a]}for(let e of edges.filter(e=>e.step===s))for(let a of R(d))for(let [b,w] of e.fn(a)){back[e.a*d+a]+=w*next[e.b*d+b]}err=Math.max(err,...prev.map((x,i)=>Math.abs(x-back[i])));history.push(next)}
let expected=new Float64Array(d),pre=(1<<(n-1))-1;expected[0]=.5;expected[1<<(n-1)]=.5;expected[pre]=.5;expected[d-1]=-.5;
let actual=history.at(-1).slice(cur*d,(cur+1)*d);assert(actual.every((x,i)=>Math.abs(x-expected[i])<1e-12));assert(err<1e-12);
let wmax=Math.max(...R(steps).map(t=>Math.sqrt((t+1)*(steps-t)))),time=Math.PI*wmax/2;
out.push({n,logicalGates:ops.length,clockSites:C,physicalRegisters:C+n,steps,localTerms:edges.length,unaryJointCarriers:(steps+1)*d,historyResidual:err,normalizedCompletionTime:time,output:Array.from(actual).map((x,i)=>[i,x]).filter(x=>x[1]),clockGraph:edges.map(({a,b,tag,step})=>({a,b,tag,step})),ops})}
return {out,scope:"standard three-local railroad-switch history, one excitation clock, independent tensor payload, supplied controlled hopping; not native two-body implementation"}
}
console.log(JSON.stringify(railroad(),null,2));
