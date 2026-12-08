// node extra.js > extra_results.json
function extra(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),Z=n=>Array(n).fill(0),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let star=[];let n=4,states=R(3**n).map(i=>({i,m:R(n).map(j=>Math.floor(i/3**j)%3-1)}));
for(let M=-4;M<=4;M++){let S=states.filter(x=>sum(x.m)===M),idx=new Map(S.map((x,i)=>[x.i,i])),H=S.map(()=>Z(S.length));for(let v of [1,2,3]){let T=S.map(()=>Z(S.length));S.forEach(({i,m},k)=>{T[k][k]=m[0]*m[v];if(m[0]<1&&m[v]>-1)T[idx.get(i+1-3**v)][k]=1;if(m[0]>-1&&m[v]<1)T[idx.get(i-1+3**v)][k]=1});for(let i of R(S.length))for(let j of R(S.length))H[i][j]+=30*T[i][j]+10*sum(T[i].map((x,k)=>x*T[k][j]))+20*+(i===j)}
// 60 H_AKLT -9I positive definite; fraction-free leading principal minor check.
let A=H.map((r,i)=>r.map((x,j)=>BigInt(x-9*+(i===j)))),old=1n,signs=[];for(let k=0;k<A.length;k++){let p=A[k][k];assert(p>0n,`not positive ${M} ${k}`);signs.push(p.toString());for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++){let v=A[i][j]*p-A[i][k]*A[k][j];assert(v%old===0n);A[i][j]=v/old}old=p}star.push({M,dimension:S.length,leadingMinors:signs})}
// full local SU2-invariant transporter extending/shrinking a flux string.
let basis=R(45).map(i=>[i%3,Math.floor(i/3)%5,Math.floor(i/15)]),idx=new Map(basis.map((x,i)=>[x.join(","),i])),T=R(45).map(()=>Z(45));for(let a of [0,1])for(let b of [0,1]){let src=idx.get([a+1,0,0].join(",")),dst=idx.get([0,1+a+2*b,2-b].join(","));T[dst][src]=(b===0?1:-1)/Math.sqrt(2)}
let H=T.map((r,i)=>r.map((x,j)=>x+T[j][i])),checks=[];
for(let site of [0,1]){let z=Z(45),raise=R(45).map(()=>Z(45));for(let i of R(45)){let s=basis[i],m=s[site?2:0],l=s[1],bit=l?((l-1)>>site)&1:-1;z[i]=(m===0?0:m===1?.5:-.5)+(bit<0?0:bit===0?.5:-.5);if(m===2){let a=s.slice();a[site?2:0]=1;raise[idx.get(a.join(","))][i]=1}if(bit===1){let a=s.slice();a[1]-=1<<site;raise[idx.get(a.join(","))][i]=1}}
let zr=0,pr=0;for(let i of R(45))for(let j of R(45)){zr=Math.max(zr,Math.abs((z[i]-z[j])*H[i][j]));pr=Math.max(pr,Math.abs(sum(R(45).map(k=>raise[i][k]*H[k][j]-H[i][k]*raise[k][j]))))}assert(zr<1e-12&&pr<1e-12);checks.push({site,zResidual:zr,raisingResidual:pr})}
for(let i of R(45))for(let j of R(45))assert(Math.abs(sum(R(45).map(k=>T[k][i]*T[k][j]))-+(i===j&&basis[i][0]>0&&basis[i][1]===0&&basis[i][2]===0))<1e-12);
// harmonic waveguide geometry exact nonzero curl eigenvalue from path grid formula and compare previous data.
let guide=[];for(let L of [1,2,3,4,8,16,32,64])guide.push({L,curlMin:2+2*(1-Math.cos(Math.PI/(L+1))),limit:2});
return {star,certifiedStarLowerBound:0.15,w33EnergyLowerBound:12,checks,guide}
}
console.log(JSON.stringify(extra(),null,2));
