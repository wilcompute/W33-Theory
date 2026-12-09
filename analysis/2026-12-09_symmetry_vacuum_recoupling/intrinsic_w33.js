function intrinsic(){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,key=x=>x.join(","),canon=x=>x.map(v=>mod(v*x.find(y=>y))),sym=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),e=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>Number(i===j))),I=e.flat(),code=a=>a.reduceRight((s,x)=>s*3+x,0),norm=a=>a.find(x=>x)===2?a.map(x=>mod(-x)):a,mul=(A,B)=>{let C=Array(16);for(let j=0;j<4;j++)for(let i=0;i<4;i++)C[4*j+i]=(A[i]*B[4*j]+A[4+i]*B[4*j+1]+A[8+i]*B[4*j+2]+A[12+i]*B[4*j+3])%3;return C;},apply=(C,v)=>Array.from({length:4},(_,i)=>mod(v.reduce((s,x,j)=>s+C[4*j+i]*x,0)));
 const pts=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3)).filter(x=>x.find(y=>y)===1),pkeys=pts.map(key),lm=new Map();
 for(let a of pts)for(let b of pts)if(key(a)!==key(b)&&!sym(a,b)){let l=[...new Set([a,b,a.map((x,i)=>mod(x+b[i])),a.map((x,i)=>mod(x-b[i]))].map(x=>key(canon(x))))].sort();lm.set(l.join(";"),l);}
 const lines=[...lm.values()],li=new Map(lines.map((l,i)=>[l.join(";"),i])),sp=[];function cover(used,sel){if(used.size===40){sp.push(sel.slice().sort((a,b)=>a-b));return;}let v=pkeys.find(x=>!used.has(x));for(let i=0;i<40;i++)if(lines[i].includes(v)&&lines[i].every(x=>!used.has(x)))cover(new Set([...used,...lines[i]]),[...sel,i]);}cover(new Set(),[]);
 const si=new Map(sp.map((x,i)=>[x.join(","),i]));ck(lines.length===40&&sp.length===36,"geometry");
 const gens=[...e,[1,1,0,0]].map(v=>e.map(x=>x.map((y,j)=>mod(y+sym(v,x)*v[j]))).flat());gens.push(e.map((v,i)=>v.map(x=>mod(x*(i<2?1:-1)))).flat());
 const mats=[I],seen=new Set([code(I)]);for(let i=0;i<mats.length;i++)for(let G of gens){let M=norm(mul(mats[i],G)),k=code(M);if(!seen.has(k)){seen.add(k);mats.push(M);}}ck(mats.length===51840,"full group");
 const choices=sp.map(()=>[]);let involutions=0,anti=0;for(let A of mats){if(code(A)===code(I)||code(norm(mul(A,A)))!==code(I))continue;involutions++;if(sym(apply(A,e[0]),apply(A,e[2]))!==2)continue;anti++;let perm=lines.map(l=>li.get(l.map(k=>key(canon(apply(A,k.split(",").map(Number))))).sort().join(";"))),fixed=perm.flatMap((x,i)=>x===i?[i]:[]),k=si.get(fixed.join(","));if(k!==undefined)choices[k].push(A);}
 ck(choices.every(x=>x.length===1),"unique reflection");
 const d={mapping:lines.map(symplecticLine=>({symplecticLine}))},c={rootPairSpreadMap:sp.map(contexts=>({contexts}))},data={rows:choices.map(([A])=>({columns:e.map((_,i)=>A.slice(4*i,4*i+4))}))};
 return {groupOrder:mats.length,involutions,antiInvolutions:anti,uniqueSpreadReflections:choices.length,d,c,data};
}
function reconstruct(d,c,data){
 const ck=(v,m)=>{if(!v)throw Error(m)},mod=x=>(x%3+3)%3,key=x=>x.join(","),canon=x=>x.map(v=>mod(v*x.find(y=>y))),S=c.rootPairSpreadMap.map(x=>x.contexts),I=S.map((a,i)=>S.map((b,j)=>i===j?10:a.filter(x=>b.includes(x)).length)),adj=I.map(r=>r.map(x=>Number(x===1)));
 // Find an E6 tree using only intersections.
 let chosen;function seek(a,start){if(chosen)return;if(a.length===6){let ds=a.map(i=>a.reduce((s,j)=>s+adj[i][j],0));if(ds.slice().sort().join(",")!=="1,1,1,2,2,3")return;let center=a[ds.indexOf(3)],arms=[];for(let i of a.filter(i=>adj[center][i])){let n=1,p=center,j=i;while(ds[a.indexOf(j)]===2){let k=a.find(k=>k!==p&&adj[j][k]);if(n>5)return;p=j;j=k;n++;}arms.push(n);}if(arms.sort().join(",")==="1,2,2")chosen=a;return;}for(let i=start;i<36;i++)seek([...a,i],i+1);}
 seek([],0);ck(chosen,"E6 tree");
 const G=chosen.map(i=>chosen.map(j=>i===j?2:-adj[i][j])),ip=(a,b)=>a.reduce((s,x,i)=>s+x*b.reduce((z,y,j)=>z+y*G[i][j],0),0),unit=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>Number(i===j)));
 const lineKeys=d.mapping.map(l=>l.symplecticLine.slice().sort().join(";")),lineIndex=new Map(lineKeys.map((x,i)=>[x,i])),spreadIndex=new Map(S.map((a,i)=>[a.join(","),i]));
 const perms=data.rows.map(({columns:C})=>{let act=x=>key(canon(Array.from({length:4},(_,i)=>mod(C.reduce((s,c,j)=>s+c[i]*x[j],0))))),linePerm=d.mapping.map(l=>lineIndex.get(l.symplecticLine.map(x=>act(x.split(",").map(Number))).sort().join(";")));return S.map(a=>spreadIndex.get(a.map(i=>linePerm[i]).sort((a,b)=>a-b).join(",")));});
 // Use simple reflection action and Cartan matrix to generate root labels in coordinates; signs determined up to chosen orientations.
 const roots=unit.map((v,i)=>({v,label:chosen[i]})),idx=new Map(roots.map(x=>[key(x.v),x.label]));
 for(let i=0;i<roots.length;i++){let {v,label}=roots[i];for(let j=0;j<6;j++){let w=v.map((x,k)=>x-ip(v,unit[j])*unit[j][k]),l=perms[chosen[j]][label],k=key(w);ck(l!==undefined,"permutation");if(idx.has(k))ck(idx.get(k)===l,"label consistency");else{idx.set(k,l);roots.push({v:w,label:l});}}}
 ck(roots.length===72&&new Set(roots.map(x=>x.label)).size===36,"roots");
 let checks=0;for(let a of roots)for(let b of roots){ck(I[a.label][b.label]===(a.label===b.label?10:ip(a.v,b.v)===0?4:1),"metric");let v=b.v.map((x,i)=>x-ip(a.v,b.v)*a.v[i]);ck(idx.get(key(v))===perms[a.label][b.label],"reflection");checks++;}
 // Signs of triple Gram products are orientation invariant.
 let triple={};for(let i=0;i<36;i++)for(let j=i+1;j<36;j++)if(adj[i][j])for(let k=j+1;k<36;k++)if(adj[i][k]&&adj[j][k]){let a=roots.find(x=>x.label===i).v,b=roots.find(x=>x.label===j).v,c=roots.find(x=>x.label===k).v,s=ip(a,b)*ip(b,c)*ip(c,a);let image=perms[i][j],w=I[image][k];ck((s===1&&w===4)||(s===-1&&w===10),"triangle sign");triple[s]=(triple[s]||0)+1;}
 // Lie bracket in root coordinates plus Cartan, exact cocycle Jacobi.
 let dim=78,eps=(a,b)=>{let n=0;for(let i=0;i<6;i++){n+=a[i]*b[i];for(let j=0;j<i;j++)n+=a[i]*b[j]*G[i][j];}return n%2?-1:1;},ri=new Map(roots.map((r,i)=>[key(r.v),i])),B=Array.from({length:dim},()=>Array(dim));for(let i=0;i<dim;i++)for(let j=0;j<dim;j++){let z=[];if(i<72&&j<72){let a=roots[i].v,b=roots[j].v,k=ri.get(key(a.map((x,i)=>x+b[i]))),s=eps(a,b);if(k!==undefined)z=[[k,s]];else if(a.every((x,i)=>x===-b[i]))z=a.flatMap((v,i)=>v?[[72+i,s*v]]:[]);}else if(i>=72&&j<72){let n=ip(unit[i-72],roots[j].v);if(n)z=[[j,n]];}else if(i<72&&j>=72){let n=-ip(unit[j-72],roots[i].v);if(n)z=[[i,n]];}B[i][j]=z;}
 let jac=0;for(let i=0;i<dim;i++)for(let j=i+1;j<dim;j++)for(let k=j+1;k<dim;k++){let z=new Int16Array(dim);for(let [a,b,c] of [[i,j,k],[j,k,i],[k,i,j]])for(let [l,v] of B[b][c])for(let [m,w] of B[a][l])z[m]+=v*w;ck(z.every(x=>!x),"Jacobi");jac++;}
 return {simpleSpreadIndices:chosen,cartan:G,rootCount:roots.length,reflectionMetricChecks:checks,triangleSignProducts:triple,jacobiTriples:jac,roots};
}

const r=intrinsic();console.log(JSON.stringify({...r,reconstructed:reconstruct(r.d,r.c,r.data)},null,2));
