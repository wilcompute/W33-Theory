// Standalone Node replay: TT channel theorem, projective witnesses, 3D refoliation kinematics.
const assert=(b,m)=>{if(!b)throw Error(m)}, EPS=1e-15, sq=Math.sqrt;
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), norm=a=>sq(dot(a,a)), add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]), scale=(a,c)=>a.map(x=>x*c), unit=a=>scale(a,1/norm(a)), cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], maxabs=a=>Math.max(...a.map(Math.abs));
const matvec=(a,v)=>a.map(r=>dot(r,v)), trans=a=>a[0].map((_,i)=>a.map(r=>r[i])), matmul=(a,b)=>a.map(r=>trans(b).map(c=>dot(r,c))), sumv=(a)=>a.reduce(add);
const det=a=>dot(a[0],cross(a[1],a[2]));
const inv=a=>trans([cross(a[1],a[2]),cross(a[2],a[0]),cross(a[0],a[1])]).map(r=>scale(r,1/det(a)));
const outer=(a,b)=>a.map(x=>b.map(y=>x*y));
const flatten=a=>a.flat(), unflatten=a=>[a.slice(0,3),a.slice(3,6),a.slice(6,9)];
const S=[
 [1/sq(2),0,0,0,-1/sq(2),0,0,0,0],
 [1/sq(6),0,0,0,1/sq(6),0,0,0,-2/sq(6)],
 [0,1/sq(2),0,1/sq(2),0,0,0,0,0],
 [0,0,1/sq(2),0,0,0,1/sq(2),0,0],
 [0,0,0,0,0,1/sq(2),0,1/sq(2),0]];
const from5=a=>sumv(S.map((s,i)=>scale(s,a[i])));
function tt(k){k=unit(k);let e=unit(cross(k,Math.abs(k[0])<.9?[1,0,0]:[0,1,0])), f=cross(k,e);return [scale(sub(flatten(outer(e,e)),flatten(outer(f,f))),1/sq(2)),scale(add(flatten(outer(e,f)),flatten(outer(f,e))),1/sq(2))]}
function ttmin(W,k){const t=tt(k),a=t[0],b=t[1];const x=W.reduce((s,w)=>s+dot(a,w)**2,0),y=W.reduce((s,w)=>s+dot(b,w)**2,0),z=W.reduce((s,w)=>s+dot(a,w)*dot(b,w),0);return (x+y-sq((x-y)**2+4*z*z))/2}
let seed=0x9d3f28a2;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296}
function frame(){let v=[];while(v.length<5){let w=Array.from({length:5},()=>2*rng()-1);for(const q of v)w=sub(w,scale(q,dot(q,w)));if(norm(w)>1e-8)v.push(unit(w))}return v.map(from5)}
function wdet(a){return det(unflatten(a))}
function witness(a,b){let l=0,r=Math.PI,s=wdet(a);if(Math.abs(s)<1e-14)return a;
for(let it=0;it<70;it++){let t=(l+r)/2, w=add(scale(a,Math.cos(t)),scale(b,Math.sin(t)));if(wdet(w)*s>0)l=t;else r=t;}let t=(l+r)/2;return add(scale(a,Math.cos(t)),scale(b,Math.sin(t)))}
function nullaxis(a){let m=unflatten(a),c=[cross(m[0],m[1]),cross(m[0],m[2]),cross(m[1],m[2])];return unit(c.sort((x,y)=>norm(y)-norm(x))[0])}
const rankTests=[];
for(let r=1;r<=3;r++){let maxdet=0,maxnull=0,maxmiss=0,maxmin=0;for(let j=0;j<100;j++){let f=frame(),W=f.slice(0,r),a=witness(f[r],f[r+1]),k=nullaxis(a);
 maxdet=Math.max(maxdet,Math.abs(wdet(a)));maxnull=Math.max(maxnull,norm(matvec(unflatten(a),k)));maxmiss=Math.max(maxmiss,...W.map(w=>Math.abs(dot(w,a))));maxmin=Math.max(maxmin,Math.abs(ttmin(W,k)));}
 assert(Math.max(maxdet,maxnull,maxmiss,maxmin)<1e-10,'rank witness');rankTests.push({r,trials:100,maxdet,maxnull,maxmiss,maxmin});}
