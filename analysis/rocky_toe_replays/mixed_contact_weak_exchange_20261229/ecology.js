function run(){
const p=1/(1+Math.exp(1)), h=x=>x===0?0:-x*Math.log(x), H=a=>a.reduce((s,x)=>s+h(x),0);
function comb(n,k){if(k<0||k>n)return 0;let z=1;for(let j=1;j<=k;j++)z*= (n-j+1)/j;return z;}
function gate(B,b,f,E){if(B<E&&b===1&&f===0)return [B+1,0,1];if(B>0&&b===0&&f===1)return [B-1,1,0];return [B,b,f];}
function analytic(n,E){
let w=m=>comb(n,m)*p**m*(1-p)**(n-m),a=Array.from({length:E+1},(_,l)=>l<E?w(l):1-Array.from({length:E},(_,j)=>w(j)).reduce((x,y)=>x+y,0));
let attempts=0;for(let t=0;t<n;t++)for(let l=0;l<E;l++)attempts+=comb(t,l)*p**l*(1-p)**Math.max(0,t-l);
let S=attempts*H([p,1-p]),cond=0;for(let l=0;l<E;l++)if(l<=n)cond+=w(l)*Math.log(comb(n,l));
for(let k=E;k<n;k++)cond+=comb(k,E)*p**(E+1)*(1-p)**(k-E)*Math.log(comb(k,E));if(n>=E)cond+=w(E)*Math.log(comb(n,E));
let mean=a.reduce((s,x,i)=>s+x*i,0);return {n,E,distribution:a,mean,F:mean-H(a),attempts,S,cond,givenBattery:S-H(a),capacity:Array.from({length:E+1},(_,l)=>comb(n,l)).reduce((s,x)=>s+x,0)};}
let enumeration=[];for(let n=2;n<=12;n++)for(let E=1;E<=Math.min(n,3);E++){
let hist=new Map(),joint=new Map(),yl=new Map(),dist=Array(E+1).fill(0);
for(let mask=0;mask<2**n;mask++){
let b=Array.from({length:n},(_,i)=>(mask>>i)&1),f=Array(n).fill(0),B=0,initial=b.join(''),m=b.reduce((s,x)=>s+x,0),pr=p**m*(1-p)**(n-m);
for(let i=0;i<n;i++)[B,b[i],f[i]]=gate(B,b[i],f[i],E);
if(B!==Math.min(E,m)||B+b.reduce((s,x)=>s+x,0)!==m)throw Error('energy/capacity');
dist[B]+=pr;let fs=f.join(''),ys=B+':'+b.join('');hist.set(fs,(hist.get(fs)||0)+pr);joint.set(ys+':'+fs,(joint.get(ys+':'+fs)||0)+pr);yl.set(ys,(yl.get(ys)||0)+pr);
for(let i=n-1;i>=0;i--)[B,b[i],f[i]]=gate(B,b[i],f[i],E);
if(B||f.some(Boolean)||b.join('')!==initial)throw Error('inverse');
}let a=analytic(n,E),s=H([...hist.values()]),cond=H([...joint.values()])-H([...yl.values()]);
if(Math.max(Math.abs(a.S-s),Math.abs(a.cond-cond),...dist.map((x,i)=>Math.abs(x-a.distribution[i])))>1e-9)throw Error('analytic mismatch');
enumeration.push({n,E,states:2**n,recordStates:hist.size,cond,s});
}
let results=[];for(let n of [4,8,16,32,64,128,256])for(let E of [1,2,3])results.push(analytic(n,E));
return {p,enumeration,results};
}
console.log(JSON.stringify(run(),null,2));
