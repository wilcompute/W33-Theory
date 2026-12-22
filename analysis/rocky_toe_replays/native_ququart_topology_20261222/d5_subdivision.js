console.log(JSON.stringify((()=>{
// Optimal/effectively optimal edge-subdivision retention for d_Z>=5 on binary Singer-layer CSS.
function mulx(x,M){x<<=1;return x& (1<<(31-Math.clz32(M))) ? x^M : x;}
function primitive(m){let top=1<<m,n=top-1;for(let P=top+1;P<2*top;P+=2){let x=1,s=new Set();while(x&&!s.has(x)){s.add(x);x<<=1;if(x&top)x^=P;}if(x===1&&s.size===n)return P;}throw Error('primitive');}
function oddspread(m){if(m===3)return [[1,2,3]];let k=m-2,Q=1<<k,M=primitive(k),L=oddspread(k);for(let x=0;x<Q;x++){let y=mulx(x,M);L.push([x|Q,y|(Q<<1),(x^y)|(Q*3)]);}return L;}
let results=[];
for(let m=3;m<=12;m++){const n=2**m-1,L=m%2?oddspread(m):null;
let triples=L??(()=>{let P=primitive(m),x=1,exp=[];for(let i=0;i<n;i++){exp.push(x);x=mulx(x,P);}return Array.from({length:n/3},(_,i)=>[exp[i],exp[i+n/3],exp[i+2*n/3]]);})();
let used=new Set(),edges=[];
for(let [a,b,c] of triples){if((a^b^c)!==0||a===b||b===c||a===c||[a,b,c].some(x=>used.has(x)||x===0))throw Error('spread');[a,b,c].forEach(x=>used.add(x));edges.push([a,b],[a,c],[b,c]);}
let rem=Array.from({length:n},(_,i)=>i+1).filter(x=>!used.has(x));if(rem.length!==(m%2?4:0))throw Error('remainder');for(let i=0;i<rem.length;i+=2)edges.push([rem[i],rem[i+1]]);
let E=n*(n-1)/2,retained=edges.length;if(retained!==n-(m%2?2:0))throw Error('retention');
results.push({m,n,triangles:triples.length,retained,subdivisionCount:E-retained,newPhysicalEdges:2*E-retained,optimalityGapAtMost:n-retained});
}
return results;
})(),null,2));
