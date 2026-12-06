function flagWitness(data){
 const p=data.pairs,A=data.adj,mod=x=>(x%3+3)%3,H=[...Array.from({length:3},(_,i)=>Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i))),[0,1,2,0,1,2,0,1,2]],l=[0,0,0,0,1,2,0,2,1],syn=v=>H.map(h=>mod(h.reduce((s,a,i)=>s+a*v[i],0))).join(""),log=v=>mod(l.reduce((s,a,i)=>s+a*v[i],0));
 let color=p.map(([i,j])=>Math.floor(i/3)===Math.floor(j/3)?Math.floor(i/3):i%3),triangle=null;for(let i=0;i<36;i++)for(let j=i+1;j<36;j++)for(let k=j+1;k<36;k++)if(A[i][j]&&A[i][k]&&A[j][k]&&!triangle)triangle=[i,j,k];
 if(A.some((r,i)=>r.some((x,j)=>x&&color[i]===color[j])))throw Error("formula");
 const M=p.map(([i,j])=>{let m=new Map();for(let a=0;a<3;a++)for(let b=0;b<3;b++){let v=Array(9).fill(0);v[i]=a;v[j]=b;m.set(syn(v),{v,l:log(v)})}return m}),witness=[];for(let i of triangle)for(let j of triangle)if(i<j){let r=[...M[i]].find(([s,a])=>M[j].has(s)&&M[j].get(s).l!==a.l);if(!r)throw Error("Z witness");witness.push({pairs:[p[i],p[j]],syndrome:r[0],errorA:r[1],errorB:M[j].get(r[0])})}
 return {colorFormula:color,colorCounts:[0,1,2].map(i=>color.filter(x=>x===i).length),triangle:triangle.map(i=>p[i]),witness,verifiedConflictEdges:A.reduce((s,r)=>s+r.filter(Boolean).length,0)/2};
}
const fs=require('fs'),path=require('path');console.log(JSON.stringify(flagWitness(JSON.parse(fs.readFileSync(path.join(__dirname,'../../data/toe_20261206_autonomous_flags.json'),'utf8'))),null,2));
