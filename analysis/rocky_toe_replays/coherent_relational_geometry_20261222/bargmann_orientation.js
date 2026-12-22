console.log(JSON.stringify((()=>{
// Ternary zero-character Lagrangian rays and exact Bargmann phases in Z[omega].
const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d],conj=([a,b])=>[a-b,-b],pow=[[1,0],[0,1],[-1,-1]],mod=x=>(x%3+3)%3,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function rays(n){let d=2*n,D=3**n,output=[];
function piv(a,k){if(!k)return [a];let res=[];for(let x=(a.at(-1)??-1)+1;x<=d-k;x++)res.push(...piv([...a,x],k-1));return res;}
const sp=(u,v)=>mod(dot(u.slice(0,n),v.slice(n))-dot(u.slice(n),v.slice(0,n)));
for(let ps of piv([],n)){const B=ps.map(p=>Array.from({length:d},(_,j)=>+(p===j))),free=[];for(let i=0;i<n;i++)for(let j=ps[i]+1;j<d;j++)if(!ps.includes(j))free.push([i,j]);
for(let k=0;k<3**free.length;k++){let x=k;for(let [i,j] of free){B[i][j]=x%3;x=Math.floor(x/3)}if(!B.every((u,i)=>B.slice(i+1).every(v=>sp(u,v)===0)))continue;
let V=Array.from({length:D},()=>[0,0]);for(let k=0;k<D;k++){let x=k,c=B.map(()=>{let a=x%3;x=Math.floor(x/3);return a});let w=Array.from({length:d},(_,j)=>mod(B.reduce((s,row,i)=>s+c[i]*row[j],0)));let a=w.slice(0,n),b=w.slice(n),z=a.reduce((s,x,i)=>s+x*3**i,0);V[z]=add(V[z],pow[mod(2*dot(a,b))]);}
let norm=V.reduce((s,[a,b])=>s+a*a+b*b-a*b,0);if(!norm)throw Error("zero ray");output.push({V,norm});
}}
return output;}
const hist={};for(let n=1;n<=2;n++){let V=rays(n),N=V.length,G=V.map(v=>V.map(w=>v.V.reduce((s,x,i)=>add(s,mul(conj(x),w.V[i])),[0,0]))),classes={},profile={},ex=null,checks=0;
for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)for(let k=j+1;k<N;k++){
 let z=mul(mul(G[i][j],G[j][k]),G[k][i]),type;
 if(z[1]===0)type=z[0]>0?'+1':'-1';else if(2*z[0]===z[1])type=z[1]>0?'+i':'-i';else throw Error('phase not fourth root');
 classes[type]=(classes[type]??0)+1;let edges=[[i,j],[j,k],[k,i]].filter(([a,b])=>{let [x,y]=G[a][b];return 3*(x*x+y*y-x*y)===V[a].norm*V[b].norm}).length;let tag=edges+':'+(type.endsWith('i')?'imaginary':type);profile[tag]=(profile[tag]??0)+1;checks++;
 if(!ex&&type.endsWith('i'))ex={triple:[i,j,k],z,den:V[i].norm*V[j].norm*V[k].norm};
}hist[n]={N,classes,profile,checks,example:ex};}
return hist;
})(),null,2));
