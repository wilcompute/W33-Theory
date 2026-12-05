function census(){
 const md=x=>(x%3+3)%3,ok=(v,m)=>{if(!v)throw Error(m)},co=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),en=v=>v.reduce((s,x,i)=>s+md(x)*3**i,0),sc=(x,a)=>en(co(x).map(v=>v*a)),su=(x,y)=>en(co(x).map((v,i)=>v+co(y)[i])),ca=x=>sc(x,co(x).find(Boolean)),dot=(x,y)=>md(co(x).reduce((s,v,i)=>s+v*co(y)[i],0));
 const P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))].sort((a,b)=>a-b),lm=new Map();
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],u=[a,b,ca(su(a,b)),ca(su(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
 const L=[...lm.values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]||a[3]-b[3]),N=L.length,mask=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n),wt=v=>{let n=0;while(v){v&=v-1n;n++}return n},inn=(a,b)=>wt(a&b)%2;
 const A=P.map(p=>mask(L.map(u=>+u.includes(p)))),G=P.map(p=>mask(L.map(u=>+u.every(x=>dot(p,x)===0))));
 function basis(rows){let B=new Map();for(let v of rows){while(v){let i=v.toString(2).length-1;if(B.has(i))v^=B.get(i);else{B.set(i,v);break}}}return B}
 const rank=rows=>basis(rows).size;
 function ker(rows,T){let M=rows.map(v=>mask(T.map(i=>Number(v>>BigInt(i)&1n)))),r=0,p=[];for(let j=0;j<T.length;j++){let b=1n<<BigInt(j),i=M.findIndex((v,k)=>k>=r&&!!(v&b));if(i<0)continue;[M[i],M[r]]=[M[r],M[i]];for(let k=0;k<M.length;k++)if(k!==r&&M[k]&b)M[k]^=M[r];p.push(j);r++}
 return T.flatMap((v,i)=>p.includes(i)?[]:[p.reduce((a,j,k)=>M[k]>>BigInt(i)&1n?a|(1n<<BigInt(T[j])):a,1n<<BigInt(v))])}
 const pr=(A,B)=>rank(A.map(v=>mask(B.map(w=>inn(v,w)))));
 const all=Array.from({length:N},(_,i)=>i),step=x=>{let t=Math.floor(x/27),y=x%27;return en([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])};
 let remain=new Set(all),O=[];while(remain.size){let i=remain.values().next().value,u=L[i],orb=[];while(remain.has(i)){remain.delete(i);orb.push(i);u=u.map(x=>ca(step(x))).sort((a,b)=>a-b);i=L.findIndex(v=>v.join(",")===u.join(","))}O.push(orb)}
 O.sort((a,b)=>b.length-a.length);let S=O[0],Z=ker(A,S),X=ker(G,S);ok(S.length===40&&Z.length===5,"orbit");
 const lmDim=(U,H,J)=>rank([...J,...U])-rank(J);
 function region(T){let z=ker(A,T),x=ker(G,T);return {z,x,dz:lmDim(z,A,G),dx:lmDim(x,G,A),pair:pr(z,x)}}
 const Sreg=region(S),histo={},records=[],unionHist={};
 for(let i=1;i<729;i++){let c=Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3);if(c.find(Boolean)!==1||!md(c[0]*c[5]-c[1]*c[4]+c[2]*c[3]))continue;
  function alt(a,b){let x=co(a),y=co(b),k=0,s=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)s+=c[k++]*(x[i]*y[j]-x[j]*y[i]);return md(s)}
  let T=all.filter(i=>alt(L[i][0],L[i][1])===0),I=T.filter(i=>S.includes(i)),R=region(T),J=region(I),U=region([...new Set([...S,...T])]);
  let sharedZ=Sreg.dz+R.dz-lmDim([...Z,...R.z],A,G),sharedX=Sreg.dx+R.dx-lmDim([...X,...R.x],G,A);
  let crossZX=pr(Z,R.x),crossXZ=pr(X,R.z),key=[I.length,crossZX,crossXZ,sharedZ,sharedX,J.dz,J.dx].join(",");
  histo[key]=(histo[key]||0)+1;let k=[I.length,U.dz,U.dx,U.pair].join(",");unionHist[k]=(unionHist[k]||0)+1;
  records.push({form:c,overlap:I.length,crossZX,crossXZ,sharedZ,sharedX,intersection:[J.dz,J.dx],union:[U.dz,U.dx,U.pair]});
 }
 let orbitPairs=[];for(let i=0;i<O.length;i++)for(let j=i+1;j<O.length;j++){let u=region([...O[i],...O[j]]),a=region(O[i]),b=region(O[j]);orbitPairs.push({i,j,sizes:[O[i].length,O[j].length],local:[[a.dz,a.dx,a.pair],[b.dz,b.dx,b.pair]],shared:[a.dz+b.dz-lmDim([...a.z,...b.z],A,G),a.dx+b.dx-lmDim([...a.x,...b.x],G,A)],union:[u.dz,u.dx,u.pair]})}
 // Minimum logical weight of the shared symmetric supercode and gauge-normalizer dressed code.
 // A single pair of physical errors is a logical for the enlarged symmetric code only if columns of E coincide.
 const E=A.slice(1).map(v=>v^A[0]),erank=rank(E),cols=all.map(i=>mask(E.map(v=>Number(v>>BigInt(i)&1n))));
 let short={};for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(cols[i]===cols[j])short[`${i},${j}`]=1;
 const ep=ker(E,all),odd=ep.find(v=>wt(v)%2),allones=(1n<<130n)-1n;
 // For E cycles, original point syndrome constant, plane syndrome determined by total parity.
 let gaugeDistanceLower=Infinity;let seen=new Map([[0n,0n]]),collisions=0,min=Infinity;
 for(let i=0;i<N;i++)for(let j=i;j<N;j++){let v=(1n<<BigInt(i))|(1n<<BigInt(j)),s=cols[i]^(i===j?0n:cols[j]);if(seen.has(s)){let z=v^seen.get(s);if(z){collisions++;min=Math.min(min,wt(z))}}else seen.set(s,v)}
 return {forms:records.length,histogram:histo,unionHistogram:unionHist,orbitPairs,records,gauge:{rankE:erank,rankCombined:rank([...A,...G]),weight2Collisions:Object.keys(short).length,radius2Collisions:collisions,minimumCollisionWeight:Number.isFinite(min)?min:null,oddWitnessWeight:wt(odd)}};
}
console.log(JSON.stringify(census(),null,2));
