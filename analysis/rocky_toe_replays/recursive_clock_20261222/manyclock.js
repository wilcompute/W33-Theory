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
const probe=()=>{
const {o,W,H,B,dot,mv}=globalThis.zz,n=B.length,[e0,g]=o[0], [e1,e]=o[1],d=B.map(([x])=>+(x===3)-+(x===4)), Dg=g.map((x,i)=>x*d[i]), Wg=mv(W,g), D1=dot(e,Dg), W1=dot(e,Wg),den=e1-e0;
const varD=dot(Dg,Dg)-dot(g,Dg)**2,m1=o.slice(1).reduce((s,[z,v])=>s+(z-e0)*dot(v,Dg)**2,0), operM1=-.5*sum((i,j)=>g[i]*H[i][j]*g[j]*(d[i]-d[j])**2);
function sum(f){let s=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++)s+=f(i,j);return s;}
const current=H.map((r,i)=>r.reduce((s,h,j)=>s+h*(d[j]-d[i])*g[j],0));const m2=dot(current,current),resid=Math.max(Math.abs(m1-operM1),...o.map(([z,v])=>Math.abs(dot(v,current)-(z-e0)*dot(v,Dg))));
const qa=[.5,.25,.1,.05,.02,.01].map(q=>{let a=g.map((x,i)=>x*(B[i][0]===3||B[i][0]===4?Math.cos(q/2):1)),b=Dg.map(x=>x*Math.sin(q/2)),re=dot(e,a),im=dot(e,b);return {q,w:re*re+im*im,rescaled:(re*re+im*im)/q**2,formError:Math.abs(re)+Math.abs(im-Math.sin(q/2)*D1)}});
if(resid>1e-12||Math.abs(D1**2-.10325196085741578)>1e-12||Math.abs(D1*W1)<.05)throw Error("dipole");
return {den,D1,W1,weight:D1**2,cross:D1*W1,varD,fraction:D1**2/varD,m1,operM1,m2,poleCurrent:den**2*D1**2,staticPoleCross:2*D1*W1/den,resid,qa};
};
cell();
console.log(JSON.stringify(probe(),null,2));
