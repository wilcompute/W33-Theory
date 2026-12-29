// Node. Uniform two-front reachable state graph and free-particle collision probability.
for(let L=1;L<=10;L++){
 let start=[1,...Array(L).fill(0),2],queue=[start],seen=new Set([start.join(',')]);
 while(queue.length){let v=queue.shift(),a=0,b=0,degree=0;while(v[1+a]===1)a++;while(v[L-b]===2)b++;
  if(a+b>L||v.slice(1+a,L+1-b).some(x=>x!==0))throw Error('bad front');
  for(let j=1;j<=L;j++)for(let d of [1,-1]){
    let c=d===1?1:2;if(v[j-d]===c&&v[j+d]!==c&&(v[j]===0||v[j]===c)){
      let q=v.slice();q[j]=v[j]===0?c:0;let k=q.join(',');degree++;
      if(!seen.has(k)){seen.add(k);queue.push(q)}
    }
  }
  if(degree!==+(a>0)+ +(b>0)+2*+(a+b<L))throw Error('wrong front degree')
 }
 if(seen.size!==(L+1)*(L+2)/2)throw Error('dimension');
}
function collision(M,t){
 let re=[],im=[];
 for(let x=1;x<=M;x++){
   let a=0,b=0;
   for(let k=1;k<=M;k++){
      let th=Math.PI*k/(M+1),w=2/(M+1)*Math.sin(th)*Math.sin(x*th),p=2*t*Math.cos(th);
      a+=w*Math.cos(p);b-=w*Math.sin(p)
   }
   re.push(a);im.push(b);
 }
 let acc=0;
 for(let i=0;i<M-1;i++){
   let j=M-2-i,k=M-1-i;
   let a=re[i]*re[j]-im[i]*im[j]-re[i+1]*re[k]+im[i+1]*im[k];
   let b=re[i]*im[j]+im[i]*re[j]-re[i+1]*im[k]-im[i+1]*re[k];
   acc+=a*a+b*b
 }
 let n=re.reduce((s,x,i)=>s+x*x+im[i]*im[i],0);if(Math.abs(n-1)>1e-10)throw Error('norm')
 return acc
}
console.log('exact reachable triangular graphs L1..10');
for(let L of [2,4,8,16,32,64]){
 const M=L+2;
 let best=[0,0];for(let s=0;s<=100*M;s++){let t=s*.02,p=collision(M,t);if(p>best[1])best=[t,p]}
 console.log('L',L,'scan 0..2M step .02 max contact',best)
}

