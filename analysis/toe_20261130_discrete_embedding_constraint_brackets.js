"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),A=(x,s)=>{if(!x)throw Error(s)},add=(x,y)=>x.map((v,i)=>v+y[i]),sub=(x,y)=>x.map((v,i)=>v-y[i]),sc=(x,s)=>x.map(v=>v*s),eta=(x,y)=>-x[0]*y[0]+x[1]*y[1],err=(x,y)=>Math.max(...x.map((r,i)=>Math.hypot(...sub(r,y[i])))),rows=[];
for(let n of [16,32,64,128,256]){
let h=2*Math.PI/n,p=a(n,i=>h*i),X=p.map(x=>[.19*Math.sin(x)+.08*Math.cos(2*x),x+.11*Math.sin(2*x)]),N=p.map(x=>1+.2*Math.cos(x)+.1*Math.sin(3*x)),M=p.map(x=>.7+.3*Math.sin(2*x)-.15*Math.cos(3*x)),D=(v,wrap=false)=>a(n,i=>{let x=v[(i+1)%n].slice(),y=v[(i+n-1)%n].slice();if(wrap&&i===n-1)x[1]+=2*Math.PI;if(wrap&&i===0)y[1]-=2*Math.PI;return sc(sub(x,y),1/(2*h))}),d=D(X,true),l=d.map(v=>Math.sqrt(eta(v,v))),s=d.map((v,i)=>sc(v,1/l[i])),normal=s.map(v=>[v[1],v[0]]),HN=normal.map((v,i)=>sc(v,N[i])),HM=normal.map((v,i)=>sc(v,M[i])),DN=d.map((v,i)=>sc(v,N[i])),DM=d.map((v,i)=>sc(v,M[i]));
A(Math.min(...l)>0,"spacelike");
let dn=D(HN),dm=D(HM),hh=s.map((v,i)=>sc(v,(-M[i]*eta(normal[i],dn[i])+N[i]*eta(normal[i],dm[i]))/l[i])),dN=D(N.map(x=>[x,0])).map(v=>v[0]),dM=D(M.map(x=>[x,0])).map(v=>v[0]),hh0=d.map((v,i)=>sc(v,(M[i]*dN[i]-N[i]*dM[i])/(l[i]**2))),ddn=D(DN),ddm=D(DM),dd=ddn.map((v,i)=>sub(sc(v,M[i]),sc(ddm[i],N[i]))),dd0=d.map((v,i)=>sc(v,M[i]*dN[i]-N[i]*dM[i])),dh=s.map((v,i)=>sub(sc(v,-M[i]*eta(normal[i],ddn[i])/l[i]),sc(dm[i],N[i]))),dh0=normal.map((v,i)=>sc(v,-N[i]*dM[i]));
function fields(Y,P,typ){let d=D(Y,true);return d.map((v,i)=>typ==="D"?sc(v,P[i]):sc([v[1],v[0]],P[i]/Math.sqrt(eta(v,v))))}
function bracket(P,typ,Q,typ2){let e=1e-6,u=fields(X,P,typ),v=fields(X,Q,typ2),du=fields(X.map((x,i)=>add(x,sc(u[i],e))),Q,typ2),dl=fields(X.map((x,i)=>sub(x,sc(u[i],e))),Q,typ2),dv=fields(X.map((x,i)=>add(x,sc(v[i],e))),P,typ),dr=fields(X.map((x,i)=>sub(x,sc(v[i],e))),P,typ);return du.map((x,i)=>sc(sub(sub(x,dl[i]),sub(dv[i],dr[i])),1/(2*e)))}
let numerical=[err(hh,bracket(N,"H",M,"H")),err(dd,bracket(N,"D",M,"D")),err(dh,bracket(N,"D",M,"H"))];A(Math.max(...numerical)<1e-7,"brackets");
rows.push({n,spacing:h,HH_defect:err(hh,hh0),DD_defect:err(dd,dd0),DH_defect:err(dh,dh0),HH_normal_component:Math.max(...hh.map((x,i)=>Math.abs(eta(x,normal[i])))),DD_normal_component:Math.max(...dd.map((x,i)=>Math.abs(eta(x,normal[i])))),numerical})}
let locality=[8,16,32,64,128,256].map(n=>({n,lower_bound:1/(4*Math.sin(Math.PI/n)*Math.sqrt((7-Math.sqrt(33))/2))}));
return {status:"PASS",embedding_brackets:rows,locality}
}
console.log(JSON.stringify(run(),null,2));
