"use strict";
const calc=function calc(){
 const Z=()=>[0,0,0],key=(a,b,x,y)=>[a,b,...x,...y].join(","),parse=k=>{let a=k.split(",").map(Number);return [a[0],a[1],a.slice(2,5),a.slice(5,8)]},add=(p,k,v)=>{let a=(p.get(k)||0)+v;if(a)p.set(k,a);else p.delete(k)},sum=(...ps)=>{let p=new Map;for(let q of ps)for(let [k,v] of q)add(p,k,v);return p},scale=(p,c)=>new Map([...p].map(([k,v])=>[k,c*v]).filter(([k,v])=>v)),sft=(x,i,d)=>x.map((v,j)=>v+(i===j?d:0)),lin=(a,x=Z(),c=1)=>[{a,x,c}],ls=(...p)=>p.flat(),lscale=(p,c)=>p.map(v=>({...v,c:v.c*c})),lt=(p,i,s=1)=>p.map(v=>({...v,x:sft(v.x,i,s)})),ld=(p,i)=>ls(lt(p,i),lscale(p,-1)),lb=(p,i)=>ls(p,lscale(lt(p,i,-1),-1)),pair=(a,b)=>{let p=new Map;for(let u of a)for(let v of b){let x=u,y=v,pos=u.x.findIndex((t,i)=>t!==v.x[i]);if(u.a>v.a||(u.a===v.a&&pos>=0&&u.x[pos]>v.x[pos])){x=v;y=u}add(p,key(x.a,y.a,x.x,y.x),x.c*y.c)}return p},T=(p,i,s=1)=>{let q=new Map;for(let [k,v] of p){let [a,b,x,y]=parse(k);add(q,key(a,b,sft(x,i,s),sft(y,i,s)),v)}return q},back=(p,i)=>sum(p,scale(T(p,i,-1),-1)),d=(p,i)=>scale(back(p,i),-1);
 const axes=[0,1,2],pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]],idx=(i,j)=>pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j)),bi=(i,j)=>3+([[0,1],[0,2],[1,2]].findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j)));
 function fieldModel(potential){
  let E=axes.map(i=>lin(i)),B=(i,j)=>i===j?[]:lin(bi(i,j),Z(),i<j?1:-1);
  if(potential){let A=axes.map(i=>lin(9+i)),P=(i,j)=>i===j?[]:lin(bi(i,j)+3,Z(),i<j?1:-1);E=axes.map(i=>ls(...axes.map(j=>lb(P(i,j),j))));B=(i,j)=>i===j?[]:ls(ld(A[j],i),lscale(ld(A[i],j),-1))}
  let Ed=axes.map(i=>lscale(ls(...axes.map(j=>lb(B(i,j),j))),-2)),Bd=(i,j)=>lscale(ls(ld(E[j],i),lscale(ld(E[i],j),-1)),2);
  let j=[],jd=[];for(let i of axes){let p=new Map,q=new Map;for(let k of axes)if(i!==k){let v=pair(B(i,k),ls(E[k],lt(E[k],i))),w=sum(pair(Bd(i,k),ls(E[k],lt(E[k],i))),pair(B(i,k),ls(Ed[k],lt(Ed[k],i))));p=sum(p,scale(sum(v,T(v,k,-1)),-1));q=sum(q,scale(sum(w,T(w,k,-1)),-1))}j.push(p);jd.push(q)}
  let ed=new Map;for(let i of axes){let v=pair(E[i],Ed[i]);ed=sum(ed,scale(sum(v,T(v,i,-1)),2))}for(let i of axes)for(let k of axes)if(i<k){let v=pair(B(i,k),Bd(i,k));ed=sum(ed,v,T(v,i,-1),T(v,k,-1),T(T(v,i,-1),k,-1))}
  if(sum(ed,scale(sum(...j.map((p,i)=>back(p,i))),2)).size)throw Error("energy");
  return {jd,j}
 }
 function jets(p){let c=new Map,J=axes.map(()=>new Map);for(let [k,v] of p){let [a,b,x,y]=parse(k),r=y.map((t,i)=>t-x[i]),s=key(a,b,Z(),r);add(c,s,v);for(let i of axes)add(J[i],s,-x[i]*v)}return [c,J]}
 function defects(p){let J=p.map(jets);return {constants:J.map(a=>a[0].size),antisym:pairs.filter(([i,j])=>i<j).map(([i,j])=>sum(J[i][1][j],scale(J[j][1][i],-1)).size)}}
 let raw=fieldModel(false),co=fieldModel(true),before=defects(raw.jd),after=defects(co.jd);
 let f=pairs.map(()=>new Map),pass=!after.constants.some(Boolean)&&!after.antisym.some(Boolean);
 if(pass){
  const move=(p,u)=>{let q=p;for(let i of axes)if(u[i])q=T(q,i,u[i]);return q},tel=u=>{let pre=Z(),out=[];for(let i of axes){let arr=[];for(let k=0;k<Math.abs(u[i]);k++)arr.push([sft(pre,i,u[i]>0?k+1:-k),u[i]>0?-1:1]);out.push(arr);pre[i]=u[i]}return out},put=(i,j,p,c=1)=>{f[idx(i,j)]=sum(f[idx(i,j)],scale(p,c))};
  let J=co.jd.map(jets);for(let [i,j] of pairs)put(i,j,J[i][1][j],i===j?1:2);
  for(let k of axes)for(let [s,c] of co.jd[k]){let [a,b,x,y]=parse(s),p=new Map([[key(a,b,Z(),y.map((t,i)=>t-x[i])),c]]);for(let i of axes)for(let [u,v] of tel(x)[i])for(let l of axes)for(let [w,r] of tel(u)[l]){let Q=scale(move(p,w),v*r);put(l,k,d(Q,i));put(i,k,d(Q,l));put(i,l,d(Q,k),-1)}}
  for(let i of axes){let r=sum(...axes.map(k=>scale(d(f[idx(i,k)],k),i===k?2:1)));if(sum(r,scale(co.jd[i],-2)).size)throw Error("stress")}
 }
 return {rawJets:before,coexactJets:after,rawTerms:raw.jd.map(p=>p.size),coexactTerms:co.jd.map(p=>p.size),stressReconstructed:pass,stressTerms:f.map(p=>p.size),scope:"Exact Maxwell energy-current identity and momentum source jets for raw E,B and coexact E=adj P, exact B=curl A. If stress reconstructed, local in potentials, not necessarily gauge invariant/local in E,B. Harmonic modes not included; no interacting Yang-Mills source."}
};
console.log(JSON.stringify(calc(),null,2));
