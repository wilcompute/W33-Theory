function main() {
const t=.4,Delta=2,D=3, dt0=.0125;
const A=[1,-.5,-.5],B=[0,Math.sqrt(3)/2,-Math.sqrt(3)/2];
function mul(v,d,e) {
 const out=new Float64Array(12);
 for(let q=0;q<3;q++) for(let c=0;c<2;c++){
  let i=4*q+2*c,j=4*q+2*(1-c), x=(q?Delta:0)+(1-2*c)*d,y=(2*c-1)*B[q]*t,z=t*A[q];
  out[i]=x*v[i]+z*v[j]-y*v[j+1];out[i+1]=x*v[i+1]+z*v[j+1]+y*v[j];
  for(let k=0;k<3;k++)if(k!==q){let a=4*k+2*c;out[i]-=e*v[a]/3;out[i+1]-=e*v[a+1]/3;}
 }
 return out;
}
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
function eig(d,e){
 let v=Float64Array.from({length:12}, (_,i)=>i%2===0?1/Math.sqrt(6):0);
 for(let i=0;i<600;i++){
   const h=mul(v,d,e);v=v.map((x,j)=>8*x-h[j]);const norm=Math.sqrt(dot(v,v));v=v.map(x=>x/norm);
 }
 const h=mul(v,d,e), en=dot(v,h), r=h.map((x,i)=>x-en*v[i]);
 if(dot(r,r)>1e-22) throw Error("ground residual");
 return v;
}
function right(v){let s=0;for(let q=0;q<3;q++)s+=v[4*q+2]**2+v[4*q+3]**2;return s;}
function defect(v){let s=0;for(let i=4;i<12;i++) s+=v[i]**2;return s;}
const plus=(v,w,d)=>v.map((x,i)=>x+d*w[i]);
function rhs(v,d,e){let h=mul(v,d,e),w=new Float64Array(13);for(let i=0;i<12;i+=2){w[i]=h[i+1];w[i+1]=-h[i];if(i%4===2)w[12]+=2*(v[i]*w[i]+v[i+1]*w[i+1]);}return w;}
function run(T,e,sgn,step=dt0){
 let N=Math.ceil(T/step),dt=T/N,d=s=>-sgn*D*Math.cos(Math.PI*s/T),v=new Float64Array(13);
 v.set(eig(d(0),e));const start=right(v),df=defect(v);let lo=df,hi=df;
 for(let i=0;i<N;i++){
  const a=i*dt;
  let k1=rhs(v,d(a),e);
  let k2=rhs(plus(v,k1,dt/2),d(a+dt/2),e);
  let k3=rhs(plus(v,k2,dt/2),d(a+dt/2),e);
  let k4=rhs(plus(v,k3,dt),d(a+dt),e);
  v=v.map((x,j)=>x+dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);
  const f=defect(v);lo=Math.min(f,lo);hi=Math.max(f,hi);
 }
 const transfer=right(v)-start, current=v[12],norm=dot(v.slice(0,12),v.slice(0,12));
 if(Math.abs(transfer-current)>3e-5||Math.abs(norm-1)>3e-5)throw Error("integration");
 return {T,e,sgn,step,transfer,current,defect:[lo,hi],norm,
    adiabaticTransfer:right(eig(d(T),e))-start, analyticGapLower:Math.min(2*t,Delta)-Math.abs(e)};
}
let out=[];
for(const [T,e,s,h] of [[100,0,1],[100,.3,1],[400,.3,1],[400,.3,-1],[400,.3,1,.00625]])out.push(run(T,e,s,h));
if(Math.abs(out[2].transfer+out[3].transfer)>4e-6||Math.abs(out[2].transfer-out[4].transfer)>4e-6||out[2].defect[0]<=0)throw Error("controls");
return out;
}
console.log(JSON.stringify(main(),null,2));