function symEig(a){a=a.map(x=>x.slice());let v=[[1,0,0],[0,1,0],[0,0,1]];
for(let it=0;it<100;it++){let p=0,q=1;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(Math.abs(a[i][j])>Math.abs(a[p][q]))[p,q]=[i,j];if(Math.abs(a[p][q])<1e-15)break;
 const t=.5*Math.atan2(2*a[p][q],a[q][q]-a[p][p]),c=Math.cos(t),s=Math.sin(t),ap=a[p][p],aq=a[q][q],d=a[p][q];
 for(let i=0;i<3;i++)if(i!==p&&i!==q){let x=a[i][p],y=a[i][q];a[i][p]=a[p][i]=c*x-s*y;a[i][q]=a[q][i]=s*x+c*y}
 a[p][p]=c*c*ap+s*s*aq-2*c*s*d;a[q][q]=s*s*ap+c*c*aq+2*c*s*d;a[p][q]=a[q][p]=0;
 for(let i=0;i<3;i++){let x=v[i][p],y=v[i][q];v[i][p]=c*x-s*y;v[i][q]=s*x+c*y}}
 return a.map((r,i)=>({value:r[i],vec:v.map(row=>row[i])})).sort((x,y)=>x.value-y.value)}
const rank4={trials:100,worstAxisResidual:0,randomDirectionBelowBound:0,optimalBound:0,optimalDirectionMinimum:1};
for(let j=0;j<100;j++){let f=frame(),W=f.slice(0,4),a=f[4],e=symEig(unflatten(a)),bound=1-(e[2].value-e[0].value)**2/2;
 rank4.worstAxisResidual=Math.max(rank4.worstAxisResidual,Math.abs(ttmin(W,e[1].vec)-bound));for(let k=0;k<100;k++){let dir=unit(Array.from({length:3},()=>2*rng()-1));rank4.randomDirectionBelowBound=Math.max(rank4.randomDirectionBelowBound,bound-ttmin(W,dir))}}
const optW=S.filter((_,i)=>i!==1);rank4.optimalBound=ttmin(optW,[1,0,0]);
for(let j=0;j<10000;j++){const k=unit(Array.from({length:3},()=>2*rng()-1));rank4.optimalDirectionMinimum=Math.min(rank4.optimalDirectionMinimum,ttmin(optW,k))}
assert(rank4.worstAxisResidual<1e-12&&rank4.randomDirectionBelowBound<1e-12&&Math.abs(rank4.optimalBound-.25)<1e-12,'rank4');
function probe_q(x){let f=optW.map(a=>.5*dot(x,matvec(unflatten(a),x))),v=[...x,...f];return [sq(1-dot(v,v)),...v]}
function frameQ(x){const q=probe_q(x), f=q.slice(4),E=[0,1,2].map(i=>{let y=optW.map(a=>matvec(unflatten(a),x)[i]);return [-(x[i]+dot(y,f))/q[0],...Array.from({length:3},(_,j)=>+(i===j)),...y]});return {q,E,g:E.map(a=>E.map(b=>dot(a,b)))}}
function displaced(x,t,coeff){let {q,E,g}=frameQ(x),e=[0,0,0,0,...coeff],normal=sub(sub(e,scale(q,dot(q,e))),sumv(E.map((v,j)=>scale(v,matvec(inv(g),E.map(v=>dot(v,e)))[j]))));return unit(add(q,scale(normal,t)))}
function metric(x,t,c,h){let E=[0,1,2].map(i=>{let a=x.slice(),b=x.slice();a[i]+=h;b[i]-=h;return scale(sub(displaced(a,t,c),displaced(b,t,c)),1/(2*h))});return flatten(E.map(a=>E.map(b=>dot(a,b))))}
let recordMetric={tests:100,worst:0};for(let i=0;i<100;i++){let co=Array.from({length:4},()=>2*rng()-1),expected=scale(sumv(optW.map((w,i)=>scale(w,co[i]))),-2),a=metric([0,0,0],1e-5,co,1e-5),b=metric([0,0,0],-1e-5,co,1e-5),delta=scale(sub(a,b),1/(2e-5));recordMetric.worst=Math.max(recordMetric.worst,maxabs(sub(delta,expected)))}
assert(recordMetric.worst<1e-8,'record metric derivative');

