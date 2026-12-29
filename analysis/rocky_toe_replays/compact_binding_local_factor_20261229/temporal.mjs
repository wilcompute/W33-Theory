const A=x=>{if(!x)throw Error("check")};
function enumerate(m){let states=[],lim=3**m,D=new Map();
for(let code=0;code<lim;code++){let s=Array.from({length:m},(_,i)=>Math.floor(code/3**i)%3),active=s.filter(x=>x===1).length;
if(active>1)continue;let p=s.reduce((a,b)=>a+b,0);D.set(s.join(),states.length);states.push({s,p})}
let layers=Array(2*m+1).fill(0),edges=Array(2*m).fill(0),mic=Array(2*m).fill(0),ordinary=Array(2*m).fill(0),direct=0;
for(let {s,p} of states){layers[p]++;let open=s.indexOf(1);
for(let i=0;i<m;i++){if(!((open<0&&s[i]===0)||(open===i&&s[i]===1)))continue;let t=s.slice();t[i]++;let p2=t.reduce((a,b)=>a+b,0);A(D.has(t.join())&&p2===p+1);
let a=p,b=2*m-p;A(a+b===2*m&&b>0);
// a† S_b or S_a† b. Both obey number-conserving shift.
let src=s[i]===0,ampSq=2*(src?a+1:b),revAmpSq=2*(src?(a+1):((b-1)+1));A(ampSq===revAmpSq);
if(src)A(p%2===0);else A(p%2===1);
edges[p]++;mic[p]=ampSq;ordinary[p]=(a+1)*b;direct++;}}
let qsq=edges.map((x,i)=>x*x/(layers[i]*layers[i+1]));
let engineered=qsq.map((q,p)=>q*mic[p]),bilinear=qsq.map((q,p)=>q*ordinary[p]);
for(let p=0;p<2*m;p++){A(engineered[p]===(p+1)*(2*m-p));}
A(states.length===2**m+m*2**(m-1));
return {m,states:states.length,direct,layers,qsq,primitiveSquared:mic,endpointSpinSquared:engineered,bilinearSquared:bilinear}}
const rows=[];for(let m=1;m<=8;m++)rows.push(enumerate(m));
A(rows[1].bilinearSquared.join()==="8,6,6,8");A(rows[1].endpointSpinSquared.join()==="4,6,6,4");
let labels=[];for(let m=1;m<=8;m++){let fac=1;for(let j=1;j<=m;j++)fac*=j;labels.push({m,controllerStates:2**m+m*2**(m-1),historyStatesIfPreserved:fac,discardedClassicalRank:String(3n**BigInt(2*m)),discardedBypassRank:String(3n**BigInt(m))})}
console.log(JSON.stringify({rows,labels,m2BilinearSpectrumSquared:[20,8,0,8,20],m2ExactPST:false}));
