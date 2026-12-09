"use strict";
function flux(){
 const ck=(v,m)=>{if(!v)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j]);
 function rank(A){let M=A.map(r=>r.slice()),r=0;for(let j=0;j<4;j++){let k=r;while(k<4&&!M[k][j])k++;if(k===4)continue;[M[k],M[r]]=[M[r],M[k]];for(let i=0;i<4;i++)if(i!==r&&M[i][j])for(let l=j;l<4;l++)M[i][l]^=M[r][l];r++;}return r}
 let hist={},rows=[];
 for(let mask=0;mask<64;mask++){
  let B=Array.from({length:4},()=>Array(4).fill(0));for(let i=0;i<6;i++)if(mask>>i&1){let [a,b]=pairs[i];B[a][b]=B[b][a]=1}
  // signed left multiplication for generators U_i: sign from commuting through lower labels
  const sign=(i,s)=>{let n=0;for(let j=0;j<i;j++)n+=B[i][j]*((s>>j)&1);return (-1)**n;};
  let negative=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let s=0;s<16;s++)if(!(s&(1<<i))&&!(s&(1<<j))){
    let f=sign(i,s)*sign(j,s^1<<i)*sign(i,s^1<<i^1<<j)*sign(j,s^1<<j);ck(f===(-1)**B[i][j],"plaquette");negative+=Number(f===-1);
  }
  ck(negative===4*pop(mask),"flux count");
  // exact moment traces, Newton char polynomial
  let H=Array.from({length:16},(_,s)=>Array.from({length:16},(_,t)=>0n));for(let s=0;s<16;s++)for(let i=0;i<4;i++)H[s^1<<i][s]=BigInt(sign(i,s));
  let A=Array.from({length:16},(_,s)=>Array.from({length:16},(_,t)=>BigInt(s===t))),tr=[0n],co=[1n];
  for(let k=1;k<=16;k++){A=A.map((r)=>Array.from({length:16},(_,s)=>r.reduce((z,v,t)=>z+v*H[t][s],0n)));tr.push(A.reduce((z,r,s)=>z+r[s],0n));let c=0n;for(let j=1;j<=k;j++)c-=co[k-j]*tr[j];ck(c%BigInt(k)===0n,"Newton");co.push(c/BigInt(k));}
  ck(tr[4]===BigInt(640-64*pop(mask)),"fourth moment"); // unsigned trace4 = 640, all anticommute =256
  let key=co.map(String).join(",");hist[key]??={count:0,byRank:{},representative:mask,coefficients:co.map(String),trace4:String(tr[4]),trace6:String(tr[6])};hist[key].count++;let r=rank(B);hist[key].byRank[r]=(hist[key].byRank[r]||0)+1;
  rows.push({mask,rank:r,negativeSquares:negative,trace4:String(tr[4]),trace6:String(tr[6]),spectrumClass:key});
 }
 return {patterns:64,classes:Object.values(hist),rankCounts:rows.reduce((m,r)=>(m[r.rank]=(m[r.rank]||0)+1,m),{}),rows,examples:{unsigned:rows[0],pairedPauli:rows[33],allAnticommuting:rows[63]}};
}
console.log(JSON.stringify(flux(),null,2));