function runMesh(n,eps){
 const h=2*Math.PI/n,L=n**3,ids=Array.from({length:L},(_,i)=>i);
 const ijk=i=>[Math.floor(i/n**2),Math.floor(i/n)%n,i%n],idx=x=>((x[0]+n)%n*n+(x[1]+n)%n)*n+(x[2]+n)%n;
 const nei=ids.map(i=>[0,1,2].map(a=>{let x=ijk(i),y=x.slice();x[a]++;y[a]--;return [idx(x),idx(y)]}));
 const mdot=(a,b)=>eps*a[0]*b[0]+a.slice(1).reduce((s,x,i)=>s+x*b[i+1],0);
 const der=(F,i,a)=>scale(sub(F[nei[i][a][0]],F[nei[i][a][1]]),1/(2*h));
 const derS=(F,i,a)=>(F[nei[i][a][0]]-F[nei[i][a][1]])/(2*h);
 let coords=ids.map(i=>ijk(i).map(x=>x*h));
 let X=coords.map(([a,b,c])=>[.16*Math.sin(a)*Math.cos(b)+.13*Math.sin(b+c),.08*Math.sin(b)*Math.sin(c),.07*Math.sin(a+c),.05*Math.cos(a-b)]);
 let N=coords.map(([a,b,c])=>1+.3*Math.sin(a+2*b)+.14*Math.cos(c)), M=coords.map(([a,b,c])=>.8+.25*Math.cos(2*a-c)+.1*Math.sin(b));
 let V=coords.map(([a,b,c])=>[.2*Math.sin(a)+.3*Math.cos(b),.1*Math.sin(c),.15*Math.cos(a+c)]), W=coords.map(([a,b,c])=>[.13*Math.cos(b+c),.25*Math.sin(a-c),.31*Math.cos(c)]);
 const geom=Y=>ids.map(i=>{let E=[0,1,2].map(a=>add(der(Y,i,a),[0,+(a===0),+(a===1),+(a===2)])),g=E.map(a=>E.map(b=>mdot(a,b))),Ssp=trans(E.map(a=>a.slice(1))),t=E.map(a=>a[0]),u=matvec(inv(trans(Ssp)),t),nn=scale([1,...scale(u,-eps)],1/sq(1+eps*dot(u,u)));
 assert(Math.abs(mdot(nn,nn)-eps)<1e-12&&maxabs(E.map(a=>mdot(a,nn)))<1e-12,'normal');return {E,g,gi:inv(g),nn}});
 let G=geom(X),FN=G.map((g,i)=>scale(g.nn,N[i])),FM=G.map((g,i)=>scale(g.nn,M[i])),FV=G.map((g,i)=>sumv(g.E.map((e,a)=>scale(e,V[i][a])))),FW=G.map((g,i)=>sumv(g.E.map((e,a)=>scale(e,W[i][a]))));
 const tang=(g,c)=>sumv(g.E.map((e,a)=>scale(e,c[a])));
 const dn=(F,i)=>scale(tang(G[i],matvec(G[i].gi,[0,1,2].map(a=>mdot(G[i].nn,der(F,i,a))))),-1);
 const dT=(F,v,i)=>sumv([0,1,2].map(a=>scale(der(F,i,a),v[i][a])));
 let maxHH=0,maxnormal=0,maxmixed=0,maxDD=0,maxHC=0,maxMC=0,maxDC=0,maxMetric=0,maxE=0,maxShift=0;
 for(const i of ids){let g=G[i],B=sub(scale(dn(FN,i),M[i]),scale(dn(FM,i),N[i]));
 let beta=[0,1,2].map(a=>{let [p,m]=nei[i][a];return ((N[i]*M[p]-M[i]*N[p])*mdot(g.nn,G[p].nn)-(N[i]*M[m]-M[i]*N[m])*mdot(g.nn,G[m].nn))/(2*h)});
 let exact=tang(g,matvec(g.gi,beta)),continuum=tang(g,matvec(g.gi,[0,1,2].map(a=>eps*(N[i]*derS(M,i,a)-M[i]*derS(N,i,a)))));
 maxHH=Math.max(maxHH,maxabs(sub(B,exact)));maxnormal=Math.max(maxnormal,Math.abs(mdot(g.nn,B)));maxHC=Math.max(maxHC,maxabs(sub(B,continuum)));
 let nv=sub(dT(FN,V,i),scale(dn(FV,i),N[i])),nvc=scale(g.nn,dot(V[i],[0,1,2].map(a=>derS(N,i,a))));
 let vwt=sub(dT(FV,W,i),dT(FW,V,i)),vw=tang(g,sub(sumv([0,1,2].map(a=>scale(der(V,i,a),W[i][a]))),sumv([0,1,2].map(a=>scale(der(W,i,a),V[i][a])))));
 maxmixed=Math.max(maxmixed,...g.E.map(e=>Math.abs(mdot(e,nv))));maxDD=Math.max(maxDD,Math.abs(mdot(g.nn,vwt)));maxMC=Math.max(maxMC,maxabs(sub(nv,nvc)));maxDC=Math.max(maxDC,maxabs(sub(vwt,vw)));
 // Operational inverse metric readout from delta-lapse loops: for each neighbor direction b,
 // exact coefficient is g^-1[:,b]*n_i dot n_j /(2h); retrieve from observable tangent projection.
 for(let b=0;b<3;b++){let j=nei[i][b][0],C=mdot(g.nn,G[j].nn),pulse=tang(g,scale(g.gi.map(row=>row[b]),C/(2*h)));
 let bcoord=matvec(g.gi,g.E.map(e=>mdot(e,pulse)));maxMetric=Math.max(maxMetric,maxabs(sub(scale(bcoord,2*h/C),g.gi.map(row=>row[b]))))}
 }
 // Numerical independently recompute normals and finite variations, at all sites.
 const delta=1e-5,up=geom(X.map((x,i)=>add(x,scale(FN[i],delta)))),dnx=geom(X.map((x,i)=>add(x,scale(FN[i],-delta)))),umm=geom(X.map((x,i)=>add(x,scale(FM[i],delta)))),dmm=geom(X.map((x,i)=>add(x,scale(FM[i],-delta))));
 for(const i of ids){let finite=sub(scale(sub(up[i].nn,dnx[i].nn),M[i]/(2*delta)),scale(sub(umm[i].nn,dmm[i].nn),N[i]/(2*delta))),analytic=sub(scale(dn(FN,i),M[i]),scale(dn(FM,i),N[i]));maxE=Math.max(maxE,maxabs(sub(finite,analytic)))}
 assert(Math.max(maxHH,maxnormal,maxMetric)<1e-10&&maxE<1e-8,'exact finite normal bracket');
 return {n,eps,sites:L,h,maxHH,maxnormal,maxmixed,maxDD,maxHC,maxMC,maxDC,maxMetric,maxE};
}
let meshes=[];for(let n of [8,16,24,32])for(let eps of [-1,1])meshes.push(runMesh(n,eps));
const result={rankTests,rank4,recordMetric,meshes};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
