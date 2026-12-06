function flatWall(){
 const ok=(x,s)=>{if(!x)throw Error(s)},N=40,a=[1,4,13],rows=[];
 for(let L of [4,8,16,32]){let V=N*L,edges=[],idx=new Map(),add=(x,j,y)=>{idx.set(x*4+j,edges.length);edges.push([x,y,j])},move=(x,j)=>j===3?x+N:Math.floor(x/N)*N+(x%N+a[j])%N;
 for(let x=0;x<V;x++)for(let j=0;j<4;j++)if(j<3||x+N<V)add(x,j,move(x,j));
 let faces=[];for(let x=0;x<V;x++)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(j<3||x+N<V)faces.push([[idx.get(x*4+i),1],[idx.get(move(x,i)*4+j),1],[idx.get(move(x,j)*4+i),-1],[idx.get(x*4+j),-1]]);
 let signatures=Array.from({length:edges.length},()=>[]);for(let f=0;f<faces.length;f++){let d=new Map();for(let [k,s] of faces[f]){let [x,y]=edges[k];d.set(x,(d.get(x)||0)-s);d.set(y,(d.get(y)||0)+s);signatures[k].push([f,s])}ok([...d.values()].every(v=>v===0),"face")}
 let all=new Set();for(let sig of signatures){ok(sig.length>0,"bridge");for(let s of [1,-1])all.add(sig.map(([i,d])=>i+":"+((s*d+3)%3)).join(","))}ok(all.size===2*edges.length,"single link distinct flux");
 // any pure-gradient angle shift has zero plaquette flux. Single-link ± shifts create orthogonal magnetic flux syndromes.
 const m=.5,n=Math.sqrt((1-m*m)/(1-m**(2*L))),boundaryResidual=n*m**L,variance=2*edges.length/9;
 rows.push({L,sites:V,links:edges.length,plaquettes:faces.length,distinctSingleLinkFluxSyndromes:all.size,wallResidualBound:boundaryResidual,electricLeakageQuadraticCoefficient:variance,electricLeakageAmplitudeSlope:Math.sqrt(variance)})}
 return {rows,derivation:"P H_E P=(2/3)E P; P H_E (1-P) H_E P=(2/9)E P for Z3 centered electric squared on all links, since each nonidentity single link angle shift has a distinct nonzero magnetic syndrome."};
}
console.log(JSON.stringify(flatWall(),null,2));
