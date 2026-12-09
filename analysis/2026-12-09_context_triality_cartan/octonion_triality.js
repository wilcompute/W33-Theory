function octonions(){
 const ck=(x,m)=>{if(!x)throw Error(m)},add=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),conj=a=>a.map((x,i)=>i?-x:x),qm=(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]],om=(x,y)=>{let a=x.slice(0,4),b=x.slice(4),c=y.slice(0,4),d=y.slice(4);return [...add(qm(a,c),neg(qm(conj(d),b))),...add(qm(d,a),qm(b,conj(c)))];},E=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>Number(i===j))),T=E.map(a=>E.map(b=>om(a,b))),L=T.map(m=>E.map((_,i)=>m.map(c=>c[i]))),tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),mm=(A,B)=>A.map(r=>B[0].map((_,i)=>r.reduce((s,x,j)=>s+x*B[j][i],0)));
 for(let i=0;i<8;i++)for(let j=0;j<8;j++){let a=mm(tr(L[i]),L[j]),b=mm(tr(L[j]),L[i]);ck(a.every((r,k)=>r.every((x,l)=>x+b[k][l]===2*Number(i===j&&k===l))),"Clifford");}
 const pairs=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)pairs.push([i,j]);
 const skew=pairs.map(([a,b])=>E.map((_,i)=>E.map((_,j)=>Number(i===a&&j===b)-Number(i===b&&j===a))));
 // B L(v) - L(v) C - L(A v)=0. Each skew block 28 columns.
 const equations=[];for(let v=0;v<8;v++)for(let i=0;i<8;i++)for(let j=0;j<8;j++){
 let row=[];for(let G of skew)row.push(-G.reduce((s,r,k)=>s+r[v]*L[k][i][j],0));for(let G of skew)row.push(G[i].reduce((s,x,k)=>s+x*L[v][k][j],0));for(let G of skew)row.push(-L[v][i].reduce((s,x,k)=>s+x*G[k][j],0));equations.push(row);}
 const p=101,mod=x=>(x%p+p)%p,rank=M=>{let A=M.map(r=>r.map(mod)),n=0;for(let j=0;j<A[0].length;j++){let k=n;while(k<A.length&&!A[k][j])k++;if(k===A.length)continue;[A[k],A[n]]=[A[n],A[k]];let z=1;while(z*A[n][j]%p!==1)z++;for(let l=j;l<A[n].length;l++)A[n][l]=A[n][l]*z%p;for(let k=n+1;k<A.length;k++){let z=A[k][j];if(z)for(let l=j;l<A[n].length;l++)A[k][l]=mod(A[k][l]-z*A[n][l]);}n++;}return n;};
 let r=rank(equations),proj=[0,1,2].map(k=>rank(equations.map(row=>row.filter((_,j)=>Math.floor(j/28)!==k))));ck(r===56&&proj.every(x=>x===56),"triality");
 // Lower bound real kernel dimension28: spin bivector construction in two spin sectors.
 let gam=L.map(A=>Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>i<8&&j>=8?A[i][j-8]:i>=8&&j<8?A[j][i-8]:0)));
 let volume=gam.reduce(mm,Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>Number(i===j))));ck(volume.every((r,i)=>r.every((x,j)=>x===Number(i===j)*(i<8?volume[0][0]:-volume[0][0]))),"volume");
 let verified=0;for(let [a,b] of pairs){let K=mm(gam[a],gam[b]);let B=K.slice(0,8).map(r=>r.slice(0,8)),C=K.slice(8).map(r=>r.slice(8)),A=skew[pairs.findIndex(x=>x[0]===a&&x[1]===b)].map(r=>r.map(x=>2*x));for(let v=0;v<8;v++){let bl=mm(B,L[v]),lc=mm(L[v],C);ck(bl.every((r,i)=>r.every((x,j)=>x-lc[i][j]===A.reduce((s,r,k)=>s+r[v]*L[k][i][j],0))),"explicit spin generators");verified++;}}
 let a=E[1],b=E[2],c=E[4],assoc=add(om(om(a,b),c),neg(om(a,om(b,c))));
 return {trialityEquations:equations.length,unknowns:84,rankMod101:r,explicitGeneratorCount:28,projectionComplementRanks:proj,explicitGeneratorChecks:verified,cliffordChecks:64,volumeDiagonal:volume.map((r,i)=>r[i]),associatorExample:assoc};
}
console.log(JSON.stringify(octonions(),null,2));
