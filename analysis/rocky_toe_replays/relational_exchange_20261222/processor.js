const A=require('node:assert/strict'),q=x=>(x%3+3)%3,z=x=>(x%9+9)%9,R=[0,1,2];
const tensor=(a,b)=>a.flatMap(x=>b.map(y=>q(x*y)));
const code=l=>{if(!l)return {X:[],Z:[],LX:[1],LZ:[1]};const c=code(l-1),n=c.LX.length,o={X:[],Z:[],LX:tensor([0,1,2],c.LX),LZ:tensor([2,1,0],c.LZ)};for(const k of ['X','Z']){for(let b=0;b<3;b++)for(const r of c[k])o[k].push([...Array(b*n).fill(0),...r,...Array((2-b)*n).fill(0)]);o[k].push(tensor([1,1,1],c['L'+k]));}return o;};
const C=code(3), encode=(x)=>x.reduce((s,v,i)=>s+q(v)*3**i,0), evalr=(S,x)=>S.map(r=>r.reduce((s,v,i)=>s+v*x[i],0));
function audit(S,L){
 const table=new Map(),out={errors:0,degenerate:0,anyFaultyLabel:0};
 function f(list){const v=S.map(r=>list.reduce((s,[i,a])=>s+r[i]*a,0)),l=q(list.reduce((s,[i,a])=>s+L[i]*a,0)),k=encode(v);
 if(table.has(k)){A.equal(table.get(k),l);out.degenerate++;}else table.set(k,l);out.errors++;
 for(const j of R){const b=q(j+l);A.equal(q(b-table.get(k)),j);}}
 f([]);for(let i=0;i<27;i++)for(const a of [1,2])f([[i,a]]);
 for(let i=0;i<27;i++)for(let j=i+1;j<27;j++)for(const a of [1,2])for(const b of [1,2])f([[i,a],[j,b]]);
 for(let i=0;i<27;i++)for(let j=i+1;j<27;j++)for(let k=j+1;k<27;k++)for(const a of [1,2])for(const b of [1,2])for(const c of [1,2])f([[i,a],[j,b],[k,c]]);
 A.equal(out.errors,24859);return out;
}
for(const t of C.X){A.equal(q(evalr([C.LZ],t)[0]),0);A.ok(evalr(C.Z,t).every(x=>q(x)===0));}
for(const t of C.Z){A.equal(q(evalr([C.LX],t)[0]),0);A.ok(evalr(C.X,t).every(x=>q(x)===0));}
A.equal(q(evalr([C.LZ],C.LX)[0]),1);
const AZ=audit(C.Z,C.LZ),AX=audit(C.X,C.LX);
const f=[0,1,-1],coeff=[[0,0],[2,2],[1,2]];let phase=0,quad=0;
for(const m of R)for(const j of R){const [a,b]=coeff[m],gamma=-f[m];A.equal(z(f[q(j+m)]+3*(a*j*j+b*j)+gamma),z(f[j]));phase++;}
for(let l=1;l<=3;l++)for(const a of R)for(const j of R){const row=R.map(k=>q(a+k*j));A.equal(q(row.reduce((s,x)=>s+x*x,0)),q(2*j*j));A.equal(q(2**(l-1)*row.reduce((s,x)=>s+x*x,0)),q(2**l*j*j));quad++;}
for(const j of R)A.equal(z(Number(q(j-2)!==0)-Number(q(j-4)!==0)),z(f[j]));
const jerr=R.map(j=>z(f[j]+3*j));A.ok(String(jerr)!==String(f.map(z)));
console.log(JSON.stringify({AZ,AX,phase,quad,logicalMagicZPhaseExponents:jerr}));