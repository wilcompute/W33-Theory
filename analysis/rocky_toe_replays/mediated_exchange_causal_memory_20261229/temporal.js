const m=x=>((x%3)+3)%3, A=x=>{if(!x)throw Error("assert")};const v=(n,d)=>Array.from({length:d},(_,i)=>Math.floor(n/3**i)%3),add=(a,b,j=1)=>a.map((x,i)=>m(x+j*b[i])),mul=(a,j)=>a.map(x=>m(x*j)),sp=(a,b)=>m(a.reduce((s,x,i)=>s+(i%2===0?x*b[i+1]-a[i+1]*b[i]:0),0)),zero=x=>x.every(i=>!i),key=x=>x.join(""),ray=x=>x.find(i=>i)!==2?x:mul(x,2);
const V=Array.from({length:81},(_,n)=>v(n,4));const rays=new Map(V.filter(x=>!zero(x)).map(x=>[key(ray(x)),ray(x)]));let proper=[...rays.values()].filter(x=>x[2]||x[3]),planes=new Set;
for(let a of proper)for(let b of proper)if(key(a)!==key(b)&&!sp(a,b)){let s=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)s.push(add(mul(a,i),b,j));if(s.every(x=>zero(x)||x[2]||x[3]))planes.add(s.map(key).sort().join(","))}
A(proper.length===36&&planes.size===24);
let byRank=[0,0,0,0,0],table=[],total=0,checked=0;for(let k=0;k<3;k++){let K=[1,36,24][k],d=6-2*k,D=Array.from({length:3**d},(_,n)=>v(n,d));let n2=0;for(let a of D)for(let b of D){checked++;if(sp(a,b)===2)n2++}A(n2===(3**d-1)*3**(d-1));for(let t=0;t<3;t++){let n=K*[1,4*3**d,n2][t]*3**(k+t);table.push({k,t,n});byRank[k+t]+=n;total+=n}}
A(total===3875689&&byRank[4]===46656);
// Bell-class copy comb: X_X X_A X_B X_Y, Z_X Z_A^-1 Z_B Z_Y^-1.
let a=[1,0,1,0,1,0,1,0], b=[0,1,0,2,0,1,0,2];A(sp(a,b)===0);
for(let i=0;i<3;i++)for(let j=0;j<3;j++){let g=add(mul(a,i),b,j);A(zero(g)||g[6]||g[7]);}
let pairs=[];for(let l0=0;l0<3;l0++)for(let l1=0;l1<3;l1++)for(let r0=0;r0<3;r0++)for(let r1=0;r1<3;r1++)if(m(l0+r0)===0&&m(l1+r1)===0)pairs.push([[l0,l1],[r0,r1]]);
A(pairs.length===9&&new Set(pairs.map(p=>p[0].join())).size===9&&new Set(pairs.map(p=>p[1].join())).size===9);
console.log(JSON.stringify({preRays:proper.length,preLagrangians:planes.size,exactResidualPairChecks:checked,byRank,total,table,pureCombFraction:576/(4*10*28*82),perfectBellRecordPairs:pairs,maxNecessaryMemory:9}));
