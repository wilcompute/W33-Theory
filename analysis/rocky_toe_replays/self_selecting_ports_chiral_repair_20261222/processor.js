console.log(JSON.stringify((()=>{
function det(A){A=A.map(x=>x.map(BigInt));let d=1n,sign=1n;for(let i=0;i<A.length-1;i++){if(!A[i][i]){let k=A.findIndex((r,j)=>j>i&&r[i]);if(k<0)return 0n;[A[i],A[k]]=[A[k],A[i]];sign=-sign}const p=A[i][i];for(let j=i+1;j<A.length;j++)for(let k=i+1;k<A.length;k++)A[j][k]=(p*A[j][k]-A[j][i]*A[i][k])/d;d=p;}return sign*A.at(-1).at(-1)}
let deck=0;for(let m=3;m<=25;m++){
 const W=Array.from({length:m},(_,i)=>Array.from({length:m-1},(_,j)=>(i===m-1?-2:2*(i===j))-((i+1)%m===m-1?-1:+((i+1)%m===j))));
 for(let j=0;j<m;j++){let d=det(W.filter((_,i)=>i!==j));if(d*d!==((1n<<BigInt(m))-1n)**2n)throw Error('deck');deck++;}
}
const perm=a=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>i!==j)).map(w=>[v,...w]));
const G=perm([0,1,2,3]).filter(a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>+(x>y))).reduce((x,y)=>x+y,0)%2===0);
const mul=(a,b)=>G.findIndex(c=>b.every((x,i)=>c[i]===a[x]));
const M=G.map(a=>G.map(b=>mul(a,b))),inv=M.map(x=>x.indexOf(0)),con=(g,x)=>M[M[g][x]][inv[g]];
const S=M.map((_,i)=>i).filter(i=>M[M[i][i]][i]===0);
const canon=z=>G.map((_,g)=>z.map(x=>con(g,x)).join(',')).sort()[0];
const triple=[];for(let a of S)for(let b of S)for(let c of S)triple.push([a,b,c]);
const orb=new Set(triple.map(canon)), h=z=>[con(z[0],z[1]),z[0],z[2]], hi=z=>[z[1],con(inv[z[1]],z[0]),z[2]];
let cycles={},est=0;
for(const r of orb){const x=r.split(',').map(Number);let y=x,l=0;do{const z=h(y);if(String(hi(z))!==String(y))throw Error('inverse');l++;y=z;}while(canon(y)!==r);cycles[l]=(cycles[l]??0)+1;est+=l;}
for(let l in cycles)cycles[l]/=+l;
let burn=0,bt=0n;for(let g=0;g<12;g++){let q=M[g].filter((v,i)=>v===M[i][g]).length,r=S.filter(x=>con(g,x)===x).length;burn+=r**3;bt+=BigInt(q)**336n*BigInt(r)**3n;}
if(burn!==12*orb.size||bt!==12n**336n*9n**3n+3n*4n**336n+8n*3n**339n)throw Error('Burnside');
return {deck,triples:triple.length,orbits:orb.size,cycles,checks:est,fullSectorDigits:String(bt/12n).length};
})(),null,2));
