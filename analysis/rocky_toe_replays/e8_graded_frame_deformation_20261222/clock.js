// Node.js: node clock.js
const replayCell=()=> {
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
const bridges=()=>{
const {o,B,dot}=globalThis.zz, mod=x=>(x%3+3)%3, egs=o[0][0], ee=o[1][0], vg=o[0][1],ve=o[1][1];
const ln=[[0,2],[2,1],[0,3],[3,1],[0,4],[4,1]], cy=[[1,1,2,2,0,0],[1,1,0,0,2,2]];
const par=n=>n.toString(2).replace(/0/g,"").length, sgn=(n,a,b)=>1-2*(par(n&(((1<<Math.max(a,b))-1)^((1<<(Math.min(a,b)+1))-1)))%2);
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
const bloch=(J)=>{
function sample(L){const n=L**3, id=(x,y,z)=>((x+L)%L)+L*((y+L)%L)+L*L*((z+L)%L), coord=i=>[i%L,Math.floor(i/L)%L,Math.floor(i/L/L)], parity=i=>coord(i)[0]%2, adj=i=>{let [x,y,z]=coord(i),s=1-2*(x%2);return [[id(x-1,y,z),1],[id(x+1,y,z),1],[id(x,y-1,z),s],[id(x,y+1,z),s],[id(x,y,z-1),1],[id(x,y,z+1),1]]};
let rows=Array.from({length:n},(_,i)=>adj(i)),neg=0,check=0,mx=0;
for(let i=0;i<n;i++){let [x,y,z]=coord(i),ls=[[id(x+1,y,z),id(x+1,y+1,z),id(x,y+1,z)],[id(x+1,y,z),id(x+1,y,z+1),id(x,y,z+1)],[id(x,y+1,z),id(x,y+1,z+1),id(x,y,z+1)]];for(let [a,b,c] of ls){let p=[[i,a],[a,b],[b,c],[c,i]].reduce((s,[u,v])=>s*rows[u].find(([k])=>k===v)[1],1);neg+=+(p<0)}}
for(let qx=0;qx<L/2;qx++)for(let qy=0;qy<L;qy++)for(let qz=0;qz<L;qz++){
let [kx,ky,kz]=[qx,qy,qz].map(q=>2*Math.PI*q/L), ca=[Math.cos(kx),Math.cos(ky),Math.cos(kz)], H=[[2*(ca[1]+ca[2]),2*ca[0]],[2*ca[0],2*(-ca[1]+ca[2])]];
for(let j=0;j<2;j++)for(let w of [Math.cos,Math.sin]){let v=Array.from({length:n},(_,i)=>{let [x,y,z]=coord(i);return parity(i)===j?w(kx*x+ky*y+kz*z):0});for(let i=0;i<n;i++){let [x,y,z]=coord(i),res=rows[i].reduce((s,[k,a])=>s+a*v[k],0)-H[parity(i)][j]*w(kx*x+ky*y+kz*z);mx=Math.max(mx,Math.abs(res));check++}}
}
if(neg!==n||mx>1e-11)throw Error("flux or Bloch");
return {L,n,negativePlaquettes:neg,checks:check,residual:mx};
}
return {samples:[4,8,12].map(sample),J,transverseVelocity:2*J,groupSpeedUpper:2*Math.sqrt(2)*J,energyBandwidth:4*(1+Math.sqrt(2))*J};
};
replayCell();
const r=bridges();
for(const z of r) for(let i=0;i<3;i++) if(Math.abs(z.vals[i].coeff*(z.port===z.portR?1:-1)-r[0].vals[i].coeff)>2e-16)throw Error('mixed-port relation');
console.log(JSON.stringify({bridges:r,bloch:bloch(.04*r[0].vals[0].coeff)},null,2));
