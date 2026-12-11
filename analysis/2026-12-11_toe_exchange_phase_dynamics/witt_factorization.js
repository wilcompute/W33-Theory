const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_projective_vacuum_defects/transported_recoupling_results.json","analysis/2026-12-11_toe_orientation_scalar_dynamics/recoupling_blocks_results.json"];
function verify(d){
const A=JSON.parse(d[0]),B=JSON.parse(d[1]),R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%8+8)%8;
let blocks=B.components.filter(x=>x.rows.length===12).map(c=>c.rows.map(i=>c.cols.map(j=>{let e=A.F[i].find(x=>x.j===j);if(!e)return null;let s=8/Math.sqrt(e.den),v=e.c.slice(0,4).map((x,k)=>(x-e.c[k+4])*s),k=v.findIndex(x=>x);ck(v.filter(x=>x).length===1,"root");return [Math.abs(v[k]),k+(v[k]<0?4:0)]})));
function iso(A,B){
 let n=12,ra=Array(n).fill(-1),ca=ra.slice(),rp=ra.slice(),cp=ra.slice(),usedR=new Set(),usedC=new Set(),nodes=0;
 let rSig=M=>M.map(r=>r.map(x=>x?x[0]:0).sort().join()),cSig=M=>rSig(R(n).map(i=>R(n).map(j=>M[j][i]))),ar=rSig(A),br=rSig(B),ac=cSig(A),bc=cSig(B);
 function candidates(side,i){let isR=side===0,used=isR?usedR:usedC,sig=isR?ar[i]:ac[i],ss=isR?br:bc,other=isR?ca:ra,phase=isR?cp:rp,ans=[];for(let j of R(n))if(!used.has(j)&&sig===ss[j]){let z=null,ok=true;for(let k of R(n))if(other[k]>=0){let a=isR?A[i][k]:A[k][i],b=isR?B[j][other[k]]:B[other[k]][j];if((a?.[0]||0)!==(b?.[0]||0)){ok=false;break}if(a){let p=mod(b[1]-a[1]-phase[k]);if(z!==null&&p!==z){ok=false;break}z=p}}if(ok)ans.push([j,z??0])}return ans}
 function go(depth){nodes++;if(nodes>2000000)throw Error("limit");if(depth===24)return true;let best=null;for(let side of [0,1]){let a=side?ca:ra,other=side?ra:ca;for(let i of R(n))if(a[i]<0){let links=R(n).filter(k=>other[k]>=0&&(side?A[k][i]:A[i][k])).length;if(depth&&links===0)continue;let c=candidates(side,i);if(!c.length)return false;if(!best||c.length<best.c.length||c.length===best.c.length&&links>best.links)best={side,i,c,links}}}if(!best)return false;let {side,i,c}=best,a=side?ca:ra,p=side?cp:rp,u=side?usedC:usedR;for(let [j,z] of c){a[i]=j;p[i]=z;u.add(j);if(go(depth+1))return true;u.delete(j);a[i]=-1;p[i]=-1}return false}
 let ok=go(0);if(ok)for(let i of R(n))for(let j of R(n)){let a=A[i][j],b=B[ra[i]][ca[j]];ck(!a&&!b||a&&b&&a[0]===b[0]&&mod(a[1]+rp[i]+cp[j])===b[1],"iso")}
 return {ok,nodes,rows:ra,cols:ca,rowPhases:rp,colPhases:cp};
}
let classes=[],maps=[];for(let [i,M] of blocks.entries()){let hit=null;for(let c of classes){let x=iso(blocks[c.rep],M);if(x.ok){hit={rep:c.rep,...x};c.members.push(i);break}}if(!hit){classes.push({rep:i,members:[i]});hit={rep:i,...iso(M,M)}}maps.push(hit)}
// Exact sparse two-layer complex Hadamard factorization in cyclotomic integer units.
// U entries scaled by8. For each group of four high columns, take distinct normalized row restrictions (mod overall phase).
const basis=(M,cols)=>{let rows=[];for(let i of R(12)){let a=cols.map(j=>M[i][j]);if(a.some(x=>!x))continue;let p=a.map(x=>mod(x[1]-a[0][1]));if(!rows.some(x=>x.join()===p.join()))rows.push(p)}ck(rows.length===4,"patterns");return rows};
let fact=[];for(let M of blocks){let low=R(12).filter(i=>M[i].filter(Boolean).length===4),high=R(12).filter(i=>!low.includes(i)),cg=[];for(let i of low){let s=R(12).filter(j=>M[i][j]);if(!cg.some(x=>x.join()===s.join()))cg.push(s)}ck(cg.length===2&&cg.flat().length===8,"cols");let rg=[];for(let i of high){let s=R(12).filter(j=>M[i][j]?.[0]===4);let k=rg.findIndex(x=>x.s.join()===s.join());if(k<0)rg.push({s,rows:[i]});else rg[k].rows.push(i)}ck(rg.length===2&&rg.every(x=>x.rows.length===4),"rows");
 let U=M.map(r=>r.map(e=>{let a=Array(4).fill(0);if(e)a[e[1]%4]=e[0]*(e[1]>=4?-1:1);return a})),zero=()=>Array(4).fill(0),add=(a,b)=>a.map((x,i)=>x+b[i]),shift=(a,p)=>{let b=zero();for(let i of R(4)){let j=mod(i+p);b[j%4]+=a[i]*(j>=4?-1:1)}return b};
 let C=[];for(let cols of cg){let H=basis(M,cols);C.push({cols,H});for(let i of R(12)){let v=cols.map(j=>U[i][j]);for(let k of R(4)){let a=v.reduce((s,x,j)=>add(s,shift(x,-H[k][j])),zero());ck(a.every(x=>x%2===0),"divide");U[i][cols[k]]=a.map(x=>x/2)}}}
 let G=[];for(let {rows} of rg){let support=R(12).filter(j=>rows.some(i=>U[i][j].some(Boolean)));ck(support.length===4&&rows.every(i=>support.every(j=>U[i][j].filter(Boolean).length===1&&U[i][j].some(x=>Math.abs(x)===4))),"row support");let H=support.map(j=>rows.map(i=>{let a=U[i][j],k=a.findIndex(Boolean);return k+(a[k]<0?4:0)}));G.push({rows,support,H});for(let j of R(12)){let v=rows.map(i=>U[i][j]);for(let k of R(4)){let a=v.reduce((s,x,i)=>add(s,shift(x,-H[k][i])),zero());ck(a.every(x=>x%2===0),"row divide");U[rows[k]][j]=a.map(x=>x/2)}}}
 let mono=U.map(r=>r.flatMap((a,j)=>a.some(Boolean)?[{j,a}]:[]));ck(mono.every(r=>r.length===1&&r[0].a.filter(Boolean).length===1&&r[0].a.some(x=>Math.abs(x)===8))&&new Set(mono.map(r=>r[0].j)).size===12,"monomial");fact.push({columnHadamards:C,rowHadamards:G,monomial:mono.map(r=>r[0])})
}
return {blockCount:blocks.length,classes,maps,factorization:fact};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
