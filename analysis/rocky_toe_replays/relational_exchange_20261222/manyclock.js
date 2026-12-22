// Node.js: node manyclock.js
const cell=()=> {
const mod=x=>(x%3+3)%3, assert=(x,m)=>{if(!x)throw Error(m)};
const links=[[0,2],[2,1],[0,3],[3,1],[0,4],[4,1]];
const dv=(e,i)=>mod(links.reduce((s,[a,b],j)=>s+(+(a===i)-+(b===i))*e[j],0));
let B=[],mp=new Map, count=0; for(let u=0;u<729;u++){let e=links.map((_,j)=>Math.floor(u/3**j)%3);for(let x=0;x<5;x++)if(e.length&&Array.from({length:5},(_,i)=>dv(e,i)===mod(+(i===x)-+(i===0))).every(Boolean)){count++;for(let g=0;g<2;g++){mp.set([x,g,...e].join(),B.length);B.push([x,g,e])}}}
const n=B.length,zero=()=>Array.from({length:n},()=>Array(n).fill(0)), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),column=(a,i)=>a.map(r=>r[i]), mv=(A,x)=>A.map(r=>dot(r,x)); const cycles=[[1,1,2,2,0,0],[1,1,0,0,2,2]];
let G=zero(),W=zero(),P=zero(),checks=0;
const idx=(x,g,e)=>{let z=mp.get([x,g,...e].join());assert(z!==undefined,"Gauss");return z};
for(let i=0;i<n;i++){let [x,g,e]=B[i];G[i][i]=2*g-1; for(let k=0;k<2;k++) for(let d of [-1,1]) {let j=idx(x,g,e.map((v,l)=>mod(v+d*cycles[k][l]))); W[j][i]+=(1-2*k)/2;P[j][i]+=1/2;checks++}}
function diag(A){let Q=zero();for(let i=0;i<n;i++)Q[i][i]=1; for(let it=0;it<70;it++){let mx=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let d=A[p][q];mx=Math.max(mx,Math.abs(d));if(Math.abs(d)<1e-14)continue;let z=(A[q][q]-A[p][p])/(2*d),t=(z>=0?1:-1)/(Math.abs(z)+Math.hypot(1,z)),c=1/Math.hypot(1,t),s=t*c;A[p][p]-=t*d;A[q][q]+=t*d;A[p][q]=A[q][p]=0;for(let k=0;k<n;k++){if(k!==p&&k!==q){let a=A[k][p],b=A[k][q];A[k][p]=A[p][k]=c*a-s*b;A[k][q]=A[q][k]=s*a+c*b}let a=Q[k][p],b=Q[k][q];Q[k][p]=c*a-s*b;Q[k][q]=s*a+c*b}}if(mx<1e-13)break}return Array.from({length:n},(_,i)=>[A[i][i],column(Q,i)]).sort((a,b)=>a[0]-b[0])}
function solve(U,lam,gated){let H=zero();for(let i=0;i<n;i++){let [x,g,e]=B[i];H[i][i]=U/2*e.filter(Boolean).length; H[idx(x,1-g,e)][i]=-lam;for(let l=0;l<6;l++){let [a,b]=links[l];if(x!==a&&x!==b)continue;let ep=e.slice();ep[l]=mod(ep[l]+(x===a?-1:1));let band=l>>1;H[idx(x===a?b:a,g,ep)][i]=-((gated&&band===g+1)?1.5:0.7);checks++}for(let j=0;j<n;j++)H[j][i]-=.17*P[j][i]}
for(let i=0;i<n;i++)for(let j=0;j<n;j++)assert(H[i][j]===H[j][i],"hermitian");
const o=diag(H.map(r=>r.slice())),[e0,v]=o[0],gv=mv(G,v),wv=mv(W,v), rem=mv(H,v).map((x,i)=>x-e0*v[i]);if(!globalThis.zz && gated&&U===.6&&lam===.28)globalThis.zz={o,G,W,H,B,dot,mv};let rows=o.slice(1).map(([e,w])=>{let a=dot(w,gv),b=dot(w,wv);return [e-e0,a*a,b*b,a*b]});let gw=dot(gv,wv)-dot(v,gv)*dot(v,wv);assert(Math.abs(rows.reduce((s,r)=>s+r[3],0)-gw)<1e-10,"sum");
return {U,lam,gated,groundResidual:Math.sqrt(dot(rem,rem)),cross:gw,top:rows.sort((a,b)=>Math.abs(b[3])-Math.abs(a[3])).slice(0,2),WilsonTotal:dot(wv,wv)-dot(v,wv)**2}}
const out=[solve(.6,.28,false),solve(.6,.28,true),solve(.6,.65,true),solve(1.3,.28,true)];assert(Math.abs(out[0].cross)<1e-12&&Math.abs(out[1].cross)>.01,"reciprocity");
return {count,n,checks,out};
};
const bridge=()=>{
const {o,B,dot}=globalThis.zz, mod=x=>(x%3+3)%3, egs=o[0][0], ee=o[1][0], vg=o[0][1],ve=o[1][1];
const ln=[[0,2],[2,1],[0,3],[3,1],[0,4],[4,1]], cy=[[1,1,2,2,0,0],[1,1,0,0,2,2]];
const par=n=>n.toString(2).replace(/0/g,"").length, sgn=(n,a,b)=>1;
function sector(k,port,ext){
 let A=[],map=new Map;for(let u=0;u<729;u++){let E=ln.map((_,j)=>Math.floor(u/3**j)%3);for(let m=0;m<32;m++)if(par(m)===k&&Array.from({length:5},(_,i)=>mod(ln.reduce((s,[a,b],j)=>s+(+(a===i)-+(b===i))*E[j],0)+ext*+(i===port))===mod(((m>>i)&1)-+(i===0))).every(Boolean))for(let g=0;g<2;g++){map.set([m,g,...E].join(),A.length);A.push([m,g,E])}}
 const ix=(m,g,E)=>{let j=map.get([m,g,...E].join());if(j===undefined)throw Error("Gauss");return j};
 const rows=A.map(([m,g,E],i)=>{let r=[[i,.3*E.filter(Boolean).length],[ix(m,1-g,E),-.28]];for(let l=0;l<6;l++){let[a,b]=ln[l],ma=(m>>a)&1,mb=(m>>b)&1;if(ma===mb)continue;let ep=E.slice();ep[l]=mod(ep[l]+(ma?-1:1));r.push([ix(m^(1<<a)^(1<<b),g,ep),-((l>>1)===g+1?1.5:.7)*sgn(m,a,b)])}for(let k=0;k<2;k++)for(let d of [-1,1])r.push([ix(m,g,E.map((e,l)=>mod(e+d*cy[k][l]))),-.085]);return r});return {rows,ix};
}
function data(port,portR=port){
let Hs=[-1,1].map(d=>[sector(d===-1?0:2,port,d),sector(d===-1?2:0,portR,-d)]), pairs=0;
let channels=Hs.map(([L,R],k)=>{let n=L.rows.length,m=R.rows.length,src=[];
for(let i=0;i<90;i++)for(let j=0;j<90;j++){let [a,g,E]=B[i],[b,h,F]=B[j];if(a!==port&&b!==portR||a===port&&b===portR||(k===0)!==(a===port))continue;let l=(1<<a)^(1<<port),r=(1<<b)^(1<<portR),z=L.ix(l,g,E)*m+R.ix(r,h,F),sign=sgn((1<<a)|(1<<(b+5)),port,portR+5);src.push([z,i,j,sign]);pairs++}
let q=src.map(x=>x[0]);if(new Set(q).size!==q.length)throw Error("inverse");let v1=new Float64Array(n*m),v2=new Float64Array(n*m);for(let [z,i,j,s] of src){v1[z]=s*ve[i]*vg[j];v2[z]=s*vg[i]*ve[j]}
return {L,R,n,m,v1,v2};
});
let a=ve.reduce((t,v,i)=>t+v*vg[i]*(B[i][0]===port),0),aR=ve.reduce((t,v,i)=>t+v*vg[i]*(B[i][0]===portR),0),leading=2*a*aR;
let vals=[20,80,320].map(D=>{let coeff=0,res=0;for(let {L,R,n,m,v1,v2} of channels){const mv=x=>{let y=new Float64Array(x.length);for(let i=0;i<n;i++)for(let j=0;j<m;j++){let p=i*m+j,s=(D-egs-ee)*x[p];for(let [k,w] of L.rows[i])s+=w*x[k*m+j];for(let [k,w] of R.rows[j])s+=w*x[i*m+k];y[p]=s}return y};let x=new Float64Array(v1.length),r=Float64Array.from(v2),p=Float64Array.from(r),rr=dot(r,r);for(let it=0;it<100&&rr>1e-27;it++){let z=mv(p),a=rr/dot(p,z);for(let i=0;i<x.length;i++){x[i]+=a*p[i];r[i]-=a*z[i]}let t=dot(r,r);for(let i=0;i<x.length;i++)p[i]=r[i]+t/rr*p[i];rr=t}res=Math.max(res,Math.sqrt(rr));coeff-=dot(v1,x)}return {D,coeff,scaled:D*coeff,res}});
if(Math.abs(vals[2].scaled-leading)>1e-3)throw Error("large D");
return {port,portR,pairs,leading,vals};
}
return [[3,3],[3,4],[4,3],[4,4]].map(x=>data(...x));
};
const sym=()=>{
const assert=(x,m)=>{if(!x)throw Error(m)}, Ax=(v,d)=>d===0?0:d===1?v[0]&1:(v[0]+v[1])&1;
const chi=(v,d)=>d===2?0:d===1?v[2]&1:(v[1]+v[2])&1;
let counts=[4,8,12].map(L=>{
let add=(v,d)=>v.map((a,i)=>(a+(i===d?1:0))%L), inv=v=>v.map(a=>(L-a)%L), n=0,checks=0,negate=0;
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)for(let d=0;d<3;d++)for(let r=0;r<2;r++){
 let v=[x,y,z],w=add(v,d),q=r^Ax(v,d);n++;
 for(let t=0;t<3;t++){let v1=add(v,t),w1=add(w,t),r1=r^chi(v,t),q1=q^chi(w,t);assert(w1.join()===add(v1,d).join()&&q1===(r1^Ax(v1,d)),"translation relabel");checks++}
 let u=inv(w),s=inv(v); assert(add(u,d).join()===s.join()&&(q^Ax(u,d))===r,"inversion relabel");negate++;
}
return {L,n,checks,negate};
});
const pop=p=>(p&1)+((p>>1)&1)+((p>>2)&1);
const sym=Array.from({length:4},(_,d)=>Array.from({length:8},(_,p)=>{let v=[p&1,(p>>1)&1,p>>2];return d<3?[p^(1<<d),1-2*(v[d]^chi(v,d))]:[p,1-2*(pop(p)&1)]}));
const apply=(a,b,p)=>[a[b[p][0]][0],b[p][1]*a[b[p][0]][1]];
for(let p=0;p<8;p++){for(let i=0;i<3;i++){let [q,s]=apply(sym[i],sym[i],p);assert(q===p&&s===-1,"square");for(let j=i+1;j<4;j++){let a=apply(sym[i],sym[j],p),b=apply(sym[j],sym[i],p);assert(a[0]===b[0]&&a[1]===-b[1],"anti");}}}
let adj=Array.from({length:64},()=>[]);for(let i=0;i<8;i++)for(let j=0;j<8;j++){let id=8*i+j;adj[id].push([8*j+i,1]);for(let a of sym){let [p,s]=a[i],[q,t]=a[j];adj[id].push([8*p+q,s*t]);}}
let vis=Array(64).fill(0),free=[],forced=[];for(let i=0;i<64;i++)if(!vis[i]){let q=[i];vis[i]=1;let ok=true;for(let j of q)for(let [k,t] of adj[j]){let x=vis[j]*t;if(!vis[k]){q.push(k);vis[k]=x;}else if(vis[k]!==x)ok=false;} (ok?free:forced).push(q.length);}
assert(free.length===1&&free[0]===8,"commutant");
return {counts,sym,realSymmetricCommutant:free.length,free,forced};
};
cell();
const r=bridge(), gap=globalThis.zz.o[1][0]-globalThis.zz.o[0][0], next=globalThis.zz.o[2][0]-globalThis.zz.o[0][0], g=globalThis.zz.o[0][1], e=globalThis.zz.o[1][1];
const residue=A=>globalThis.zz.dot(e,globalThis.zz.mv(A,g))**2;
if(.9*gap<.36||1.1*gap>.45||.9*Math.min(next,2*gap)<.45)throw Error('isolation budgets');
console.log(JSON.stringify({bridge:r,symmetry:sym(),gap,next,velocityOvert2:4*r[0].vals[1].coeff,floors:{geometry:residue(globalThis.zz.G)/4,wilson:residue(globalThis.zz.W)/4}},null,2));
