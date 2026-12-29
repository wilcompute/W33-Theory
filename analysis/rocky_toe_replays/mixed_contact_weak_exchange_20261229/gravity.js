const add=(...A)=>A[0].map((r,i)=>r.map((_,j)=>A.reduce((s,a)=>s+a[i][j],0)));
const mul=(s,A)=>A.map(r=>r.map(x=>s*x)),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),outer=(a,b)=>a.map(x=>b.map(y=>x*y)),mv=(A,d)=>A.map(r=>dot(r,d)),tr=A=>A.reduce((s,r,i)=>s+r[i],0), norm=A=>A.reduce((s,r)=>s+dot(r,r),0),I=[[1,0,0],[0,1,0],[0,0,1]];
let cs=0,weak=0,strong=0;
for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++)for(let e=-2;e<=2;e++)for(let f=-2;f<=2;f++){
 let k=[0,0,1];
 const K=h=>add(mul(c,h),mul(d,add(outer(k,mv(h,k)),outer(mv(h,k),k))),mul(e,add(mul(tr(h),outer(k,k)),mul(dot(k,mv(h,k)),I))),mul(f*tr(h),I));
 let unrestricted=[],restricted=[];
 for(let i=0;i<3;i++)for(let j=i;j<3;j++){let a=add(outer(I[i],I[j]),outer(I[j],I[i]));unrestricted.push(a)}
 restricted=unrestricted.filter(h=>tr(h)===h[2][2]); restricted.push([[1,0,0],[0,-1,0],[0,0,0]]);
 let w=restricted.every(h=>norm([mv(K(h),k)])===0),s=unrestricted.every(h=>norm([mv(K(h),k)])===0);
 if(w!==(d===-c&&f===c-2*e)||s!==(d===-c&&e===c&&f===-c))throw Error('classification');
 cs++;weak+=w;strong+=s
}
// Exact periodic integer source-motion replay. D=T-T^-1.
const l=7,V=l**3,ids=Array.from({length:V},(_,x)=>x);
const sh=(x,j,t)=>{let k=[x%l,Math.floor(x/l)%l,Math.floor(x/l**2)];k[j]=(k[j]+t+l)%l;return k[0]+l*k[1]+l*l*k[2]};
const D=(a,j)=>ids.map(x=>a[sh(x,j,-1)]-a[sh(x,j,1)]);
const arr=(...v)=>ids.map(x=>v.reduce((s,a)=>s+a[x],0));
const sc=(a,s)=>a.map(x=>x*s),lap=a=>arr(...[0,1,2].map(i=>D(D(a,i),i)));
const mat=()=>I.map(r=>r.map(()=>ids.map(()=>0)));
const trace=h=>arr(...[0,1,2].map(i=>h[i][i]));
const div=h=>[0,1,2].map(i=>arr(...[0,1,2].map(j=>D(h[i][j],j))));
const R=h=>arr(...div(h).map((a,i)=>D(a,i)),sc(lap(trace(h)),-1));
const B=h=>{let t=trace(h),d=div(h),r=R(h);return I.map((row,i)=>row.map((_,j)=>arr(lap(h[i][j]),sc(D(d[i],j),-1),sc(D(d[j],i),-1),D(D(t,i),j),sc(r,-0+ +(i===j)))))};
const A=h=>I.map((row,i)=>row.map((_,j)=>arr(sc(h[i][j],2),sc(trace(h),-(i===j)))));
const M=(a,b,s=1)=>a.map((r,i)=>r.map((v,j)=>arr(v,sc(b[i][j],s))));
const occ=x=>ids.map(y=>+(y===x));
let h=mat(),p=mat(),x=0,v=1,old=l-1;
h[0][0]=occ(x);h[1][1]=sc(occ(x),-1);h[2][2]=sc(occ(x),-1);p[0][0]=arr(occ(x),sc(occ(old),-1));
const baseline=JSON.stringify([h,p]);
let history=[];
const dirs=[1,1,-1,1,-1,-1];
for(const w of dirs){
 let target=(x+w+l)%l,pdiff=mat();
 pdiff[0][0]=arr(occ(target),sc(occ(x),-2),occ(old));
 history.push(pdiff);
 p=M(M(p,B(h)),pdiff);h=M(h,A(p));
 let expected=sc(D(D(occ(target),0),0),2),j=D(arr(occ(target),sc(occ(x),-1)),0);
 if(!R(h).every((a,i)=>a===expected[i]))throw Error('R');
 if(!div(p).every((r,k)=>r.every((a,i)=>a===(k===0?j[i]:0))))throw Error('L');
 old=x;x=target;v=w;
}
for(const pdiff of history.reverse()){h=M(h,A(p),-1);p=M(M(p,pdiff,-1),B(h),-1)}
if(JSON.stringify([h,p])!==baseline)throw Error('inverse');
let waves=[];
for(let k of [.4,.2,.1,.05]){
 let d=2*Math.sin(k),a=2,c=.5,dt=.25,q=1,p=.2;
 const E=(q,p)=>(c*d*d*q*q+a*p*p-dt*a*c*d*d*q*p)/2,e0=E(q,p);
 let max=0;for(let n=0;n<200;n++){p-=dt*c*d*d*q;q+=dt*a*p;max=Math.max(max,Math.abs(E(q,p)-e0))}
 if(max>1e-12)throw Error('energy');
 let theta=2*Math.asin(dt*d/2),res=a/(2*d*Math.sqrt(1-dt*dt*d*d/4));waves.push({k,theta,velocity:theta/(dt*k),residue:res,maxEnergyError:max})
}
console.log(JSON.stringify({classificationCandidates:cs,weakMatches:weak,strongMatches:strong,sourceMotionSteps:dirs.length,integerReverseExact:true,waves},null,2))

