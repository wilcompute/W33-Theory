
const assert=(a,b='assertion')=>{if(!a)throw Error(b)};
const mod=(x,d)=>(x%d+d)%d;
const S=(p,q,h,d)=>[mod(p+h,d),mod(q-h,d),q];
const E=(x,d)=>[d-1-x[0],d-1-x[1],mod(-x[2],d)];
const Sbar=(p,q,h,d)=>[mod(p+h,d),mod(q-h,d),mod(q+1,d)];
let checked=0;
for(let d of [2,3,4,5,8,16]){
 let counts=[0,0,0], images=new Set();
 for(let p=0;p<d;p++)for(let q=0;q<d;q++)for(let h=0;h<d;h++){
  let x=[p,q,h],z=E(x,d),y=S(...x,d),znew=Sbar(...z,d),expected=E(y,d);
  assert(znew.every((v,i)=>v===expected[i]),'dual-rail intertwiner');
  assert(p+q+z[0]+z[1]===y[0]+y[1]+znew[0]+znew[1]);
  images.add(y.join(','));
  counts[(y[0]+y[1]-p-q)/d+1]++;
  checked++;
 }
 assert(images.size===d**3);
 assert(counts[0]===d*(d*d-1)/6 && counts[2]===counts[0]);
}
const a=11/16,b=5/32,sigma2=2*b;
function probabilities(m){
 let p=[1];
 for(let k=0;k<m;k++){let z=Array(p.length+2).fill(0);for(let j=0;j<p.length;j++){z[j]+=b*p[j];z[j+1]+=a*p[j];z[j+2]+=b*p[j]}p=z}
 return p;
}
function sine(N){return Array.from({length:N},(_,j)=>Math.sqrt(2/(N+1))*Math.sin(Math.PI*(j+1)/(N+1)))}
function overlap(v,s){let r=0;for(let j=0;j<v.length-s;j++)r+=v[j]*v[j+s];return r}
function fidelity(v,m){let p=probabilities(2*m); let result=p[2*m];for(let j=1;j<Math.min(2*m+1,v.length);j++)result+=2*p[2*m+j]*overlap(v,j);return [result,p[2*m]]}
let rows=[];
for(let N of [8,32,128]){
 const v=sine(N);for(let m of [1,2,16,64,256,1024]){
 let [F,p0]=fidelity(v,m),bound=Math.min(1,N*p0);assert(F<=bound+1e-12);rows.push({N,m,F,bound});
 }
 const f1=fidelity(v,1)[0],f2=fidelity(v,2)[0];assert(f2>f1*f1);
}
function FourierCheck(v,m){
 let L=4096,s=0;
 for(let i=0;i<L;i++){let t=2*Math.PI*i/L,re=0,im=0;
 for(let j=0;j<v.length;j++){re+=v[j]*Math.cos(j*t);im+=v[j]*Math.sin(j*t)}
 s+=(re*re+im*im)*(a+2*b*Math.cos(t))**(2*m)
 }
 return s/L
}
let res=0;for(let m of [1,2,8,32])res=Math.max(res,Math.abs(FourierCheck(sine(8),m)-fidelity(sine(8),m)[0]));assert(res<1e-12)
console.log(JSON.stringify({checked,rows,FourierResidual:res,variance:sigma2},null,2))

let domainChecks=0;
for(let L of [1,2,4,8,16,32,64,128]){
 for(let k=0;k<=L;k++){
  let x=Array.from({length:L+2},(_,j)=>+(j<=k));x[L+1]=0;
  let up=[],down=[];
  for(let j=1;j<=L;j++)if(x[j-1]&&!x[j+1]){
    if(!x[j])up.push(j);else down.push(j)
  }
  assert(up.length===+(k<L) && down.length===+(k>0));
  if(up.length)assert(up[0]===k+1);
  if(down.length)assert(down[0]===k);
  domainChecks++;
 }
}
console.log(JSON.stringify({domainChecks}))
