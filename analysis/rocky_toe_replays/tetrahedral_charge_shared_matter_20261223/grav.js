function run(){
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),add=(a,b,c=1)=>a.map((x,i)=>x+c*b[i]),scale=(a,s)=>a.map(x=>x*s),assert=(x,m)=>{if(!x)throw Error(m||'assert')}, eta=(a,b)=>-a[0]*b[0]+a[1]*b[1],L=2*Math.PI;
const T=x=>.25*Math.sin(x)+.07*Math.cos(2*x),Td=x=>.25*Math.cos(x)-.14*Math.sin(2*x),Tdd=x=>-.25*Math.sin(x)-.28*Math.cos(2*x),S=x=>.6*Math.cos(2*x)+.2*Math.sin(x),W=x=>.3*Math.sin(3*x)-.1*Math.cos(x);
const boost=(x,r)=>[Math.cosh(r)*x[0]+Math.sinh(r)*x[1],Math.sinh(r)*x[0]+Math.cosh(r)*x[1]];
let frame=[];
for(let n of [16,32,64,128,256,512]){
let a=L/n,x=Array.from({length:n},(_,i)=>i*a),j=i=>(i+1)%n,e=x.map(t=>[(T(t+a)-T(t))/a,1]),l=e.map(v=>Math.sqrt(eta(v,v))),th=e.map(v=>Math.atanh(v[0]/v[1])),ni=e.map((v,i)=>[v[1]/l[i],v[0]/l[i]]),v=e.map((v,i)=>scale(v,S(x[i])));
let raw=0,aligned=0,compat=0,compatNormal=0,physicalTheta=0,alignTheta=0,convLimit=0,rawFormula=0,hol=0,parallelError=0;
for(let i=0;i<n;i++){let k=j(i),r=th[i]-th[k],b=boost(e[k],r),f=(S(x[i])*W(x[k])-W(x[i])*S(x[k]))/a;
let plain=eta(ni[i],scale(e[k],f)),cov=eta(ni[i],scale(b,f));raw=Math.max(raw,Math.abs(plain));aligned=Math.max(aligned,Math.abs(cov));
rawFormula=Math.max(rawFormula,Math.abs(plain+f*l[k]*Math.sinh(th[k]-th[i])));
let d=scale(add(v[k],v[i],-1),1/a),da=scale(add(boost(v[k],r),v[i],-1),1/a),m=add(da,d,-1);
compat=Math.max(compat,norm(m));compatNormal=Math.max(compatNormal,Math.abs(eta(ni[i],m)));
let dt=-eta(ni[i],d)/l[i],dta=-eta(ni[i],da)/l[i],lim=S(x[i])*Tdd(x[i])/(1-Td(x[i])**2);
physicalTheta=Math.max(physicalTheta,Math.abs(dt));alignTheta=Math.max(alignTheta,Math.abs(dta));convLimit=Math.max(convLimit,Math.abs(dt-lim));hol+=r;parallelError=Math.max(parallelError,norm(add(b,scale(e[i],l[k]/l[i]),-1)));
}
assert(aligned<1e-10&&alignTheta<1e-10&&Math.abs(hol)<1e-10&&rawFormula<1e-10);
frame.push({n,rawDDNormal:raw,alignedDDNormal:aligned,compatibility:compat,compatNormal,physicalTheta,alignTheta,convLimit,rawFormula,hol,parallelError});
}
// Exact finite material-coordinate diffeomorphism flows, with two noncommuting matter bonds represented by an effective Pauli pair.
const qmul=(a,b)=>{let [s,...x]=a,[t,...y]=b;return [s*t-dot(x,y),s*y[0]+t*x[0]+x[1]*y[2]-x[2]*y[1],s*y[1]+t*x[1]+x[2]*y[0]-x[0]*y[2],s*y[2]+t*x[2]+x[0]*y[1]-x[1]*y[0]]},qinv=a=>[a[0],...a.slice(1).map(x=>-x)],qerr=(a,b)=>norm(add(a,b,-1)),qI=[1,0,0,0],rx=t=>[Math.cos(t),Math.sin(t),0,0],rz=t=>[Math.cos(t),0,0,Math.sin(t)];
const U=s=>qmul(rx(s[0]),rz(s[1])), link=(a,b)=>qmul(U(b),qinv(U(a))), F=(s,e)=>s.map(x=>x+e),G=(s,e)=>s.map(x=>{let y=2*Math.atan2(Math.exp(e)*Math.sin(x/2),Math.cos(x/2));return y+2*Math.PI*Math.round((x-y)/(2*Math.PI));});
let finite=[];const s0=[.4,1.3];
for(let h of [.2,.1,.05,.025,.0125,.00625]){
let states=[s0];states.push(F(states.at(-1),h));states.push(G(states.at(-1),h));states.push(F(states.at(-1),-h));states.push(G(states.at(-1),-h));let q=qI;for(let i=1;i<states.length;i++)q=qmul(link(states[i-1],states[i]),q);let endpoint=link(s0,states.at(-1)),disp=scale(add(states.at(-1),s0,-1),1/h**2),reverse=qI;for(let i=states.length-1;i>0;i--)reverse=qmul(link(states[i],states[i-1]),reverse);let raw=qmul(rz(-h),qmul(rx(-h),qmul(rz(h),rx(h))));
finite.push({h,commutatorScaled:disp,expected:s0.map(Math.cos),flowResidual:norm(add(disp,s0.map(Math.cos),-1)),matterEndpointResidual:qerr(q,endpoint),closedPathResidual:qerr(qmul(reverse,q),qI),bareGateLoopDistance:qerr(raw,qI)});
}
let maxCurv=0,minBare=Infinity,maxProjection=0;
for(let i=0;i<1001;i++){let s=.4+i/1000,t=1.3+i/5000;let c=Math.cos(2*s),d=Math.sin(2*s),der=[0,-2*d,2*c],comm=[0,-2*d,2*c];maxCurv=Math.max(maxCurv,norm(add(der,comm,-1)));let f=Math.sin(t-s),b=2*Math.abs(f);minBare=Math.min(minBare,b);maxProjection=Math.max(maxProjection,b);}
assert(maxCurv===0&&finite.at(-1).flowResidual<.02);
const trunc=[];
for(let K of [2,4,8,16,32,64,128]){
let L0sq=0,L1sq=0,R2=0,S2=0,interior=0;
for(let k=-K;k<=K;k++){
let l0=-k,lp=k<K?-(k+.5):0,lm=k>-K?-(k-.5):0,comm=lm*lm-lp*lp,res=comm-2*l0;L0sq+=l0*l0;L1sq+=lp*lp;R2+=((-(k+1)+k+1)*lp)**2;S2+=res*res;if(Math.abs(k)<K)interior=Math.max(interior,Math.abs(res));
}
let lower=Math.sqrt(L1sq+2*L0sq),actual=Math.sqrt(R2+S2/2);assert(actual>=lower&&interior===0&&R2===0);trunc.push({K,dimension:2*K+1,relative:actual/lower,R2,S2,interior,boundaryResidual:(K+.5)**2});
}
return {mobiusTruncation:trunc,alignedTransport:frame,relational:{finite,flatCurvature:maxCurv,bareProjectedCurvatureAtInitial:2*Math.abs(Math.sin(1.3-.4)),minBare,maxProjection}};
}
if(typeof module!=='undefined'&&module.exports){module.exports=run;if(require.main===module)console.log(JSON.stringify(run(),null,2));}