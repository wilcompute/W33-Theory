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

 const comps=[[0],[1],[2],[0,1],[0,2],[1,2]];
 let A=axes.map(i=>lin(9+i)),P=(i,j)=>i===j?[]:lin(bi(i,j)+3,Z(),i<j?1:-1);
 let potential=axes.map(i=>ls(...axes.map(j=>lb(P(i,j),j)))).concat(comps.slice(3).map(([i,j])=>ls(ld(A[j],i),lscale(ld(A[i],j),-1))));
 function moveLin(a,x){return a.map(v=>({...v,x:v.x.map((u,i)=>u+x[i])}))}
 const prime=1009,mod=x=>(x%prime+prime)%prime,inv=x=>{let a=1,b=x;for(let n=prime-2;n;n>>=1,b=mod(b*b))if(n&1)a=mod(a*b);return a};
 const vec=(p,i)=>new Map([...p].map(([k,v])=>[i+":"+k,v])),merge=(...p)=>sum(...p),target=merge(...co.jd.map((p,i)=>vec(scale(p,2),i)));
 let candidates=[],seen=new Set,piv=new Map,rank=0,tries=[];
 function insert(row,tag){
  let r=new Map([...row].map(([k,v])=>[k,mod(v)]).filter(([k,v])=>v)),w=new Map([[tag,1]]);
  while(r.size){let k=[...r.keys()].sort()[0],c=r.get(k);if(!piv.has(k)){let a=inv(c);piv.set(k,[new Map([...r].map(([k,v])=>[k,mod(v*a)])),new Map([...w].map(([k,v])=>[k,mod(v*a)]))]);rank++;return null}
   let [v,u]=piv.get(k);for(let [i,t] of v){let x=mod((r.get(i)||0)-c*t);if(x)r.set(i,x);else r.delete(i)}for(let [i,t] of u){let x=mod((w.get(i)||0)-c*t);if(x)w.set(i,x);else w.delete(i)}
  }return w
 }
 function solve(){let r=new Map([...target].map(([k,v])=>[k,mod(v)]).filter(([k,v])=>v)),w=new Map;while(r.size){let k=[...r.keys()].sort()[0],c=r.get(k);if(!piv.has(k))return null;let [v,u]=piv.get(k);for(let [i,t] of v){let x=mod((r.get(i)||0)-c*t);if(x)r.set(i,x);else r.delete(i)}for(let [i,t] of u){let x=mod((w.get(i)||0)+c*t);if(x)w.set(i,x);else w.delete(i)}}return w}
 function positions(a,i,j,R){let c=axes.map(k=>+(k===i)+ +(k===j)- +(comps[a].includes(k)));let out=[];for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let z=-2;z<=2;z++){let u=[x,y,z];if(u.every((v,k)=>Math.abs(2*v-c[k])<=R))out.push(u)}return out}
 let answer=null;
 for(let R of [1,2]){
  for(let [i,j] of pairs){let types=i===j?comps.map((_,a)=>[a,a]):[[i,j],...axes.filter(k=>k!==i&&k!==j).map(k=>[bi(i,k),bi(j,k)])];
   for(let [a,b] of types)for(let x of positions(a,i,j,R))for(let y of positions(b,i,j,R)){
    if(a===b&&x.join(",")>y.join(","))continue;
    let k=JSON.stringify([i,j,a,b,x,y]);if(seen.has(k))continue;seen.add(k);
    let P=pair(moveLin(potential[a],x),moveLin(potential[b],y)),col=i===j?vec(scale(d(P,i),2),i):merge(vec(d(P,j),i),vec(d(P,i),j));
    let id=candidates.length;candidates.push({i,j,a,b,x,y,col});insert(col,id)
   }
  }
  answer=solve();tries.push({R,candidates:candidates.length,rank,solved:!!answer});if(answer)break
 }
 if(!answer)return {tries,scope:"No solution in tested stress stencil ansatz mod 1009; not no-go outside ansatz."};
 let coeff=[];let check=new Map;for(let [id,c] of answer){let rat=null;for(let d=1;d<=32&&!rat;d++){let n=mod(c*d);if(n>prime/2)n-=prime;if(Math.abs(n)<=32)rat=[n,d]}if(!rat)throw Error("rational reconstruction");let {col,...rest}=candidates[id];coeff.push({...rest,n:rat[0],den:rat[1]})}
 let gcd=(a,b)=>b?gcd(b,a%b):a,den=coeff.reduce((a,x)=>a*x.den/gcd(a,x.den),1);
 for(let [id,c] of answer){let v=coeff.find(x=>{let t=candidates[id];return x.i===t.i&&x.j===t.j&&x.a===t.a&&x.b===t.b&&x.x.join(",")===t.x.join(",")&&x.y.join(",")===t.y.join(",")});check=sum(check,scale(candidates[id].col,v.n*den/v.den))}
 let residual=sum(check,scale(target,-den));if(residual.size)throw Error("not exact "+residual.size);
 return {tries,coeff,den,exactResidual:0,scope:"Explicit gauge-invariant Maxwell stress polynomial in local E,B variables, verified after exact substitution of closed/coexact fields. Current scale2, stress scale4. Free noncompact Maxwell, no nonlinear interacting Yang-Mills."}
};
console.log(JSON.stringify(calc(),null,2));
