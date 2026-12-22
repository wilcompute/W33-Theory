console.log(JSON.stringify((()=>{
// Exact small-relator elimination for square complexes of rank-two symplectic point/line geometries.
function geom(q,dual){const d=4,mod=x=>(x%q+q)%q,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),
sp=(u,v)=>mod(dot(u.slice(0,2),v.slice(2))-dot(u.slice(2),v.slice(0,2)));
let V=[];if(!dual){for(let p=0;p<4;p++)for(let j=0;j<q**(3-p);j++){let v=Array(4).fill(0),x=j;v[p]=1;for(let i=p+1;i<4;i++){v[i]=x%q;x=Math.floor(x/q);}V.push(v);}}
else for(let p=0;p<d;p++)for(let r=p+1;r<d;r++){let ps=[p,r],B=ps.map(t=>Array.from({length:d},(_,j)=>+(j===t))),free=[];
for(let i=0;i<2;i++)for(let j=ps[i]+1;j<d;j++)if(!ps.includes(j))free.push([i,j]);
for(let k=0;k<q**free.length;k++){let x=k;for(let [i,j] of free){B[i][j]=x%q;x=Math.floor(x/q)}if(sp(B[0],B[1]))continue;let S=new Set();
for(let a=0;a<q;a++)for(let b=0;b<q;b++)if(a||b){let w=Array.from({length:d},(_,j)=>mod(a*B[0][j]+b*B[1][j]));S.add(w.reduce((s,x,i)=>s+x*q**i,0));}V.push(S);}}
let N=V.length,adj=Array.from({length:N},()=>[]),A=Array.from({length:N},()=>new Uint8Array(N)),ids=Array.from({length:N},()=>new Int32Array(N));let E=0;
for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){let ok=dual?[...V[i]].some(x=>V[j].has(x)):sp(V[i],V[j])===0;if(ok){adj[i].push(j);adj[j].push(i);A[i][j]=A[j][i]=1;ids[i][j]=++E;ids[j][i]=-E;}}
let visited=new Set([0]),todo=[0],tree=new Set();for(let i of todo)for(let j of adj[i])if(!visited.has(j)){visited.add(j);todo.push(j);tree.add(Math.abs(ids[i][j]));}
let nr=E-N+1,par=Array.from({length:E+1},(_,i)=>tree.has(i)?0:i);
const find=x=>{let k=Math.abs(x);if(!k)return 0;if(par[k]===k)return x;let y=find(par[k]);par[k]=y;return x<0?-y:y;};
let killed=0;
function join(a,b){a=find(a);b=find(b);if(a===b)return false;if(a===-b&&a)return false;if(!a){par[Math.abs(b)]=0;killed++;}else{par[Math.abs(a)]=a<0?-b:b;killed++;}return true;}
function red(w){let t=[];for(let x of w){x=find(x);if(!x)continue;if(t.at(-1)===-x)t.pop();else t.push(x);}while(t.length>1&&t[0]===-t.at(-1))t=t.slice(1,-1);return t;}
let rel=[],squares=0;for(let a=0;a<N;a++)for(let c=a+1;c<N;c++)if(!A[a][c]){let common=adj[a].filter(b=>A[b][c]);for(let i=0;i<common.length;i++)for(let j=i+1;j<common.length;j++){let b=common[i],d=common[j];if(a>b||a>d||A[b][d])continue;squares++;let w=red([ids[a][b],ids[b][c],ids[c][d],ids[d][a]]);if(w.length===1)join(w[0],0);else if(w.length===2&&join(w[0],-w[1])){}else if(w.length)rel.push(w);}}
let rounds=0;while(true){let old=killed,remain=[];for(let w of rel){w=red(w);if(w.length===1)join(w[0],0);else if(w.length===2&&join(w[0],-w[1])){}else if(w.length)remain.push(w);}rel=remain;rounds++;if(killed===old)break;}
let final=new Set(Array.from({length:E},(_,i)=>Math.abs(find(i+1))).filter(Boolean)),words=[...new Set(rel.map(w=>red(w).join(',')))].filter(Boolean);
let generators=[...final],parsed=words.map(w=>w.split(',').map(Number)),group;
if(generators.length===1){let ex=parsed.map(w=>w.reduce((s,x)=>s+Math.sign(x),0)),g=ex.reduce((z,x)=>{x=Math.abs(x);while(x)[z,x]=[x,z%x];return z},0);group='Z'+g;}
else if(generators.length===2){let [x,y]=generators;if(!parsed.every(w=>w.filter(t=>Math.abs(t)===x).length%2===0&&w.filter(t=>Math.abs(t)===y).length%2===0))throw Error('extra abelian relation');if(!generators.every(g=>parsed.some(w=>w.length===2&&w[0]===w[1]&&Math.abs(w[0])===g)))throw Error('involutions');if(!parsed.some(w=>w.length===4&&Math.abs(w[0])!==Math.abs(w[1])&&Math.abs(w[0])===Math.abs(w[2])&&Math.abs(w[1])===Math.abs(w[3])))throw Error('commutation');group='Z2xZ2';}
else throw Error('unresolved group');
if(group!==(!dual?'Z2':q%4===3?'Z4':'Z2xZ2'))throw Error('classification');
return {q,dual,group,N,E,squares,cycleRank:nr,eliminated:killed,remaining:final.size,relators:words.length<=20?words:words.slice(0,20),distinctRelators:words.length,rounds};
}
return [[3,0],[3,1],[5,0],[5,1],[7,0],[7,1]].map(([q,d])=>geom(q,d));
})(),null,2));
