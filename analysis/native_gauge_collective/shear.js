function shear(){
 const ok=(x,s)=>{if(!x)throw Error(s)},ps=[];function perm(a,i){if(i===4){ps.push(a.slice());return}for(let j=i;j<4;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}perm([0,1,2,3],0);
 const cycles=p=>{let a=new Set([0,1,2,3]),r=[];while(a.size){let i=a.values().next().value,j=i,k=0;do{a.delete(j);j=p[j];k++}while(j!==i);r.push(k)}return r.sort().join("")};
 const tab={"1111":[1,1,2,3,3],"112":[1,-1,0,1,-1],"22":[1,1,2,-1,-1],"13":[1,1,-1,0,0],"4":[1,-1,0,-1,1]},chi=p=>p.filter((x,i)=>x===i).length-1,sy=p=>(chi(p)**2+chi(p.map(x=>p[x])))/2-1,inner=f=>tab["1111"].map((_,j)=>ps.reduce((s,p)=>s+f(p)*tab[cycles(p)][j],0)/24),shearRep=inner(sy);
 // H1 action on its own completion torsor: three other same-ruling and four opposite-ruling; S4 on pairings and vertices.
 const pairs=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]],key=a=>a.map(b=>b.slice().sort().join("")).sort().join("|"),fixedPairs=p=>pairs.filter(a=>key(a.map(b=>b.map(i=>p[i])))===key(a)).length,completion=inner(p=>1+fixedPairs(p)+p.filter((x,i)=>x===i).length),other=inner(p=>p.filter((x,i)=>x===i).length===4?8:cycles(p)==="13"?2:0);
 ok(shearRep.join()==="0,0,1,1,0"&&completion.join()==="3,0,1,1,0","representation");
 let rows=[];for(let s of [2.4,2.7,2.85,2.97]){let gamma=1-s/3,vb2=s*(s+3)/(5*(3-s)),v02=.8,d=vb2-v02;
 let dispersion=[];for(let k of [.001,.01,.03,.05,.1,.2,.5,1,2,5,10]){let a=1+vb2*k*k,disc=Math.sqrt(a*a-4*v02*k*k),up=(a+disc)/2,lo=v02*k*k/up,der=2*vb2*k,dd=(a*der-4*v02*k)/disc,vgUp=(der+dd)/(4*Math.sqrt(up)),vgLo=(der-dd)/(4*Math.sqrt(lo));ok(lo>0&&up>0,"stable");dispersion.push({kOverGap:k,omegaMinus:Math.sqrt(lo),omegaPlus:Math.sqrt(up),groupMinus:vgLo,groupPlus:vgUp})}let first=0;for(let k=.0001;k<2;k+=.0001){let a=1+vb2*k*k,D=Math.sqrt(a*a-4*v02*k*k),v=(2*vb2*k+(2*a*vb2*k-4*v02*k)/D)/(4*Math.sqrt((a+D)/2));if(v>1){first=k;break}}
 rows.push({s,w:-s/3,gamma,vBare2:vb2,vRelaxed2:v02,frontSpeed:Math.sqrt(vb2),firstUpperGroupAboveOne:first,dispersion})}
 return {irreps:["trivial","sign","2","standard3","signed3"],shearRep,completion,standardBoundaryRestriction:other,rows};
}
console.log(JSON.stringify(shear(),null,2));
