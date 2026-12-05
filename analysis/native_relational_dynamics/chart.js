function chart(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},c=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),e=v=>v.reduce((s,x,i)=>s+m(x)*3**i,0),sc=(x,a)=>e(c(x).map(v=>v*a)),su=(x,y)=>e(c(x).map((v,i)=>v+c(y)[i])),ca=x=>sc(x,c(x).find(Boolean)),dot=(x,y)=>m(c(x).reduce((s,v,i)=>s+v*c(y)[i],0));
 let P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))].sort((a,b)=>a-b),lm=new Map();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],u=[a,b,ca(su(a,b)),ca(su(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
 let L=[...lm.values()],N=L.length,all=Array.from({length:N},(_,i)=>i),mask=v=>v.reduce((s,i)=>s|(1n<<BigInt(i)),0n),A=P.map(p=>mask(all.filter(i=>L[i].includes(p)))),G=P.map(p=>mask(all.filter(i=>L[i].every(x=>dot(p,x)===0))));
 function rank(v){let B=new Map();for(let x of v)while(x){let j=x.toString(2).length-1;if(B.has(j))x^=B.get(j);else{B.set(j,x);break}}return B.size}
 const ra=rank(A),rg=rank(G),full=mask(all),contact=(i,j)=>i!==j&&L[i].some(x=>L[j].includes(x));
 const info=(name,E)=>{let r=mask(E),C=full^r,SX=ra-rank(A.map(v=>v&C)),SZ=rg-rank(G.map(v=>v&C)),lx=E.length-rank(G.map(v=>v&r))-SX,lz=E.length-rank(A.map(v=>v&r))-SZ,edges=E.reduce((s,i)=>s+all.filter(j=>!(r>>BigInt(j)&1n)&&contact(i,j)).length,0),crossA=A.filter(v=>(v&r)&&(v&C)).length,crossG=G.filter(v=>(v&r)&&(v&C)).length;return {name,size:E.length,stabilizerX:SX,stabilizerZ:SZ,logicalX:lx,logicalZ:lz,mixedEntropy:E.length-SX-SZ,pureZEntropy:E.length-SX-SZ-lz,contactCut:edges,crossChecks:crossA+crossG}}
 let E=all.filter(i=>L[i].every(x=>x%9!==0)),C=all.filter(i=>!E.includes(i)),regions=[info("matrix chart",E),info("complement",C),info("point star",all.filter(i=>L[i].includes(P[0]))),info("plane",all.filter(i=>L[i].every(x=>dot(P[0],x)===0))),info("contact ball",all.filter(i=>i===0||contact(0,i))),info("single line",[0])];
 ok(regions[0].size===81&&regions[0].logicalZ===48&&regions[0].logicalX===48&&regions[0].stabilizerX===0&&regions[0].stabilizerZ===0,"chart");
 // F4 characters represented by 1, omega, omega^2 as 1,2,3; addition XOR.
 const pow=[1,2,3],coords=Array.from({length:81},(_,i)=>c(i)),B=coords.filter(([a,b,c,d])=>m(a*d-b*c)!==0);
 let tests=0;for(let b of B)for(let a of [[1,0],[0,1],[1,1],[1,2]])for(let side=0;side<2;side++){let sum=0;for(let x=0;x<3;x++)for(let y=0;y<3;y++){let v=side?[x*a[0],y*a[0],x*a[1],y*a[1]]:[x*a[0],x*a[1],y*a[0],y*a[1]];sum^=pow[m(b.reduce((s,z,i)=>s+z*v[i],0))]}ok(sum===0,"character");tests++}
 let pairs=0;for(let b of B)for(let d of B){let sum=0;for(let a of coords)sum^=pow[m(a.reduce((s,z,i)=>s+z*(b[i]+d[i]),0))];ok(sum===(b.every((x,i)=>m(x+d[i])===0)?1:0),"pair");pairs++}
 let scaling=[];for(let m=1;m<=4;m++){let q=3,N=1,K=1,g=1;for(let j=0;j<m;j++){N*= (q**(2*m-j)-1)/(q**(m-j)-1);K*=q**(2*j+1)-1;g*=q**m-q**j}N=Math.round(N);let n=q**(m*m);scaling.push({m,N,K,chart:n,localLogical:g,entangledPairs:n-g,complementMixedEntropy:n-g+K-g,logicalFraction:g/K})}
 return {regions,characterTests:tests,pairTests:pairs,scaling};
}
console.log(JSON.stringify(chart(),null,2));
