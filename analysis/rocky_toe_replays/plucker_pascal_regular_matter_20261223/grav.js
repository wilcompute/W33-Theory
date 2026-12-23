function run(){
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), norm=a=>Math.sqrt(dot(a,a)), add=(a,b,c=1)=>a.map((x,i)=>x+c*b[i]), assert=(x,m)=>{if(!x)throw Error(m||'assert')};
const NQ=128,L=2*Math.PI,dx=L/NQ, grid=Array.from({length:NQ},(_,i)=>i*dx), kmax=12, K=2*kmax+1, lam=.1,g=.35,m0=1.2;
const basis=x=>[1/Math.sqrt(L),...Array.from({length:kmax},(_,j)=>[Math.cos((j+1)*x)/Math.sqrt(Math.PI),Math.sin((j+1)*x)/Math.sqrt(Math.PI)]).flat()], dbasis=x=>[0,...Array.from({length:kmax},(_,j)=>[-(j+1)*Math.sin((j+1)*x)/Math.sqrt(Math.PI),(j+1)*Math.cos((j+1)*x)/Math.sqrt(Math.PI)]).flat()];
const bs=grid.map(basis),ds=grid.map(dbasis), v=q=>lam*q**4/4,dv=q=>lam*q**3;
const N=(x)=>.7+.2*Math.cos(x)+.15*Math.sin(2*x),dN=x=>-.2*Math.sin(x)+.3*Math.cos(2*x),M=x=>.4-.3*Math.sin(x)+.1*Math.cos(3*x),dM=x=>-.3*Math.cos(x)-.3*Math.sin(3*x),S=x=>.6*Math.cos(2*x)+.2*Math.sin(x),dS=x=>-1.2*Math.sin(2*x)+.2*Math.cos(x),T=x=>.3*Math.sin(3*x)-.1*Math.cos(x),dT=x=>.9*Math.cos(3*x)+.1*Math.sin(x);
let x0=[.4,1.8,4.4],p0=[.5,-.2,.3],q0=Array(K).fill(0),r0=Array(K).fill(0);
q0[1]=.7;q0[2]=.2;q0[3]=.3;r0[1]=.1;r0[2]=-.3;r0[5]=.15;
const state=(q,r,x,p)=>[...q,...x,...r,...p],half=K+x0.length;
function split(y){return [y.slice(0,K),y.slice(half,half+K),y.slice(K,half),y.slice(half+K)]}
function measure(y,f,df,typ){
let [q,r,x,p]=split(y),Q=Array(K).fill(0),P=Array(K).fill(0),X=[],Y=[],e=0,met=0;
for(let i=0;i<NQ;i++){let t=grid[i],n=f(t),u=dot(q,bs[i]),ux=dot(q,ds[i]),w=dot(r,bs[i]);let h=typ==='H'?(w*w+ux*ux)/2+v(u):w*ux;
e+=dx*n*h; for(let j=0;j<K;j++){Q[j]+=dx*n*(typ==='H'?ux*ds[i][j]+dv(u)*bs[i][j]:w*ds[i][j]);P[j]+=dx*n*(typ==='H'?w:ux)*bs[i][j];}}
for(let i=0;i<x.length;i++){let t=x[i],b=basis(t),u=dot(q,b),ux=dot(q,dbasis(t)),m=m0+g*u,E=Math.sqrt(p[i]**2+m*m),n=f(t);
if(typ==='H'){e+=n*E;for(let j=0;j<K;j++)Q[j]+=n*m*g/E*b[j];X.push(df(t)*E+n*m*g/E*ux);Y.push(n*p[i]/E);}
else{e-=n*p[i];X.push(-df(t)*p[i]);Y.push(-n);}
}
return {e,grad:[...Q,...X,...P,...Y]};
}
function metric(y,f,dshift){let [q,r,x,p]=split(y),z=0;for(let i=0;i<NQ;i++){let t=grid[i],u=dot(q,bs[i]),ux=dot(q,ds[i]),w=dot(r,bs[i]);z+=dx*f(t)*dshift(t)*(-(w*w+ux*ux)/2+v(u));}for(let i=0;i<x.length;i++){let t=x[i],m=m0+g*dot(q,basis(t));z-=f(t)*dshift(t)*p[i]**2/Math.sqrt(p[i]**2+m*m)}return z;}
const pb=(a,b)=>dot(a.slice(0,half),b.slice(half))-dot(a.slice(half),b.slice(0,half));
function brackets(y){let h=measure(y,N,dN,'H'),j=measure(y,M,dM,'H'),s=measure(y,S,dS,'D'),t=measure(y,T,dT,'D');
let targetHH=measure(y,x=>N(x)*dM(x)-M(x)*dN(x),()=>0,'D').e,targetDD=measure(y,x=>S(x)*dT(x)-T(x)*dS(x),()=>0,'D').e,targetDH=-measure(y,x=>S(x)*dN(x),()=>0,'H').e;
let hh=pb(h.grad,j.grad),dd=pb(s.grad,t.grad),dh=pb(h.grad,s.grad)+metric(y,N,dS);
return {HH:hh-targetHH,DD:dd-targetDD,DH:dh-targetDH,withoutMetricDH:pb(h.grad,s.grad)-targetDH};}
let y=state(q0,r0,x0,p0),initialBr=brackets(y);assert(Math.max(Math.abs(initialBr.HH),Math.abs(initialBr.DD),Math.abs(initialBr.DH))<1e-10);
let qhi=q0.slice(),rhi=r0.slice();qhi[K-1]=.3;rhi[K-2]=.2;let highBr=brackets(state(qhi,rhi,x0,p0));
const u=x=>1,du=x=>0,F=y=>{let a=measure(y,u,du,'H').grad;return [...a.slice(half),...a.slice(0,half).map(x=>-x)]},momentum=y=>{let [q,r,x,p]=split(y);return {particle:p.reduce((s,x)=>s+x,0),field:-grid.reduce((s,t,i)=>s+dx*dot(r,bs[i])*dot(q,ds[i]),0)};};
let initialMom=momentum(y),startE=measure(y,u,du,'H').e,maxP=0,maxE=0,maxFix=0,dt=.005,steps=400;
for(let t=0;t<steps;t++){let yn=add(y,F(y),dt);for(let i=0;i<10;i++)yn=add(y,F(add(y,yn).map(x=>x/2)),dt);let res=norm(add(yn,add(y,F(add(y,yn).map(x=>x/2)),dt),-1));maxFix=Math.max(maxFix,res);y=yn;let m=momentum(y);maxP=Math.max(maxP,Math.abs(m.particle+m.field-initialMom.particle-initialMom.field));maxE=Math.max(maxE,Math.abs(measure(y,u,du,'H').e-startE));}
let finalMom=momentum(y);assert(maxP<1e-9&&Math.abs(finalMom.particle-initialMom.particle)>.01);
// Relational embeddings with explicit moving discrete frame.
const frameRows=[];
for(let n of [32,64,128,256,512])for(let scheme of ['fwd','center']){
const a=L/n,xx=Array.from({length:n},(_,i)=>i*a),embed=xx.map(x=>[.25*Math.sin(x)+.07*Math.cos(2*x),x]),eta=(v,w)=>-v[0]*w[0]+v[1]*w[1], diff=(v,i,isEmbed=false)=>{let j=(i+1)%n,k=scheme==='fwd'?i:(i+n-1)%n, d=scheme==='fwd'?a:2*a,w=add(v[j],v[k],-1);if(isEmbed){if(j===0)w[1]+=L;if(k===n-1&&scheme==='center'&&i===0)w[1]+=L;}return w.map(z=>z/d)};
const e=xx.map((_,i)=>diff(embed,i,true)),ell=e.map(x=>Math.sqrt(eta(x,x))),nv=e.map((x,i)=>[x[1]/ell[i],x[0]/ell[i]]);
const vec=(f,isH)=>xx.map((x,i)=>(isH?nv[i]:e[i]).map(v=>v*f(x)));
const vary=(V,i,isH)=>{let d=diff(V,i);if(!isH)return d;let l=ell[i],dell=eta(e[i],d)/l;return [d[1]/l,d[0]/l].map((z,j)=>z-nv[i][j]*dell/l)};
function comm(f,g,F,G){let V=vec(f,F),W=vec(g,G);return xx.map((x,i)=>add(vary(W,i,F).map(z=>z*f(x)),vary(V,i,G).map(z=>z*g(x)),-1));}
const Hh=comm(N,M,true,true),Dd=comm(S,T,false,false),Hd=comm(N,S,true,false);
let residual={hh:0,dd:0,dh:0,ddNormal:0,hdTangent:0,hhNormal:0};
for(let i=0;i<n;i++){let x=xx[i],l=ell[i], htar=e[i].map(z=>z*(N(x)*dM(x)-M(x)*dN(x))/(l*l)),dtar=e[i].map(z=>z*(S(x)*dT(x)-T(x)*dS(x))),mtar=nv[i].map(z=>-z*S(x)*dN(x));
residual.hh=Math.max(residual.hh,norm(add(Hh[i],htar,-1)));residual.dd=Math.max(residual.dd,norm(add(Dd[i],dtar,-1)));residual.dh=Math.max(residual.dh,norm(add(Hd[i],mtar,-1)));
residual.ddNormal=Math.max(residual.ddNormal,Math.abs(eta(Dd[i],nv[i])));residual.hdTangent=Math.max(residual.hdTangent,Math.abs(eta(Hd[i],e[i]))/l);residual.hhNormal=Math.max(residual.hhNormal,Math.abs(eta(Hh[i],nv[i])));}
assert(residual.hhNormal<1e-12);
frameRows.push({n,scheme,...residual});
}
let clockMax=0;const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
for(let i=0;i<1001;i++){let t=i/100,g=[0,Math.cos(2*t),Math.sin(2*t)],d=[0,-2*Math.sin(2*t),2*Math.cos(2*t)],res=add(d,cross([1,0,0],g),-2);clockMax=Math.max(clockMax,norm(res));}assert(clockMax<1e-12);
return {continuum:{initialBr, highBr,steps,dt,initialMom,finalMom,maxP,maxE,maxFix},relational:{frameRows,clockMax,bareCommutatorNorm:2}};
}
if(typeof module!=='undefined'&&module.exports){module.exports=run;if(require.main===module)console.log(JSON.stringify(run(),null,2));}