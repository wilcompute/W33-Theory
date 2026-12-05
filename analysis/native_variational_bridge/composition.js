function composition(){
 const ok=(x,s)=>{if(!x)throw Error(s)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm2=a=>dot(a,a),mul=(a,b)=>a.map(r=>b[0].map((_,j)=>dot(r,b.map(t=>t[j])))),tr=a=>a[0].map((_,i)=>a.map(r=>r[i])),kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>x*y)))),trace=a=>a.reduce((s,r,i)=>s+r[i],0);
 // Charge basis remains integral; kinetic form is arbitrary positive det-one, including offdiagonal mixing.
 let couplings=[];for(let t of [.25,.5,1,2,4])for(let c of [0,.5,1]){let K=[[t,c],[c,(1+c*c)/t]],Ki=[[(1+c*c)/t,-c],[-c,t]],P=mul(K,Ki);ok(P.every((r,i)=>r.every((x,j)=>Math.abs(x-+(i===j))<1e-12)),"flux dual");
 let q=[1,0],m=[0,1],q2=[1,1];couplings.push({t,c,K,visible:dot(q,Ki.map(r=>dot(r,q))),mixed:Ki[0][1],magnetic:dot(m,K.map(r=>dot(r,m))),diagonalCharge:dot(q2,Ki.map(r=>dot(r,q2))),det:K[0][0]*K[1][1]-c*c})}
 let ds=0;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){let q=[a,b],m=[c,d];for(let s of [-2,-1,0,1,2]){let Q=[a,b-s*a],M=[c+s*d,d];ok(dot(q,m)===dot(Q,M),"DSZ");ds++}}
 // Third-order interference for arbitrary real components (R,C,H amplitudes).
 let interference=[];let seed=7831;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed%13)-6};
 for(let d of [1,2,4,8]){let max=0,maxPair=0;for(let t=0;t<1000;t++){let a=Array.from({length:3},()=>Array.from({length:d},rand)),P=mask=>norm2(Array.from({length:d},(_,i)=>a.reduce((s,v,j)=>s+((mask>>j)&1)*v[i],0)));let I3=P(7)-P(6)-P(5)-P(3)+P(4)+P(2)+P(1)-P(0);max=Math.max(max,Math.abs(I3));maxPair=Math.max(maxPair,Math.abs(P(3)-P(1)-P(2)))}ok(max===0,"I3");interference.push({realComponents:d,trials:1000,maxThirdOrder:max,maxPairInterference:maxPair})}
 const I=[[1,0],[0,1]],X=[[0,1],[1,0]],Z=[[1,0],[0,-1]],J=[[0,-1],[1,0]],Y2=kron(J,J).map(r=>r.map(x=>-x)),I4=kron(I,I),rho=[1,-1].map(s=>I4.map((r,i)=>r.map((x,j)=>(x+s*Y2[i][j])/4)));
 let local=[];for(let [i,A] of [I,X,Z].entries())for(let [j,B] of [I,X,Z].entries()){let O=kron(A,B),v=rho.map(r=>trace(mul(r,O)));ok(v[0]===v[1],"local indistinguishability");local.push({i,j,expectations:v})}
 let global=rho.map(r=>trace(mul(r,Y2)));ok(global[0]===1&&global[1]===-1,"global");
 let dimensions=[];for(let n=1;n<=8;n++){let d=2**n,real=d*(d+1)/2,local=3**n,evenY=0;for(let mask=0;mask<4**n;mask++){let x=mask,y=0;for(let j=0;j<n;j++){y+=+(x%4===3);x=Math.floor(x/4)}if(y%2===0)evenY++}ok(evenY===real,"rebit");dimensions.push({n,real,local,hidden:real-local,complex:d*d})}
 // Realification R(A+iB)=[[A,-B],[B,A]], preserves complex multiplication.
 let realification=0;for(let t=0;t<1000;t++){let A=Array.from({length:2},()=>Array.from({length:2},rand)),B=Array.from({length:2},()=>Array.from({length:2},rand)),C=Array.from({length:2},()=>Array.from({length:2},rand)),D=Array.from({length:2},()=>Array.from({length:2},rand));let add=(a,b,s=1)=>a.map((r,i)=>r.map((x,j)=>x+s*b[i][j])),R=(a,b)=>a.map((r,i)=>r.concat(b[i].map(x=>-x))).concat(b.map((r,i)=>r.concat(a[i]))),p=mul(R(A,B),R(C,D)),q=R(add(mul(A,C),mul(B,D),-1),add(mul(A,D),mul(B,C)));ok(JSON.stringify(p)===JSON.stringify(q),"realification");realification++}
 return {gauge:{couplings,DSZtests:ds},interference,localTomography:{local,global,dimensions,realificationTests:realification}};
}
console.log(JSON.stringify(composition(),null,2));
