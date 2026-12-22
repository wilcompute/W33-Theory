console.log(JSON.stringify((()=>{
function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
function eg(a,b){if(!b)return [a,1,0];let [d,x,y]=eg(b,a%b);return [d,y,x-Math.floor(a/b)*y]}
function mod(x,n){return (x%n+n)%n}
function factors(n){let out=[];for(let p=2;n>1;p++){let q=1;while(n%p===0){q*=p;n/=p}if(q>1)out.push(q)}return out}
function primitive(m){let n=(1<<m)-1,top=n+1;for(let poly=top+1;poly<2*top;poly+=2){let x=1,log=new Int32Array(n+1).fill(-1),exp=[];while(x&&log[x]===-1){log[x]=exp.length;exp.push(x);x<<=1;if(x&top)x^=poly;}if(x===1&&exp.length===n)return {n,log,exp};}throw Error('primitive')}
let result=[],checks=0;
for(let m=3;m<=10;m++){
 const {n,log,exp}=primitive(m),seen=new Set(),qs=factors(n),eta=qs.map(q=>mod(eg(n/q,q)[1],q));let layers=0,split=0;
 for(let a=1;a<n;a++){
  const b=log[exp[a]^1],d=t=>Math.min(mod(t,n),mod(-t,n)),ds=[d(a),d(b),d(b-a)].sort((a,b)=>a-b);
  if(new Set(ds).size<3||seen.has(String(ds)))continue;seen.add(String(ds));layers++;
  let g=gcd(n,gcd(a,b));if(g>1)split++;
  const [h,aa,bb]=eg(a,b),[,sigma]=eg(h,n),u=-bb*sigma,v=aa*sigma, e=mod(g*((n+1)/2),n);
  for(let s of [1,-1])for(let init=0;init<n;init+=Math.max(1,Math.floor(n/64))){
   const ops=[[s*a,s*u],[s*(b-a),s*(v-u)],[-s*b,-s*v]];
   for(let dir of [1,-1]){
    const seq=dir===1?ops:ops.slice().reverse().map(([x,k])=>[-x,-k]);let x=init,p=0;
    for(const [j,k] of seq){
     const half=(n+1)/2,step=mod(k*(x+half*j),n);
     const splitStep=qs.reduce((sum,q,i)=>sum+(n/q)*mod(eta[i]*k*(mod(x,q)+((q+1)/2)*mod(j,q)),q),0);
     if(mod(splitStep,n)!==step)throw Error('CRT Weyl phase');
     p=mod(p+step,n);x=mod(x+j,n);checks++;
    }
    if(x!==init||p!==mod(dir*e,n))throw Error('face');
   }
  }
 }
 result.push({m,n,qs,layers,split});
}
return {checks,result};
})(),null,2));
