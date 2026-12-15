// Fixed-cutoff weak-coupling asymptotic and ordinary QED screening sign.
const assert=(b,m)=>{if(!b)throw Error(m)};
function main(){
 const rows=[];
 for(const N of [3,9,27,81]){
  const f=Array.from({length:N},(_,i)=>(i-(N-1)/2)**2),mean=f.reduce((s,x)=>s+x,0)/N;
  const variance=f.reduce((s,x)=>s+(x-mean)**2,0)/N;
  const analytic=(N*N-1)*(N*N-4)/180;
  assert(Math.abs(variance-analytic)<1e-8,'variance');
  for(let k=1;k<=2;k++){
   let sum=0;
   for(let m=1;m<N;m++){
    let re=0,im=0;for(let n=0;n<N;n++){const t=2*Math.PI*n*m/N;re+=f[n]*Math.cos(t)/N;im+=f[n]*Math.sin(t)/N}
    const theta=2*Math.PI*m/N,a=4-k+k*Math.cos(theta),b=k*Math.sin(theta);
    sum+=(16-a*a-b*b)*(re*re+im*im)/(1-Math.cos(theta))/4;
   }
   const expected=k*(4-k)*variance/2;
   assert(Math.abs(sum-expected)<1e-7*Math.max(1,expected),'perturbation');
   rows.push({N,k,coefficient:expected,fourier:sum});
  }
 }
 const inv=137.035999177,alpha=1/inv,candidate=152247/1111,screen=[];
 for(const QoverM of [0,.001,.01,.1,1,10,100]){
  let sum=0;const N=10000;
  for(let i=1;i<N;i++){const x=i/N,a=x*(1-x);sum+=(i%2?4:2)*a*Math.log1p(QoverM**2*a)}
  const Pi=2*alpha/Math.PI*sum/(3*N),delta=-inv*Pi;
  assert(delta<=0&&inv+delta<candidate,'screening sign');screen.push({QoverM,Pi,deltaInverseAlpha:delta});
 }
 return {rows,screen,candidateOffset:candidate-inv};
}

console.log(JSON.stringify(main(),null,2));
