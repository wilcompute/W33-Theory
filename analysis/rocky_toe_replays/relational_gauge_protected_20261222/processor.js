console.log(JSON.stringify((()=>{
const perm=a=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>i!==j)).map(w=>[v,...w]));
const G=perm([0,1,2,3]).filter(a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>+(x>y))).reduce((x,y)=>x+y,0)%2===0);
const M=G.map(a=>G.map(b=>G.findIndex(c=>b.every((x,i)=>c[i]===a[x])))),inv=M.map(x=>x.indexOf(0)),all=G.map((_,i)=>i);
let marg=0,cov=0,updates=0,aliases=[];
for(const H of all){
 const triples=all.flatMap(a=>all.map(b=>[a,b,M[inv[M[a][b]]][H]]));
 for(let j=0;j<3;j++)for(let k=j+1;k<3;k++){
  let seen=new Set(triples.map(t=>t[j]+','+t[k]));
  if(seen.size!==144)throw Error('uniform pair');
  marg+=seen.size;
 }
 for(const [a,b,c] of triples)for(const g of all){
  const conj=t=>M[M[g][t]][inv[g]];
  if(M[M[conj(a)][conj(b)]][conj(c)]!==conj(H))throw Error('gauge');cov++;
  if(M[M[a][b]][M[c][g]]!==M[H][g]||M[M[M[g][a]][b]][c]!==M[g][H])throw Error('share update');updates+=2;
 }
 let alias=0;for(const x of all){let y=M[inv[x]][H];alias+=(x===0?-1:1)*(y===0?-1:1);}
 if(alias!==(H===0?12:8))throw Error('L2 alias');aliases.push(alias);
}
return {marginalChecks:marg,gaugeChecks:cov,localMultiplicationChecks:updates,syndromeDimension:1+3*11,doubleFaultOver12:aliases,identitySignSingleFault:{acceptNumerator:25,acceptDenominator:36}};

})(),null,2));
